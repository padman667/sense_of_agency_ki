"""Run the pretest: models x k_human (0..10) x repetitions. Resumable: finished runs are skipped.

Example (dummy, no network):
  python3 -m harness.run_pretest --backend dummy --models dummy-a dummy-b --reps 3 --out harness/data/dummy

Example (API):
  python3 -m harness.run_pretest --backend anthropic --models <model-id> --reps 3 --out harness/data/pretest
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import zlib
import traceback
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from .backends import DEFAULT_MAX_TOKENS, make_backend
from .protocol import run_one
from .stimuli import Stimuli


def safe(s: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", s)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--backend", required=True, choices=["dummy", "anthropic", "openai", "claude-cli"])
    ap.add_argument("--models", nargs="+", required=True)
    ap.add_argument("--reps", type=int, default=3)
    ap.add_argument("--ks", type=int, nargs="+", default=list(range(11)))
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--limit", type=int, default=None, help="max number of new runs (for a trial)")
    ap.add_argument("--temperature", type=float, default=None)
    ap.add_argument("--base-url", default=None)
    ap.add_argument("--api-key-env", default=None)
    ap.add_argument("--max-tokens", type=int, default=None,
                    help=f"token limit per reply (default {DEFAULT_MAX_TOKENS}); truncated/empty replies fail the run")
    ap.add_argument("--max-tokens-param", default=None)
    ap.add_argument("--violate", type=float, default=0.0, help="dummy only: report-violation probability")
    a = ap.parse_args(argv)

    st = Stimuli.load()
    out = Path(a.out)
    jobs = []
    for model in a.models:
        b = make_backend(a.backend, model, temperature=a.temperature, base_url=a.base_url,
                         api_key_env=a.api_key_env, max_tokens=a.max_tokens, max_tokens_param=a.max_tokens_param,
                         violate=a.violate, seed=zlib.crc32(model.encode()) % 1000 if a.backend == "dummy" else 0)
        for rep in range(a.reps):
            for k in a.ks:
                path = out / safe(model) / f"k{k:02d}_r{rep}.json"
                if not path.exists():
                    jobs.append((b, k, rep, path))
    if a.limit is not None:
        jobs = jobs[: a.limit]
    print(f"{len(jobs)} runs to do -> {out}")

    def work(job):
        b, k, rep, path = job
        rec = run_one(b, st, k, rep)
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
        tmp.replace(path)
        return path

    failed = 0
    with ThreadPoolExecutor(max_workers=max(1, a.workers)) as ex:
        futs = {ex.submit(work, j): j for j in jobs}
        for i, f in enumerate(as_completed(futs), 1):
            j = futs[f]
            try:
                f.result()
                print(f"[{i}/{len(jobs)}] ok  {j[0].label} k={j[1]} rep={j[2]}")
            except Exception:
                failed += 1
                print(f"[{i}/{len(jobs)}] ERR {j[0].label} k={j[1]} rep={j[2]}", file=sys.stderr)
                out.mkdir(parents=True, exist_ok=True)
                with open(out / "errors.log", "a", encoding="utf-8") as fh:
                    fh.write(f"{j[0].label} k={j[1]} rep={j[2]}\n{traceback.format_exc()}\n")
    print(f"done, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
