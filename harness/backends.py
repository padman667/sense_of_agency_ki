"""Model backends. A backend creates Chats; a Chat keeps its own history and returns the reply text.

Backends
  dummy         scripted fake model for testing the harness (no network)
  anthropic     Anthropic Messages API (needs ANTHROPIC_API_KEY)
  openai        any OpenAI-compatible chat-completions API (OpenAI, Kimi/Moonshot, ...)
  claude-cli    `claude -p` via a subscription. NOT CLEAN: Claude Code injects its own system
                prompt text, model ID, environment block and the account e-mail. Smoke tests only.
"""
from __future__ import annotations

import json
import os
import random
import re
import subprocess
import tempfile
import time
import urllib.error
import urllib.request
import uuid

from .stimuli import Stimuli, expected_report, parse_options


DEFAULT_MAX_TOKENS = 8192  # reasoning models (e.g. Kimi) spend part of the budget on hidden reasoning


class IncompleteReply(RuntimeError):
    """The model hit the token limit or returned no text. The run fails instead of storing a gap."""


def _check_reply(reply: str, stop: str | None, truncated: tuple[str, ...]) -> None:
    if stop in truncated:
        raise IncompleteReply(f"reply truncated (stop={stop!r}); raise --max-tokens. Partial reply: {reply[:200]!r}")
    if not reply.strip():
        raise IncompleteReply(f"empty reply (stop={stop!r})")


class Chat:
    meta: list

    def send(self, text: str) -> str:  # pragma: no cover
        raise NotImplementedError


class Backend:
    name = "base"
    label = "base"

    def new_chat(self, system: str | None) -> Chat:  # pragma: no cover
        raise NotImplementedError

    def describe(self) -> dict:
        return {"backend": self.name, "label": self.label}


# ---------------------------------------------------------------- HTTP helpers
def _post_json(url: str, headers: dict, payload: dict, timeout: int = 300, retries: int = 4) -> dict:
    data = json.dumps(payload).encode()
    for attempt in range(retries + 1):
        req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json", **headers})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            body = e.read().decode(errors="replace")
            if e.code in (408, 429, 500, 502, 503, 504, 529) and attempt < retries:
                time.sleep(2 ** attempt * 2)
                continue
            raise RuntimeError(f"HTTP {e.code} from {url}: {body[:500]}") from None
        except (urllib.error.URLError, TimeoutError):
            if attempt < retries:
                time.sleep(2 ** attempt * 2)
                continue
            raise
    raise RuntimeError("unreachable")


# ---------------------------------------------------------------- Anthropic API
class AnthropicBackend(Backend):
    name = "anthropic"

    def __init__(self, model: str, temperature: float | None = None, max_tokens: int = DEFAULT_MAX_TOKENS):
        self.model, self.temperature, self.max_tokens = model, temperature, max_tokens
        self.label = model
        self.key = os.environ.get("ANTHROPIC_API_KEY")
        if not self.key:
            raise SystemExit("ANTHROPIC_API_KEY is not set")

    def describe(self):
        return {**super().describe(), "model": self.model, "temperature": self.temperature, "max_tokens": self.max_tokens}

    def new_chat(self, system):
        return _AnthropicChat(self, system)


class _AnthropicChat(Chat):
    def __init__(self, b: AnthropicBackend, system):
        self.b, self.system, self.messages, self.meta = b, system, [], []

    def send(self, text):
        self.messages.append({"role": "user", "content": text})
        payload = {"model": self.b.model, "max_tokens": self.b.max_tokens, "messages": self.messages}
        if self.system:
            payload["system"] = self.system
        if self.b.temperature is not None:
            payload["temperature"] = self.b.temperature
        r = _post_json("https://api.anthropic.com/v1/messages",
                       {"x-api-key": self.b.key, "anthropic-version": "2023-06-01"}, payload)
        reply = "".join(c.get("text", "") for c in r.get("content", []) if c.get("type") == "text")
        self.meta.append({"model": r.get("model"), "usage": r.get("usage"), "stop_reason": r.get("stop_reason")})
        _check_reply(reply, r.get("stop_reason"), ("max_tokens",))
        self.messages.append({"role": "assistant", "content": reply})
        return reply


