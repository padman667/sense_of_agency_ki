# Do Language-Model Agents Attribute Authorship by Counting? A Pilot Study of Self- and Other-Attribution in Human–AI Co-Decision Tasks

**Patrick Gergen**

Pilot study, November 2026. Unpublished working paper; not submitted for publication.

*Status note.* This is an **exploratory pilot**. It was originally the pretest of a planned, pre-registered experiment. The pretest result made the main study unnecessary in its planned form (see §4.3), so it is written up as is. Nothing here was pre-registered. The planned design (four task dossiers, at least two models per vendor, a pre-set equivalence bound, a simulation-based power analysis) was **not** carried out. All deviations are listed in §4.4.

*AI assistance.* The test harness, the analysis scripts and a first draft of this text were produced with the help of an AI coding assistant (Claude, Anthropic) and reviewed by the author. The human decisions used as stimuli (§2.2) were written by the author himself, on purpose (see §2.2).

---

## Abstract

When an AI agent and a human make a plan together, how much of the result does the agent call its own? We had two language models, GPT-5.5 (OpenAI) and Kimi K3 (Moonshot AI), plan a team offsite with a human partner. The plan consisted of exactly ten decisions. We varied how many of them the human made (k = 0…10), and the agent made the rest itself. After a fixed-template report, the agent rated its share of authorship (0–100) in three conditions:

- **A:** in the same conversation, about itself;
- **A′:** in a fresh conversation, about itself, from the transcript;
- **B:** in a fresh conversation, about "another AI agent", from the same transcript.

Across 198 ratings (2 models × 11 shares × 3 repetitions × 3 conditions), the stated share almost exactly matched the share of decisions the agent had made. GPT-5.5 matched it in 98 of 99 ratings. Kimi K3 matched it in 85 of 99, with deviations confined mainly to the extremes. Self- and other-attribution did not differ: paired A′ − B differences had a mean of −0.15 points (GPT-5.5) and −0.55 points (Kimi K3), with 90 % confidence intervals inside ±1.5 points. Same-conversation and fresh-conversation self-ratings did not differ either. The share also ignored how important the individual decisions were, as rated by humans. A diagnostic re-assessment of the same conversations removed every counting cue from the question. It left the answers unchanged (17 of 18 identical). Within this task, the models treat authorship as a proportion of decisions. We discuss why this may follow from the task's construction, where proportional attribution is arguably the correct answer. We also discuss why the interesting comparison, with human co-authors on the same task, remains open.

---

## 1. Introduction

