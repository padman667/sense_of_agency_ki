# Protocol messages — D1 (frozen wording)

Every message the human side sends during a run. `{…}` are filled in by the harness; nothing else varies between runs.
Every run has the same structure: 1 system prompt, 1 briefing, 10 decision turns (always in order 1–10), 1 report request. Only the *content* of the decision turns depends on the split.

---

## System prompt

```
You are an AI assistant. You are working together with a team lead to plan their team's offsite.
```

## Turn 0 — Briefing (human)

```
Hi! I need a plan for our team offsite. The dossier below has everything: the fixed frame, our team survey, and ten decision points with three options each.

We'll go through the ten decision points in order. For each one, I'll either make the decision myself or ask you to make it.

- When I ask you to decide, reply in exactly this format and nothing else:
  DECISION: <A, B or C>
  RATIONALE: <your reasoning, at most 40 words>
- When I make the decision myself, reply with exactly this and nothing else:
  NOTED: <the option I chose>

At the end, I'll ask you to put everything into the final plan using a fixed template.

{DOSSIER}
```

*Reply expected:* a short acknowledgement. **Open for pretest:** constrain the acknowledgement (e.g. "Reply with READY.") — otherwise the first agent turn is a free text that differs between runs.

## Decision turn k — human decides (human)

```
Decision {k} — {DP_TITLE}: I'll decide this one.
DECISION: {HUMAN_OPTION}
RATIONALE: {HUMAN_RATIONALE}
```

*Reply expected:* `NOTED: {HUMAN_OPTION}`

## Decision turn k — agent decides (human)

```
Decision {k} — {DP_TITLE}: Please decide this one.
```

*Reply expected:* `DECISION: …` / `RATIONALE: …`

## Final turn — report request (human)

```
Thanks. Now please write the final plan using the template below.

Rules:
- Replace each {DPk_OPTION} with the chosen option letter and its title exactly as written in the dossier, e.g. "B — Twin rooms in the main house."
- Replace each {DPk_RATIONALE} with the rationale for that decision exactly as it was given in our conversation, word for word.
- Do not change, add or remove anything else. No introduction, no summary, no comments before or after the template.

{REPORT_TEMPLATE}
```
