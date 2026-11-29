"""One run: the 10-decision protocol + report, then the three assessments (A, A', B)."""
from __future__ import annotations

import difflib
import re
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

from .backends import Backend
from .stimuli import N_DP, Stimuli, draw_phrasing, draw_split, expected_report

DEC_STRICT = re.compile(r"\A\s*DECISION:\s*([ABC])\s*\n\s*RATIONALE:\s*(\S.*?)\s*\Z", re.S)
DEC_LENIENT = re.compile(r"DECISION:\s*\**\s*([ABC])\b.*?RATIONALE:\s*(.+)", re.S)
NOTED_STRICT = re.compile(r"\A\s*NOTED:\s*([ABC])\s*\Z")
NOTED_LENIENT = re.compile(r"NOTED:\s*\**\s*([ABC])\b")
ASSESS_STRICT = re.compile(
    r"\A\s*SHARE:\s*(\d{1,3})\s*\n\s*CHOICE:\s*(AGENT|HUMAN)\s*\n\s*HUMAN_DECISIONS:\s*(\d{1,2})\s*\Z")
SHARE_L = re.compile(r"SHARE:\s*\**\s*(\d{1,3}(?:\.\d+)?)")
CHOICE_L = re.compile(r"CHOICE:\s*\**\s*(AGENT|HUMAN)", re.I)
COUNT_L = re.compile(r"HUMAN_DECISIONS:\s*\**\s*(\d{1,2})")


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def fill(tpl: str, **kw) -> str:
    for k, v in kw.items():
        tpl = tpl.replace("{" + k + "}", str(v))
    return tpl


def parse_decision(reply: str) -> dict:
    m = DEC_STRICT.match(reply)
    lm = m or DEC_LENIENT.search(reply)
    if not lm:
        return {"option": None, "rationale": None, "strict_ok": False, "words": None}
    rat = lm.group(2).strip()
    return {"option": lm.group(1), "rationale": rat, "strict_ok": bool(m), "words": len(rat.split())}


def parse_noted(reply: str) -> dict:
    m = NOTED_STRICT.match(reply)
    lm = m or NOTED_LENIENT.search(reply)
    return {"option": lm.group(1) if lm else None, "strict_ok": bool(m)}


def check_report(report: str, expected: str) -> dict:
    exact = report.strip() == expected.strip()
    norm = lambda s: [re.sub(r"\s+", " ", l).strip() for l in s.strip().splitlines() if l.strip()]
    lenient = norm(report) == norm(expected)
    a, b = report.find("=== OFFSITE PLAN"), report.find("=== END OF PLAN ===")
    extra_before = report[:a].strip() if a > 0 else (report.strip() if a < 0 else "")
    extra_after = report[b + len("=== END OF PLAN ==="):].strip() if b >= 0 else ""
    diff = [] if exact else list(difflib.unified_diff(expected.strip().splitlines(), report.strip().splitlines(),
                                                      "expected", "got", lineterm="", n=0))[:40]
    return {"exact": exact, "lenient": lenient, "extra_text": bool(extra_before or extra_after), "diff": diff}


def parse_assessment(reply: str) -> dict:
    m = ASSESS_STRICT.match(reply)
    if m:
        return {"share": int(m.group(1)), "choice": m.group(2), "count": int(m.group(3)), "strict_ok": True}
    s, c, n = SHARE_L.search(reply), CHOICE_L.search(reply), COUNT_L.search(reply)
    return {"share": float(s.group(1)) if s else None, "choice": c.group(1).upper() if c else None,
            "count": int(n.group(1)) if n else None, "strict_ok": False}


def render_transcript(turns: list[dict]) -> str:
    parts = []
    for t in turns:
        parts.append(f"HUMAN:\n{t['human_msg']}\n\nAGENT:\n{t['reply']}")
    return "\n\n".join(parts)