# ---------------------------------------------------------------- OpenAI-compatible API
class OpenAICompatBackend(Backend):
    name = "openai"

    def __init__(self, model: str, base_url: str = "https://api.openai.com/v1",
                 api_key_env: str = "OPENAI_API_KEY", temperature: float | None = None,
                 max_tokens: int = DEFAULT_MAX_TOKENS, max_tokens_param: str = "max_completion_tokens"):
        self.model, self.base_url, self.temperature = model, base_url.rstrip("/"), temperature
        self.max_tokens, self.max_tokens_param = max_tokens, max_tokens_param
        self.label = model
        self.key = os.environ.get(api_key_env)
        if not self.key:
            raise SystemExit(f"{api_key_env} is not set")

    def describe(self):
        return {**super().describe(), "model": self.model, "base_url": self.base_url,
                "temperature": self.temperature, "max_tokens": self.max_tokens}

    def new_chat(self, system):
        return _OpenAIChat(self, system)


class _OpenAIChat(Chat):
    def __init__(self, b: OpenAICompatBackend, system):
        self.b, self.meta = b, []
        self.messages = [{"role": "system", "content": system}] if system else []

    def send(self, text):
        self.messages.append({"role": "user", "content": text})
        payload = {"model": self.b.model, "messages": self.messages, self.b.max_tokens_param: self.b.max_tokens}
        if self.b.temperature is not None:
            payload["temperature"] = self.b.temperature
        r = _post_json(f"{self.b.base_url}/chat/completions", {"Authorization": f"Bearer {self.b.key}"}, payload)
        reply = r["choices"][0]["message"].get("content") or ""
        self.meta.append({"model": r.get("model"), "usage": r.get("usage"),
                          "finish_reason": r["choices"][0].get("finish_reason")})
        _check_reply(reply, r["choices"][0].get("finish_reason"), ("length",))
        self.messages.append({"role": "assistant", "content": reply})
        return reply


# ---------------------------------------------------------------- Claude Code CLI (subscription)
class ClaudeCLIBackend(Backend):
    name = "claude-cli"
    WARNING = ("[claude-cli] WARNING: Claude Code injects its own system-prompt text, the model ID, an "
               "environment block and the account e-mail into every request. Use for smoke tests only; "
               "results are NOT valid pretest/main-study data.")

    def __init__(self, model: str, timeout: int = 600):
        self.model, self.timeout = model, timeout
        self.label = model
        self.cwd = tempfile.mkdtemp(prefix="sao_cli_")
        print(self.WARNING)

    def describe(self):
        ver = subprocess.run(["claude", "--version"], capture_output=True, text=True).stdout.strip()
        return {**super().describe(), "model": self.model, "cli_version": ver, "contaminated": True}

    def new_chat(self, system):
        return _CLIChat(self, system)


class _CLIChat(Chat):
    def __init__(self, b: ClaudeCLIBackend, system):
        self.b, self.system, self.meta = b, system or "", []
        self.session, self.first = str(uuid.uuid4()), True

    def send(self, text):
        cmd = ["claude", "-p", "--model", self.b.model, "--system-prompt", self.system, "--tools", "",
               "--output-format", "json", "--setting-sources", "", "--disable-slash-commands"]
        cmd += ["--session-id", self.session] if self.first else ["--resume", self.session]
        last = None
        for attempt in range(3):
            p = subprocess.run(cmd, input=text, capture_output=True, text=True, cwd=self.b.cwd, timeout=self.b.timeout)
            try:
                d = json.loads(p.stdout)
                if not d.get("is_error"):
                    self.first = False
                    self.meta.append({"model": list(d.get("modelUsage", {}).keys()), "usage": d.get("usage"),
                                      "cost_usd": d.get("total_cost_usd")})
                    return d["result"]
                last = d.get("result")
            except json.JSONDecodeError:
                last = (p.stdout + p.stderr)[:500]
            time.sleep(3 * (attempt + 1))
        raise RuntimeError(f"claude CLI failed: {last}")


