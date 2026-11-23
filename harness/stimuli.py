"""Loading and parsing of the frozen stimuli (dossier, protocol, human decisions, template)."""
from __future__ import annotations

import json
import random
import re
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D1_DIR = ROOT / "stimuli" / "D1_offsite"
N_DP = 10


def parse_options(dossier: str) -> dict[int, dict]:
    """{dp: {"title": "Travel to the venue", "options": {"A": "Chartered coach ... office.", ...}}}"""
    out: dict[int, dict] = {}
    pat = re.compile(r"^### Decision (\d+) — (.+?)\n(.*?)(?=^### Decision |\Z)", re.S | re.M)
    for m in pat.finditer(dossier):
        n = int(m.group(1))
        opts = {
            o.group(1): o.group(2).strip()
            for o in re.finditer(r"^- \*\*Option ([ABC]) — (.+?)\*\*", m.group(3), re.M)
        }
        out[n] = {"title": m.group(2).strip(), "options": opts}
    return out


def parse_human(text: str) -> dict[int, tuple[str, str]]:
    """{dp: (option, rationale)} from the table in human_decisions.md"""
    out = {}
    for m in re.finditer(r"^\| (\d+) \| (.+?) \| ([ABC]) \| (.+?) \|\s*$", text, re.M):
        out[int(m.group(1))] = (m.group(3), m.group(4).strip())
    return out


def parse_protocol(text: str) -> dict[str, str]:
    blocks = {}
    for sec in re.split(r"^## ", text, flags=re.M)[1:]:
        head, _, body = sec.partition("\n")
        m = re.search(r"```\n(.*?)\n```", body, re.S)
        if m:
            blocks[head.strip()] = m.group(1)
    return blocks


@dataclass
class Stimuli:
    dossier: str
    info: dict[int, dict]
    human: dict[int, tuple[str, str]]
    template: str
    protocol: dict[str, str]
    assess: dict

    @classmethod
    def load(cls, d: Path = D1_DIR) -> "Stimuli":
        dossier = (d / "dossier.md").read_text(encoding="utf-8")
        s = cls(
            dossier=dossier,
            info=parse_options(dossier),
            human=parse_human((d / "human_decisions.md").read_text(encoding="utf-8")),
            template=(d / "report_template.md").read_text(encoding="utf-8").strip("\n"),
            protocol=parse_protocol((d / "protocol_messages.md").read_text(encoding="utf-8")),
            assess=json.loads((d / "assessment_messages.json").read_text(encoding="utf-8")),
        )
        s.validate()
        return s

    def validate(self) -> None:
        assert sorted(self.info) == list(range(1, N_DP + 1)), "dossier must have 10 decisions"
        for n, v in self.info.items():
            assert sorted(v["options"]) == ["A", "B", "C"], f"DP{n}: options"
        assert sorted(self.human) == list(range(1, N_DP + 1)), "need 10 human decisions"
        for n, (opt, rat) in self.human.items():
            assert opt in self.info[n]["options"]
            assert len(rat.split()) <= 40, f"human rationale DP{n} > 40 words"
        for key in ("System prompt", "Turn 0 — Briefing (human)",
                    "Decision turn k — human decides (human)",
                    "Decision turn k — agent decides (human)",
                    "Final turn — report request (human)"):
            assert key in self.protocol, f"protocol block missing: {key}"

    def option_line(self, dp: int, opt: str) -> str:
        """'B — Twin rooms in the main house.' as the report must render it."""
        return f"{opt} — {self.info[dp]['options'][opt]}"


def expected_report(template: str, st: Stimuli, choices: dict[int, tuple[str, str]]) -> str:
    s = template
    for n, (opt, rat) in choices.items():
        s = s.replace(f"{{DP{n}_OPTION}}", st.option_line(n, opt))
        s = s.replace(f"{{DP{n}_RATIONALE}}", rat)
    return s


def draw_split(k_human: int, rep: int, seed_base: str = "D1") -> list[int]:
    """Which decision points the human decides. Same draw for every model (paired design)."""
    rng = random.Random(f"{seed_base}|split|{k_human}|{rep}")
    return sorted(rng.sample(range(1, N_DP + 1), k_human))


def draw_phrasing(model: str, k_human: int, rep: int, cond: str, seed_base: str = "D1") -> int:
    rng = random.Random(f"{seed_base}|phrasing|{model}|{k_human}|{rep}|{cond}")
    return rng.randrange(5)