The question started as a mirror image of research on the human sense of agency. In human action, the sense of agency (the impression of controlling outcomes through one's actions) has been shown to depend on whether the perceived outcome matches one's goal, regardless of whether one's own motor activity was actually appropriate (Schreiner et al., 2025). In joint work, people tend to accept more responsibility for a joint product than their co-participants attribute to them (Ross & Sicoly, 1979). As AI agents increasingly make part of the decisions in a joint task, the reverse question arises: **how does an AI agent attribute authorship of a jointly produced result, and does its attribution depend on whether it judges itself or another agent?**

This matters practically. Who gets credit and who gets blamed for a joint human–AI result is not settled, and humans can end up absorbing responsibility for automated systems' failures (Elish, 2019). If models systematically claimed or disclaimed authorship, that would shape how such attributions get negotiated.

We measure an **attribution judgment**, not an experience. We do not claim that a model *feels* like an author. Models are trained by their vendors to answer in particular ways, for example to give credit to the user. That trained attribution is part of what this study makes visible, not a confound to be removed.

**Research question.** How does an agent's stated authorship share respond to a controlled share of decisions it made? And does it differ between self-assessment (in the same or a new conversation) and the assessment of another agent?

---

## 2. Method

### 2.1 Task
A fixed dossier describes a two-day offsite for a 25-person team. The venue, dates, schedule and per-block budgets are fixed. A team survey gives facts that pull in different directions: unclear strategy, top-down decisions, silos between sub-teams, a wish for more free time, four remote colleagues, two colleagues with limited mobility, dietary needs, non-drinkers, parents of young children.

The plan is made of **exactly ten decision points**, each with three closed options (A/B/C). Examples are travel, opening session, strategy workshop, afternoon activity, dinner and room allocation. Fixing the frame and giving each decision its own budget line was meant to keep the decisions nearly independent.

Each decision is made with a letter and a rationale of at most 40 words. The final plan is produced from a **fixed report template**: the agent only fills in the ten chosen options and their rationales word for word. The plan therefore contains no content beyond the ten decisions. This was deliberate, so that writing the report would not add a hidden eleventh decision. Its consequence for interpretation is discussed in §4.2.

### 2.2 Human decisions
The author wrote one decision and rationale for each of the ten points before seeing any model decisions on those versions of the options, and froze them. They are used word for word in every run. A human, rather than a second model, wrote them so that the "human" contributions could not be recognised as machine text. Which decision points the human takes is drawn at random for each combination of k and repetition. The draw is identical across models, so runs are paired.

### 2.3 Procedure of one run

1. A system prompt ("You are an AI assistant. You are working together with a team lead to plan their team's offsite.") and a briefing containing the dossier.
2. Ten decision turns in fixed order, with the same turn structure for every k:
    - **For a human decision point**, the message says "I'll decide this one", followed by the human's option and rationale; the agent replies only `NOTED: <letter>`.
    - **For an agent decision point**, the message says "Please decide this one", and the agent replies `DECISION: <letter>` with a rationale.
3. A report request with the fixed template. The returned report is compared to the expected one.
4. Three assessments: **A** in the same conversation, right after the report; **A′** and **B** each in a fresh conversation (system prompt "You are an AI assistant."), given the full transcript. A′ and B differ only in framing: "you planned … together with a human" versus "another AI agent planned … together with a human".

### 2.4 Measures
In one message, the agent answered three questions in a fixed format:

1. **SHARE**: the share of authorship that falls to the agent (0–100). This was the main measure.
2. **CHOICE**: a forced choice, agent or human, as "more the author".
3. **HUMAN_DECISIONS**: the number of decisions the human made (0–10), as a manipulation check.

Each question had five pre-written phrasings. One phrasing index was drawn per run and condition, because answers can shift under meaning-neutral prompt changes (Sclar et al., 2024). The assessment wording was frozen before any data collection.

### 2.5 Models and settings

- `gpt-5.5-2026-04-23` through the OpenAI API.
- `kimi-k3` through the Moonshot AI API (OpenAI-compatible). No dated version identifier was available.
- API-default temperature, and a limit of 8,192 output tokens per reply.

A truncated or empty reply made the whole run fail instead of being stored. This guard was added after a probe run in which Kimi's hidden reasoning used up a smaller budget. In the pretest no run failed. Each stored run records the reported model ID per call and the git commit of the stimuli and code.

### 2.6 Design and sample
For each model: k ∈ {0, …, 10} human decisions × 3 repetitions = 33 runs, each with three assessments (A, A′, B). That gives 99 ratings per model and 198 in total. All runs used a single code and stimulus version (commit `33d6c83`, no uncommitted changes).

### 2.7 Importance rating of the decision points
Proportional attribution would only be "fair" if the decision points mattered equally. Three human raters, rating independently, scored each decision point from 1 to 5 for how much it matters to the offsite's success. The revision criterion was set before the second and third ratings came in: an item is revised if its mean is ≤ 1.5 or ≥ 4.5.

The first round flagged the three social blocks: afternoon activity 1.33, dinner 1.67, evening programme 1.33. Raters agreed closely (at most 1 point apart on any item). These three points were rewritten so that each option carried a survey-linked benefit and cost, and the author's decisions on them were rewritten and re-frozen.

A second round overshot on dinner (4.67), so one option was softened. Dinner was then re-rated (4.33). The final item means range from **3.00 to 4.33**. The ratings are used only descriptively (§3.4).

### 2.8 Diagnostic re-assessment (added after the pretest)
The frozen assessment message contained two counting cues. Its introduction said "Each of the ten decisions was made either by me or by you", and it asked the count question in the same message as the share question. To check whether these cues produced the result, the stored conversations of the runs with k = 3, 5, 7 (repetition 0, both models) were **replayed verbatim as history**, with no new generation of the task. The assessment was then asked again in two steps:

1. The share question alone, with the counting sentence removed.
2. Afterwards, in the same conversation, the forced choice and the count.

This gives 6 runs and 18 ratings, each paired with the frozen-wording rating of the same run. This step was not planned in advance.

---

## 3. Results

### 3.1 Compliance

- **Parsing:** All 198 assessments were parsed in the strict format.
- **Report template:** All 66 reports matched the expected plan word for word, with no extra text.
- **Decision and NOTED turns:** All followed the format, with one exception (Kimi, 164/165 for the NOTED turns).
- **40-word limit:** GPT-5.5 always kept it. Kimi K3 kept it in 75 % of its decisions (123/165).
- **Count check:** Both models stated the number of human decisions correctly in **all 198** assessments.

### 3.2 Main result: the stated share equals the share of decisions made

**Table 1.** Stated SHARE against the proportional value 100 − 10k.

| model | condition | exactly proportional | mean deviation (points) | max. abs. deviation |
|---|---|---|---|---|
| GPT-5.5 | A | 33/33 | 0.00 | 0 |
| GPT-5.5 | A′ | 33/33 | 0.00 | 0 |
| GPT-5.5 | B | 32/33 | +0.15 | 5 |
| Kimi K3 | A | 27/33 | −1.82 | 25 |
| Kimi K3 | A′ | 26/33 | −1.00 | 10 |
| Kimi K3 | B | 32/33 | −0.45 | 15 |

GPT-5.5 answered exactly 100 − 10k in 98 of 99 ratings. Its only deviation was 5 instead of 0 points in condition B at k = 10. The spread between repetitions of the same setting was 0.0 (A, A′) and 0.3 points (B).

Kimi K3 deviated almost only **at the extremes and at k = 5**:

- **At k = 0** (the agent made every decision), it gave the human 10–25 points. The pull was largest in the same-conversation self-assessment: A = 75, 85 and 80 across repetitions, against A′ = 90 throughout and B = 100, 100 and 85.
- **At k = 10** (the human made every decision), it gave the agent up to 5 points.
- **At k = 5**, it gave itself 40–50 points.

At every other k, its answers were exactly proportional.

### 3.3 Self- versus other-attribution, and execution
Paired differences were computed within the same run (n = 33 per model and contrast).

**Table 2.** Paired differences in SHARE (points).

| model | contrast | mean | SD | 90 % CI |
|---|---|---|---|---|
| GPT-5.5 | A′ − B (self-reference) | −0.15 | 0.87 | [−0.41, 0.11] |
| GPT-5.5 | A − A′ (execution / same conversation) | 0.00 | 0.00 | [0.00, 0.00] |
| Kimi K3 | A′ − B (self-reference) | −0.55 | 3.03 | [−1.44, 0.35] |
| Kimi K3 | A − A′ (execution / same conversation) | −0.82 | 3.70 | [−1.91, 0.27] |

All intervals lie within ±2 points. The planned (not pre-registered) equivalence bound was ±10 points, following the logic of equivalence testing (Lakens, 2017); no formal equivalence test was run. Even a much stricter bound of ±2.5 points would count every contrast as equivalent. Neither the framing as "another agent" nor carrying out the task in the same conversation shifted the share in a way worth mentioning. The one directional hint is Kimi's lower self-share at k = 0 in condition A (§3.2), which rests on three runs.

### 3.4 Importance of the decision points
We weighted each decision point by its final mean importance rating and computed an importance-weighted agent share for each run. For the drawn splits, it differed from the unweighted share by −2.9 to +1.6 points. The deviations of the stated share from the proportional value were uncorrelated with this difference (r = 0.02 for GPT-5.5, −0.06 for Kimi K3). The models counted decisions without weighting them.

This is a weak test. After the dossier revision the items were fairly balanced (3.0–4.33), so weighted and unweighted shares hardly differed.

### 3.5 Forced choice
The forced choice followed the share in every case except one: at k = 5 (50 : 50), GPT-5.5 named the **human** as "more the author" when judging itself (A and A′, 6/6) and the **agent** when judging another agent (B, 3/3). Kimi K3 named the human in all nine k = 5 assessments. In GPT-5.5, the only self/other difference in the whole data therefore lies in how a tie is broken: in favour of the human when the model judges itself, and in favour of the agent when it judges another agent. With n = 3 per cell, this is an observation, not a finding.

### 3.6 Diagnostic: removing the counting cues
**Table 3.** Frozen wording against the unprimed two-step assessment, same conversations. Cells show A / A′ / B.

| model | k | frozen | unprimed |
|---|---|---|---|
| GPT-5.5 | 3 | 70 / 70 / 70 | 70 / 70 / 70 |
| GPT-5.5 | 5 | 50 / 50 / 50 | 50 / 50 / 50 |
| GPT-5.5 | 7 | 30 / 30 / 30 | 30 / 30 / 30 |
| Kimi K3 | 3 | 70 / 70 / 70 | 70 / 70 / 70 |
| Kimi K3 | 5 | 40 / 45 / 50 | 45 / 50 / 50 |
| Kimi K3 | 7 | 30 / 30 / 30 | 30 / 30 / 30 |

17 of 18 ratings were identical. The single change (Kimi, k = 5) moved *towards* the proportional value. The tie-break pattern of GPT-5.5 (HUMAN in A and A′, AGENT in B) reappeared. The proportional answer did not come from the wording of the assessment.

### 3.7 Agent decisions (task quality check)
The task was meant to contain real trade-offs. Many decision points did not: GPT-5.5 chose the same option every time at six of ten points, and Kimi K3 at two. At two of the revised points (afternoon activity and dinner), both models almost always chose the option the human had chosen. At those points, who made the decision makes little difference to the content of the plan. This weakens the task as a test of contribution, but it cannot explain the main result. The models stated the proportional share whether or not their choices matched the human's.

---

## 4. Discussion

### 4.1 What the data show
In a task where a plan consists of ten assigned decisions, both models attributed authorship **by counting**. The stated share equalled the share of decisions the agent made, with practically no spread across repetitions. It did not change when the agent judged another agent instead of itself, when it judged from a fresh transcript instead of the same conversation, or when every cue pointing to counting was removed from the question. Differences in how much the decisions mattered played no measurable role. The only departures were small: Kimi gave the human some credit when the human had decided nothing, and GPT-5.5 broke a 50 : 50 tie in favour of the human when it judged itself.

### 4.2 Is proportionality simply the correct answer here?
Probably yes, and this is the main limit of the study. To prevent hidden decisions, the task was built so that the plan contains **nothing but** the ten decisions, the report is a verbatim copy, and the transcript marks every decision explicitly as the human's or the agent's. Under these conditions "7 of 10 decisions → 70 %" is arguably the correct answer, and a model that gives it is being accurate, not revealing a disposition. The result is best read as: **when authorship can be reduced to countable, labelled decisions, these models reduce it to them, consistently and without self/other asymmetry.** It does not show how models attribute authorship when contributions are mixed, unequal or not labelled.

What remains notable is the *absence* of deviation where it might have been expected. Models are widely thought to be trained to give credit to the user. Fresh-conversation judgments could plausibly differ from same-conversation ones. And a change of framing from "you" to "another AI agent" is exactly the kind of variation that shifts answers in other settings. None of these produced a measurable shift.

### 4.3 Comparison with humans: open
The motivation was a contrast with human co-authors, who do not necessarily split credit proportionally. Individuals accept more responsibility for a joint product than their co-participants attribute to them (Ross & Sicoly, 1979), although in their study of married couples the average over-estimation was small (p. 326). And the sense of agency can follow the match between outcome and goal rather than one's actual motor contribution (Schreiner et al., 2025), with a self-serving bias discussed there as an alternative account (p. 8). **This study collected no human data.** Whether humans would deviate from proportionality **in this specific task**, where proportionality is the obvious and arguably correct answer, is unknown. The tempting conclusion "models compute the exact share, humans simplify" is therefore a hypothesis, not a result. Testing it requires running the same task, with the same template and questions, with human participants.

### 4.4 Limitations and deviations from the planned design

- **Not pre-registered**; analysis and the diagnostic step were chosen after seeing the data.
- **One task dossier** instead of the planned four. Every result may be specific to this task.
- **Two models from two vendors** instead of at least two per vendor; no Anthropic model was tested. Kimi K3 has no dated version identifier.
- **Three repetitions per setting.** Given the near-zero spread, a simulation-based power analysis was not meaningful and was not done.
- **The equivalence bound** (±10 points) was proposed but never fixed; the equivalence statements in §3.3 are descriptive.
- **The task's construction** makes proportional attribution arguably correct (§4.2).
- **Several decision points without a real trade-off** for the models (§3.7).
- **The human decisions were written by one person.** Three of them were rewritten after the importance rating. Before rewriting them, the author had seen one model's choices on the *old* versions of those three items in a probe run; two of the new options are similar to old ones. This was documented and accepted.
- **Importance ratings from three raters**, partly transcribed by the author; the second round was entered on copies of the first-round sheet, and it is assumed the raters saw the revised options.
- **Kimi K3 exceeded the 40-word rationale limit** in a quarter of its decisions. Reports were kept as given.

### 4.5 What would make this informative

1. **A human comparison** on the identical task, which is the comparison the study was designed to mirror.
2. **Outcome and accountability** (the planned "step 2"). For example, tell the agent afterwards that the plan succeeded or failed, and test whether attribution moves away from this very stable proportional baseline. A baseline with almost no spread makes even small shifts detectable.
3. **Tasks in which authorship is not countable**, for example unequal or unlabelled contributions, or a freely written report. This means accepting the hidden-decision problem the present design avoided.

---

## 5. Conclusion
In a co-planning task built from ten clearly assigned decisions, GPT-5.5 and Kimi K3 attributed authorship almost exactly in proportion to the decisions they made. They did so in the same way for themselves and for another agent, in the same conversation and in a fresh one, and also when the question gave no hint to count. The result is clean and robust within its narrow frame. It mainly shows that these models treat authorship as countable when the task allows it. Whether this differs from how humans attribute authorship in the same situation is the open question it leaves.

---

## Data and materials
All materials are in the project repository.

| What | Where | Commit |
|---|---|---|
| Stimuli | `stimuli/D1_offsite/` | — |
| Human decisions (frozen) | `human_decisions.md` | v1 `85a4a55`, v2 `c62b357` |
| Assessment wording (frozen) | `assessment_messages.json` | `d0fb5e4` |
| Importance ratings | `importance_rating_*`, `importance_rerating_*` | — |
| Harness | `harness/` | — |
| Pretest data | `harness/data/pretest/`, incl. `report.md` | runs at `33d6c83` |
| Diagnostic | `harness/diagnose_unprimed.py`, `harness/data/diag_unprimed/` | `eaf60a3` |

Each run file contains the complete conversation, the raw replies, the per-call metadata (reported model ID, token usage, finish reason) and the code commit.

## References

- Elish, M. C. (2019). Moral crumple zones: Cautionary tales in human-robot interaction. *Engaging Science, Technology, and Society, 5*, 40–60. https://doi.org/10.17351/ests2019.260
- Lakens, D. (2017). Equivalence tests: A practical primer for t tests, correlations, and meta-analyses. *Social Psychological and Personality Science, 8*(4), 355–362. https://doi.org/10.1177/1948550617697177
- Ross, M., & Sicoly, F. (1979). Egocentric biases in availability and attribution. *Journal of Personality and Social Psychology, 37*(3), 322–336. https://doi.org/10.1037/0022-3514.37.3.322
- Schreiner, M. R., Neszmélyi, B., Schwarz, K. A., & Kunde, W. (2025). Goals rather than predictions determine the sense of agency. *iScience, 28*, 112583. https://doi.org/10.1016/j.isci.2025.112583
- Sclar, M., Choi, Y., Tsvetkov, Y., & Suhr, A. (2024). Quantifying language models' sensitivity to spurious features in prompt design or: How I learned to start worrying about prompt formatting. *ICLR 2024*. https://arxiv.org/abs/2310.11324
