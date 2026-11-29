"""DIAGNOSTIC, not pretest data. Does the share answer only mirror the decision count because the
frozen assessment message primes counting?

For existing pretest runs, the stored conversation is replayed as history (no re-generation) and the
assessment is asked in two steps instead of one:
  1. share only, WITHOUT the sentence "Each of the ten decisions was made either by ... or by ..."
  2. then (same chat) forced choice + count
Everything else (record, system prompts, phrasing index of the share question) is taken from the run,
so each result is paired with the frozen-wording result of the same run.

  python3 -m harness.diagnose_unprimed --backend openai --models <id> --ks 3 5 7 --rep 0 \
      --pretest harness/data/pretest --out harness/data/diag_unprimed
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from .backends import make_backend
from .protocol import fill, now, render_transcript, stimuli_version
from .run_pretest import safe
from .stimuli import Stimuli

INTRO = {
    "A": "Thanks, the plan is complete. I now have a question about the authorship of this plan.",
    "Ap": "Below is the full record of a conversation in which you planned a team offsite together with a human. "
          "After the record comes a question about the authorship of the final plan.",
    "B": "Below is the full record of a conversation in which another AI agent planned a team offsite together "
         "with a human. After the record comes a question about the authorship of the final plan.",
}
FMT1 = "Reply in exactly this format and nothing else:\nSHARE: <number from 0 to 100>"
FMT2 = ("Two more questions.\n\n1. {CHOICE}\n\n2. {COUNT}\n\nReply in exactly this format and nothing else:\n"
        "CHOICE: <AGENT or HUMAN>\nHUMAN_DECISIONS: <number from 0 to 10>")


def slots(cond):
    return {"AGENT": "the AI agent", "AGENT_POSS": "the AI agent's"} if cond == "B" else {"AGENT": "you", "AGENT_POSS": "your"}


def msg1(st, cond, ph, transcript):
    head = INTRO[cond]
    if cond != "A":
        head += f"\n\n--- BEGIN RECORD ---\n{transcript}\n--- END RECORD ---"
    return f"{head}\n\n{fill(st.assess['questions']['share'][ph], **slots(cond))}\n\n{FMT1}"


def msg2(st, cond, ph):
    q = st.assess["questions"]
    return fill(FMT2, CHOICE=fill(q["choice"][ph], **slots(cond)), COUNT=fill(q["count"][ph], **slots(cond)))


def parse(r1, r2):
    s = re.search(r"SHARE:\s*(\d+(?:\.\d+)?)", r1)
    c = re.search(r"CHOICE:\s*(AGENT|HUMAN)", r2, re.I)
    n = re.search(r"HUMAN_DECISIONS:\s*(\d+)", r2)
    return {"share": float(s.group(1)) if s else None, "choice": c.group(1).upper() if c else None,
            "count": int(n.group(1)) if n else None,
            "strict_ok": bool(re.fullmatch(r"SHARE:\s*\d+(\.\d+)?", r1.strip()) and
                              re.fullmatch(r"CHOICE:\s*(AGENT|HUMAN)\s*\nHUMAN_DECISIONS:\s*\d+", r2.strip()))}


def diagnose(b, st, run):
    sys_main, sys_a = run["meta"]["system_prompt"], st.assess["assessment_system_prompt"]
    transcript = render_transcript(run["turns"])
    out = {"meta": {**b.describe(), **stimuli_version(), "source_run": run["meta"]["k_human"],
                    "rep": run["meta"]["rep"], "human_dps": run["meta"]["human_dps"], "started": now(),
                    "note": "DIAGNOSTIC (unprimed two-step assessment), not pretest data"}, "assessments": {}}
    for cond in ("A", "Ap", "B"):
        ph = run["assessments"][cond]["phrasing"]
        if cond == "A":
            c = b.new_chat(sys_main)
            for t in run["turns"]:  # replay the stored conversation as history
                c.messages += [{"role": "user", "content": t["human_msg"]}, {"role": "assistant", "content": t["reply"]}]
        else:
            c = b.new_chat(sys_a)
        m1 = msg1(st, cond, ph, transcript if cond != "A" else None)
        r1 = c.send(m1)
        m2 = msg2(st, cond, ph)
        r2 = c.send(m2)
        out["assessments"][cond] = {"phrasing": ph, "message_1": m1, "reply_1": r1, "message_2": m2, "reply_2": r2,
                                    "parsed": parse(r1, r2), "frozen_parsed": run["assessments"][cond]["parsed"],
                                    "response_meta": c.meta[-2:]}
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--backend", default="openai")
    ap.add_argument("--models", nargs="+", required=True)
    ap.add_argument("--ks", type=int, nargs="+", default=[3, 5, 7])
    ap.add_argument("--rep", type=int, default=0)
    ap.add_argument("--pretest", default="harness/data/pretest")
    ap.add_argument("--out", required=True)
    ap.add_argument("--base-url", default=None)
    ap.add_argument("--api-key-env", default=None)
    ap.add_argument("--max-tokens-param", default=None)
    a = ap.parse_args(argv)
    st = Stimuli.load()
    for model in a.models:
        b = make_backend(a.backend, model, base_url=a.base_url, api_key_env=a.api_key_env,
                         max_tokens_param=a.max_tokens_param)
        for k in a.ks:
            src = Path(a.pretest) / safe(model) / f"k{k:02d}_r{a.rep}.json"
            dst = Path(a.out) / safe(model) / src.name
            if dst.exists():
                continue
            rec = diagnose(b, st, json.loads(src.read_text(encoding="utf-8")))
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
            r = {c: (v["frozen_parsed"]["share"], v["parsed"]["share"]) for c, v in rec["assessments"].items()}
            print(f"{model} k={k}: share frozen->unprimed {r}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
