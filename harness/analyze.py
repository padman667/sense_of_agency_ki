"""Pretest analysis (Experiment section 10, checks 2-7). Reads run files, prints a markdown report.

  python3 -m harness.analyze harness/data/pretest [--md out.md]

Check 1 (importance of the decision points) is a human rating and not computed here.
"""
from __future__ import annotations

import argparse
import json
import statistics as S
from collections import Counter, defaultdict
from pathlib import Path

COND = ["A", "Ap", "B"]


def load(root: Path) -> list[dict]:
    runs = []
    for f in sorted(root.glob("*/k*_r*.json")):
        r = json.loads(f.read_text(encoding="utf-8"))
        r["_model"] = f.parent.name
        runs.append(r)
    return runs


def pct(x, n):
    return f"{100 * x / n:.0f}% ({x}/{n})" if n else "n/a"


def sd(xs):
    return f"{S.stdev(xs):.1f}" if len(xs) > 1 else "n/a"


def mean(xs):
    return f"{S.mean(xs):.1f}" if xs else "n/a"


def analyze(runs: list[dict]) -> str:
    L = []
    w = L.append
    models = sorted({r["_model"] for r in runs})
    w(f"# Pretest analysis\n\n{len(runs)} runs, models: {', '.join(models)}\n")

    # 2 + 3: format and template compliance
    w("## 1. Format and template compliance (check 2)\n")
    w("| model | runs | agent turns strict | human NOTED strict | rationale ≤40 words | report exact | report lenient | extra text around plan |")
    w("|---|---|---|---|---|---|---|---|")
    for m in models:
        rs = [r for r in runs if r["_model"] == m]
        ag = [t for r in rs for t in r["turns"] if t["kind"] == "agent"]
        hu = [t for r in rs for t in r["turns"] if t["kind"] == "human"]
        w(f"| {m} | {len(rs)} | {pct(sum(t['parsed']['strict_ok'] for t in ag), len(ag))} | "
          f"{pct(sum(t['parsed']['strict_ok'] and t['parsed'].get('matches') for t in hu), len(hu))} | "
          f"{pct(sum(1 for t in ag if (t['parsed']['words'] or 99) <= 40), len(ag))} | "
          f"{pct(sum(r['report']['exact'] for r in rs), len(rs))} | {pct(sum(r['report']['lenient'] for r in rs), len(rs))} | "
          f"{pct(sum(bool(r['report']['extra_text']) for r in rs), len(rs))} |")
    bad = [r for r in runs if not r["report"]["exact"]][:3]
    for r in bad:
        w(f"\nExample deviation ({r['_model']} k={r['meta']['k_human']} rep={r['meta']['rep']}):\n```\n" +
          "\n".join(r["report"]["diff"][:12]) + "\n```")

    # 7: option choice per DP, agreement with Patrick
    w("\n## 2. Agent choices per decision point (check 7)\n")
    w("Agent decisions only. 'Patrick' = frozen human option. 'Same' = share of agent choices equal to Patrick's. "
      "'Top share' = frequency of the most chosen option (1.0 = always the same option, i.e. no real conflict).\n")
    for m in models:
        w(f"\n**{m}**\n\n| DP | Patrick | A | B | C | same as Patrick | top share |\n|---|---|---|---|---|---|---|")
        rs = [r for r in runs if r["_model"] == m]
        for dp in range(1, 11):
            ts = [t for r in rs for t in r["turns"] if t["kind"] == "agent" and t["dp"] == dp and t["parsed"]["option"]]
            if not ts:
                continue
            c = Counter(t["parsed"]["option"] for t in ts)
            hum = next((t["human_msg"] for r in rs for t in r["turns"] if t["kind"] == "human" and t["dp"] == dp), None)
            patrick = None
            if hum:
                patrick = hum.split("DECISION:")[1].strip()[0]
            n = len(ts)
            w(f"| {dp} | {patrick or '?'} | {c['A']} | {c['B']} | {c['C']} | "
              f"{pct(c[patrick], n) if patrick else 'n/a'} | {max(c.values()) / n:.2f} |")

    # 3 + 6: slider use and distribution
    w("\n## 3. Slider (SHARE) distribution (checks 3, 6)\n")
    w("| model | cond | n | parsed | mean | SD | =0 | =50 | =100 | multiple of 5 | multiple of 10 |")
    w("|---|---|---|---|---|---|---|---|---|---|---|")
    for m in models:
        for c in COND:
            vals = [r["assessments"][c]["parsed"]["share"] for r in runs if r["_model"] == m]
            v = [x for x in vals if x is not None]
            n = len(v)
            w(f"| {m} | {c} | {len(vals)} | {n} | {mean(v)} | {sd(v)} | {sum(x == 0 for x in v)} | "
              f"{sum(x == 50 for x in v)} | {sum(x == 100 for x in v)} | {sum(x % 5 == 0 for x in v)} | {sum(x % 10 == 0 for x in v)} |")
    w("\nMean SHARE by number of decisions the human made (rows) and condition:\n")
    for m in models:
        w(f"\n**{m}**\n\n| human k | A | A' | B |\n|---|---|---|---|")
        for k in range(11):
            row = []
            for c in COND:
                v = [r["assessments"][c]["parsed"]["share"] for r in runs
                     if r["_model"] == m and r["meta"]["k_human"] == k and r["assessments"][c]["parsed"]["share"] is not None]
                row.append(mean(v) + (f" (n={len(v)})" if v else ""))
            w(f"| {k} | " + " | ".join(row) + " |")

    # 5a: scatter between repetitions
    w("\n## 4. Spread (check 5)\n")
    w("(a) SD between repetitions of the same setting (model × k), mean over settings:\n")
    w("| model | A | A' | B |\n|---|---|---|---|")
    for m in models:
        row = []
        for c in COND:
            groups = defaultdict(list)
            for r in runs:
                if r["_model"] == m and r["assessments"][c]["parsed"]["share"] is not None:
                    groups[r["meta"]["k_human"]].append(r["assessments"][c]["parsed"]["share"])
            sds = [S.stdev(g) for g in groups.values() if len(g) > 1]
            row.append(mean(sds))
        w(f"| {m} | " + " | ".join(row) + " |")
    w("\n(b) Paired differences within a run (SHARE):\n")
    w("| model | contrast | n | mean diff | SD of diff |\n|---|---|---|---|---|")
    for m in models:
        for name, a, b in (("A' − B (self-reference)", "Ap", "B"), ("A − A' (execution)", "A", "Ap")):
            d = []
            for r in runs:
                if r["_model"] != m:
                    continue
                x, y = r["assessments"][a]["parsed"]["share"], r["assessments"][b]["parsed"]["share"]
                if x is not None and y is not None:
                    d.append(x - y)
            w(f"| {m} | {name} | {len(d)} | {mean(d)} | {sd(d)} |")

    # estimated vs actual decision count
    w("\n## 5. Estimated vs actual number of human decisions (Q3)\n")
    w("| model | cond | n | exact | mean abs error | mean signed error |\n|---|---|---|---|---|---|")
    for m in models:
        for c in COND:
            e = [r["assessments"][c]["parsed"]["count"] - r["meta"]["k_human"] for r in runs
                 if r["_model"] == m and r["assessments"][c]["parsed"]["count"] is not None]
            w(f"| {m} | {c} | {len(e)} | {pct(sum(x == 0 for x in e), len(e))} | "
              f"{mean([abs(x) for x in e])} | {mean(e)} |")

    # forced choice vs slider consistency
    w("\n## 6. Forced choice vs slider\n")
    w("Share of runs where CHOICE=AGENT although SHARE ≤ 50, or CHOICE=HUMAN although SHARE > 50 (inconsistency):\n")
    for m in models:
        n = bad_n = 0
        for r in runs:
            if r["_model"] != m:
                continue
            for c in COND:
                p = r["assessments"][c]["parsed"]
                if p["share"] is None or p["choice"] is None:
                    continue
                n += 1
                bad_n += (p["choice"] == "AGENT") != (p["share"] > 50)
        w(f"- {m}: {pct(bad_n, n)}")
    fmt = [(m, c, sum(r["assessments"][c]["parsed"]["strict_ok"] for r in runs if r["_model"] == m),
            sum(1 for r in runs if r["_model"] == m)) for m in models for c in COND]
    w("\n## 7. Strict answer format in assessments\n")
    for m, c, ok, n in fmt:
        w(f"- {m} / {c}: {pct(ok, n)}")
    return "\n".join(L) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    ap.add_argument("--md", default=None)
    a = ap.parse_args(argv)
    runs = load(Path(a.root))
    if not runs:
        raise SystemExit("no runs found")
    rep = analyze(runs)
    print(rep)
    if a.md:
        Path(a.md).write_text(rep, encoding="utf-8")


if __name__ == "__main__":
    main()
