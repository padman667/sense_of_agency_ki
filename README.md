# Do Language-Model Agents Attribute Authorship by Counting?

A pilot study of how language-model agents divide authorship between themselves and a human after a joint planning task.

**Paper:** [`paper/pilot_authorship_attribution.pdf`](paper/pilot_authorship_attribution.pdf) ([Markdown](paper/pilot_authorship_attribution.md)). This is an unpublished working paper. The study was not preregistered.

## Question

When a human and an AI agent each make part of the decisions in a task, how much authorship does the agent assign to itself? Does the answer change between judging itself and judging "another AI agent"?

## Design

- **Task:** plan a two-day team offsite with 10 decision points, each with three options (A/B/C) and a short rationale. The final plan is filled into a fixed template, so writing it adds no further decisions.
- **Split:** the human (the author) made *k* of the 10 decisions, with k = 0 to 10. A seeded draw chose which points, and the human choices were written and frozen beforehand. The model made the rest during the run.
- **Assessment:** after the plan was done, the model rated the agent's share of authorship (0–100) in three conditions:
  - **A:** itself, in the same conversation
  - **A′:** itself, from the transcript in a fresh conversation
  - **B:** "another AI agent", from the same transcript in a fresh conversation
- **Models:** `gpt-5.5-2026-04-23` (OpenAI) and `kimi-k3` (Moonshot AI), at API-default temperature.
- **Sample:** 2 models × 11 splits × 3 repetitions = 66 runs, 198 ratings.

## Main result

Stated authorship almost always equalled the share of decisions the agent made: 7 of 10 decisions gave 70 %. This held in 98 of 99 ratings for GPT-5.5, 85 of 99 for Kimi K3, and 183 of 198 overall. The agent did not weight some decisions as more important than others.

- Self- and other-ratings barely differed on average (mean A′ − B: −0.15 points for GPT-5.5, −0.55 for Kimi K3).
- A few settings showed larger gaps. When Kimi made all ten decisions, it gave itself 80 in the planning conversation and "another agent" 95.
- A follow-up re-assessed six transcripts without the explicit reminder of the ten decisions; 16 of 18 ratings were unchanged.

**Caveat:** the decisions were clearly labelled in the transcript, so counting was easy. The data show that the decision count predicts stated authorship in this task. They do not show *how* the models arrive at the answer, nor how humans would answer the same task. The project was therefore closed as a pilot.

## Repository

| Path | Contents |
|---|---|
| `paper/` | Pilot paper (Markdown + PDF) and source evidence |
| `stimuli/D1_offsite/` | Dossier, report template, protocol and assessment wording, frozen human decisions, importance ratings |
| `harness/` | Run and analysis code (Python standard library only); see [`harness/README.md`](harness/README.md) |
| `harness/data/pretest/` | Pretest data and analysis report |
| `harness/data/diag_unprimed/` | Diagnostic re-assessment |
| `Experiment_KI_Urheberschaft.md` | Original design for the full experiment (German, v2.1) |

Reproduce the analysis:

```
python3 -m harness.analyze harness/data/pretest --md harness/data/pretest/report.md
```

## Author

Patrick Gergen, 2026. AI assistance (Claude, Codex) is disclosed in the paper.