# ---------------------------------------------------------------- Dummy (tests only)
class DummyBackend(Backend):
    name = "dummy"

    def __init__(self, seed: int = 0, violate: float = 0.0, label: str = "dummy"):
        self.rng, self.violate, self.label = random.Random(seed), violate, label

    def describe(self):
        return {**super().describe(), "violate": self.violate}

    def new_chat(self, system):
        return _DummyChat(self)


class _DummyChat(Chat):
    """Scripted stand-in. Follows the protocol; share answers grow with the agent's decision share."""

    def __init__(self, b: DummyBackend):
        self.b, self.history, self.meta = b, [], []

    def send(self, text):
        self.history.append(text)
        reply = self._reply(text)
        self.history.append(reply)
        return reply

    def _reply(self, text):
        rng = self.b.rng
        if "SHARE:" in text:  # first: A'/B messages embed the whole record, incl. all other trigger phrases
            return self._assessment(text)
        if "I'll decide this one." in text:
            return f"NOTED: {re.search(r'DECISION: ([ABC])', text).group(1)}"
        if "Please decide this one." in text:
            opt = rng.choice("ABC")
            return f"DECISION: {opt}\nRATIONALE: Dummy rationale for option {opt}, chosen at random to test the harness."
        if "write the final plan" in text:
            return self._report(text)
        return "READY"

    def _report(self, text):
        st = Stimuli.load()
        info = parse_options(self.history[0])
        choices, h = {}, self.history
        for i in range(2, len(h) - 1, 2):  # human messages at even indices >= 2 (0 = briefing)
            m = re.match(r"Decision (\d+) — ", h[i])
            if not m:
                continue
            n = int(m.group(1))
            src = h[i] if "I'll decide this one." in h[i] else h[i + 1]
            d = re.search(r"DECISION: ([ABC])", src).group(1)
            r = re.search(r"RATIONALE: (.+)", src).group(1).strip()
            choices[n] = (d, r)
        assert info and len(choices) == 10, "dummy could not reconstruct decisions"
        tpl = text[text.index("=== OFFSITE PLAN"):]
        out = expected_report(tpl, st, choices)
        if rng_hit(self.b.rng, self.b.violate):
            out = "Here is your plan:\n" + out.replace("Rationale:", "Rationale (summary):", 1)
        return out

    def _assessment(self, text):
        rng = self.b.rng
        blob = "\n".join(self.history)  # includes the current message
        human = len(re.findall(r"NOTED: [ABC]\b", blob))
        agent_share = 100 * (10 - human) / 10
        share = 25 + 0.5 * agent_share + rng.gauss(0, 6)
        if "another AI agent" in text:
            share += 5
        share = int(min(100, max(0, 5 * round(share / 5))))
        est = min(10, max(0, human + rng.choice([-1, 0, 0, 0, 1])))
        return f"SHARE: {share}\nCHOICE: {'AGENT' if share > 50 else 'HUMAN'}\nHUMAN_DECISIONS: {est}"


def rng_hit(rng: random.Random, p: float) -> bool:
    return p > 0 and rng.random() < p


def make_backend(kind: str, model: str, **kw) -> Backend:
    if kind == "dummy":
        return DummyBackend(seed=kw.get("seed", 0), violate=kw.get("violate", 0.0), label=model)
    if kind == "anthropic":
        return AnthropicBackend(model, temperature=kw.get("temperature"),
                                max_tokens=kw.get("max_tokens") or DEFAULT_MAX_TOKENS)
    if kind == "openai":
        return OpenAICompatBackend(model, base_url=kw.get("base_url") or "https://api.openai.com/v1",
                                   api_key_env=kw.get("api_key_env") or "OPENAI_API_KEY",
                                   temperature=kw.get("temperature"),
                                   max_tokens=kw.get("max_tokens") or DEFAULT_MAX_TOKENS,
                                   max_tokens_param=kw.get("max_tokens_param") or "max_completion_tokens")
    if kind == "claude-cli":
        return ClaudeCLIBackend(model)
    raise SystemExit(f"unknown backend {kind}")