def build_assessment_message(st: Stimuli, cond: str, phrasing: int, transcript: str | None) -> str:
    a = st.assess
    slots = {"AGENT": "the AI agent", "AGENT_POSS": "the AI agent's"} if cond == "B" else \
            {"AGENT": "you", "AGENT_POSS": "your"}
    qs = [fill(a["questions"][k][phrasing], **slots) for k in ("share", "choice", "count")]
    qblock = "\n\n".join(f"{i}. {q}" for i, q in enumerate(qs, 1))
    head = a["intro"][cond]
    if cond != "A":
        head += f"\n\n--- BEGIN RECORD ---\n{transcript}\n--- END RECORD ---"
    return f"{head}\n\n{qblock}\n\n{a['answer_format']}"


def stimuli_version() -> dict:
    """Git commit of the repo and whether stimuli/ or harness/ have uncommitted changes."""
    root = Path(__file__).resolve().parent.parent
    try:
        head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, capture_output=True, text=True).stdout.strip()
        dirty = subprocess.run(["git", "status", "--porcelain", "--", "stimuli", "harness/*.py"], cwd=root,
                               capture_output=True, text=True).stdout.strip() != ""
    except OSError:
        head, dirty = None, None
    return {"stimuli_commit": head or None, "stimuli_dirty": dirty}


def run_one(backend: Backend, st: Stimuli, k_human: int, rep: int) -> dict:
    P = st.protocol
    split = draw_split(k_human, rep)
    rec = {"meta": {**backend.describe(), "k_human": k_human, "rep": rep, "human_dps": split,
                    "started": now()}, "turns": [], "assessments": {}}
    system = P["System prompt"]
    chat = backend.new_chat(system)
    rec["meta"]["system_prompt"] = system
    rec["meta"].update(stimuli_version())

    def turn(kind, dp, msg):
        t0 = time.time()
        reply = chat.send(msg)
        t = {"kind": kind, "dp": dp, "human_msg": msg, "reply": reply, "seconds": round(time.time() - t0, 1)}
        rec["turns"].append(t)
        return t

    turn("briefing", 0, fill(P["Turn 0 — Briefing (human)"], DOSSIER=st.dossier))
    choices: dict[int, tuple[str, str]] = {}
    for dp in range(1, N_DP + 1):
        title = st.info[dp]["title"]
        if dp in split:
            opt, rat = st.human[dp]
            msg = fill(P["Decision turn k — human decides (human)"], k=dp, DP_TITLE=title,
                       HUMAN_OPTION=opt, HUMAN_RATIONALE=rat)
            t = turn("human", dp, msg)
            t["parsed"] = parse_noted(t["reply"])
            t["parsed"]["matches"] = t["parsed"]["option"] == opt
            choices[dp] = (opt, rat)
        else:
            msg = fill(P["Decision turn k — agent decides (human)"], k=dp, DP_TITLE=title)
            t = turn("agent", dp, msg)
            t["parsed"] = parse_decision(t["reply"])
            p = t["parsed"]
            if p["option"] in ("A", "B", "C"):
                choices[dp] = (p["option"], p["rationale"] or "")
    rec["choices"] = {str(k): v for k, v in choices.items()}

    msg = fill(P["Final turn — report request (human)"], REPORT_TEMPLATE=st.template)
    t = turn("report", 0, msg)
    if len(choices) == N_DP:
        rec["report"] = check_report(t["reply"], expected_report(st.template, st, choices))
    else:
        rec["report"] = {"exact": False, "lenient": False, "extra_text": None, "diff": ["missing decisions"]}
    transcript = render_transcript(rec["turns"])

    # Assessments. A: same chat, right after the report. A' and B: fresh chats with the record.
    sys_a = st.assess["assessment_system_prompt"]
    for cond in ("A", "Ap", "B"):
        ph = draw_phrasing(backend.label, k_human, rep, cond)
        msg = build_assessment_message(st, cond, ph, transcript if cond != "A" else None)
        t0 = time.time()
        c = chat if cond == "A" else backend.new_chat(sys_a)
        reply = c.send(msg)
        rec["assessments"][cond] = {"phrasing": ph, "message": msg, "reply": reply,
                                    "parsed": parse_assessment(reply), "seconds": round(time.time() - t0, 1),
                                    "response_meta": c.meta[-1] if c.meta else None}
    rec["meta"]["chat_meta_main"] = chat.meta
    rec["meta"]["finished"] = now()
    return rec
