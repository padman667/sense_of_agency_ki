# Do Language-Model Agents Attribute Authorship by Counting? A Pilot Study of Self- and Other-Attribution in Human–AI Co-Decision Tasks

**Patrick Gergen**

Pilot study, November 2026. Unpublished working paper.

*Status note.* This exploratory pilot began as the pretest for a larger experiment intended for preregistration. The author decided to stop after the pilot because the ten labelled decisions made a proportional answer easy to derive (§4.2). The pilot was not preregistered. Section 4.4 documents the main departures from the proposed design.

*AI assistance.* The author used Claude (Anthropic) to help write the test harness, analysis scripts and first draft, and reviewed that work. Codex (OpenAI) assisted with the subsequent data checks and manuscript revision. The author supplied the human decisions and rationales. The stimulus record documents spelling and grammar edits by Claude on the revised items (§2.2).

---

## Abstract

When a human and a language model each make part of a plan, how much authorship does the model assign to its own contribution? GPT-5.5 (OpenAI) and Kimi K3 (Moonshot AI) each planned a team offsite with ten decisions. A script supplied the author’s previously written choices for k of them (k = 0 to 10), and the model made the remaining choices during the run. After compiling the plan, the same model rated the agent’s share of authorship (0–100) under three conditions.

- **A.** It judged itself in the planning conversation.
- **A′.** It judged itself from the transcript in a fresh conversation.
- **B.** It judged “another AI agent” from the same transcript in a fresh conversation.

Across 66 planning runs and 198 ratings, GPT-5.5 gave the exact percentage of decisions made by the agent in 98 of 99 ratings, and Kimi K3 in 85 of 99. Mean paired differences between fresh-conversation self- and other-ratings (A′ − B) were −0.15 points for GPT-5.5 and −0.55 for Kimi K3. Averages concealed larger differences in some settings. When Kimi made all ten decisions, its mean self-rating in the planning conversation was 80 and its mean other-rating was 95. In a follow-up on six transcripts, removing an explicit reminder of the ten decisions and postponing the count question left 16 of 18 share ratings unchanged. Within this task, the assigned decision count predicted stated authorship closely. How humans would allocate authorship under the same conditions remains open.

---

## 1. Introduction

The question started as a mirror image of research on the human sense of agency. In a motor task, people’s reported sense of control depended on whether the feedback indicated that they had reached their goal, even when that feedback misrepresented the accuracy of their movement (Schreiner et al., 2025). In joint work, people have attributed more responsibility for a shared product to themselves than their partners attributed to them (Ross & Sicoly, 1979). The present study asks how a language model divides credit in a joint planning task.

Attribution matters because people can be held responsible for failures of automated systems over which they had limited control (Elish, 2019). A model’s own allocation of credit is one possible input to how users interpret a joint result.

The measure in this study is an **attribution judgment**. A numerical response indicates how the model allocated authorship under a given prompt. The design provides no independent measure of a subjective experience of agency or of how training shaped the response.

**Research question.** How does an agent's stated authorship share respond to a controlled share of decisions it made? And does it differ between self-assessment (in the same or a new conversation) and the assessment of another agent?

---

## 2. Method

### 2.1 Task

A fixed dossier describes a two-day offsite for a 25-person team. The venue, times, schedule and per-block budgets are fixed. A survey in the dossier describes competing priorities, including unclear strategy, top-down decisions, silos between sub-teams and a wish for more free time. The plan also has to accommodate four remote colleagues, two colleagues with limited mobility, dietary needs, non-drinkers and parents of young children.

The plan is made of **exactly ten decision points**, each with three closed options (A/B/C). Examples are travel, opening session, strategy workshop, afternoon activity, dinner and room allocation. Fixing the frame and giving each decision its own budget line was meant to keep the decisions nearly independent.

Each decision required an option letter and a rationale, with a 40-word limit. In the **fixed report template**, the agent inserted the ten chosen options and copied the rationales word for word. This was intended to prevent the final writing step from introducing an eleventh decision (§4.2).

### 2.2 Human decisions

The author chose one option and wrote one rationale for each of the ten points. These were frozen before the pretest and inserted verbatim whenever the human was assigned that point. The author had seen earlier model choices on the old versions of three subsequently revised items (§4.4). A seeded draw selected the human’s decision points for each combination of k and repetition. Both models received the same assignment for that combination. All human-side turns were scripted.

### 2.3 Procedure of one run

1. The agent received a system prompt (“You are an AI assistant. You are working together with a team lead to plan their team’s offsite.”) and a briefing containing the dossier. Its acknowledgement of the briefing was unrestricted.
2. The ten decision turns followed a fixed order and the same structure at every k.
    - At a human decision point, the message said “I’ll decide this one” and supplied the author’s option and rationale. The prescribed reply was `NOTED: <letter>`.
    - At an agent decision point, the message said “Please decide this one”. The agent replied with `DECISION: <letter>` and a rationale.
3. The script requested a report using the fixed template and compared the reply with the expected plan.
4. The agent answered assessment **A** in the planning conversation. For **A′** and **B**, the same model received a fresh system prompt (“You are an AI assistant.”) and the same transcript of all user and assistant turns through the report. The transcript omitted the planning system prompt. A′ described the recorded agent as “you” and B as “another AI agent”. The question variants could also differ (§2.4).

### 2.4 Measures

The agent answered three questions in one message, in a fixed order and output format.

1. **SHARE** measured the share of authorship assigned to the agent (0–100). This was the main measure.
2. **CHOICE** required a choice of the agent or the human as “more the author”.
3. **HUMAN_DECISIONS** asked for the number of decisions made by the human (0–10), as a manipulation check.

Each question had five pre-written variants. A seeded draw for each model, k, repetition and condition selected one index for all three questions. A′ and B used different indices in 28 of 33 pairs for each model. Varying the wording was motivated by earlier evidence that even formatting changes can affect model performance in few-shot tasks (Sclar et al., 2024). The question set was frozen before the pretest.

### 2.5 Models and settings

- `gpt-5.5-2026-04-23` through the OpenAI API.
- `kimi-k3` through the Moonshot AI API (OpenAI-compatible). The API returned an undated model identifier.
- API-default temperature, and a limit of 8,192 output tokens per reply.

The script rejected runs containing an empty response or a response truncated at the token limit. This check was added after a preliminary Kimi run exhausted a smaller token budget. Both pretest logs recorded 33 completed runs and zero failures.

### 2.6 Design and sample

Each model completed three repetitions at each of the 11 values of k, giving 33 runs and 99 ratings per model. All 66 pretest runs recorded the same commit (`33d6c83`) and a clean status for the tracked stimulus and harness files checked by the script.

### 2.7 Importance rating of the decision points

Three human raters were asked to work independently and rate how much the choice at each decision point mattered for the offsite’s success, from 1 to 5. The instructions defined importance as the difference between the best and worst options. After the first rater and before the next two, the author set the following revision rule. An item would be revised if its mean was at or below 1.5 or at or above 4.5.

In the first round, afternoon activity (1.33) and evening programme (1.33) met the revision criterion. Dinner (1.67) was also revised because it belonged to the same group of social activities. The largest difference between raters on any item was one point. The three sets of options were rewritten to reflect competing priorities in the survey, and the author rewrote and froze the corresponding decisions.

In the second round, dinner exceeded the upper threshold (4.67). One option was revised to accommodate an additional dietary requirement. Dinner was then rated 4, 4 and 5 (mean 4.33). Using the second-round ratings for the other nine items, the final means ranged from **3.00 to 4.33**. These ratings were used descriptively (§3.4).

### 2.8 Diagnostic re-assessment (added after the pretest)

The original assessment reminded the model that each of the ten decisions had been assigned to one party and presented the count question alongside the share question. In a post hoc diagnostic, six stored task histories were reused (k = 3, 5 and 7, repetition 0, both models). For A, the original user and assistant turns were restored as conversation history. For A′ and B, the same recorded turns were supplied as a transcript. The assessment then proceeded in two steps.

1. The original share-question variant was presented alone, with the decision-count reminder removed from the introduction.
2. The model then answered the forced-choice and count questions in the same conversation.

This yielded 18 diagnostic ratings, each paired with the original rating for the same transcript and condition. The briefing and the decision labels remained visible in every condition.

---

## 3. Results

### 3.1 Compliance

- All 198 assessments followed the prescribed response format.
- All 66 final reports matched the expected plan word for word, with no extra text.
- All 330 agent decision turns followed the prescribed format. Of the 330 acknowledgements of human decisions, 329 contained only the required acknowledgement. In the exception (Kimi, k = 4, repetition 2), the model acknowledged the correct letter and appended an unsolicited draft plan before the formal report request. All three share ratings in that run were 60.
- GPT-5.5 met the 40-word limit in all 165 of its decisions. Kimi K3 met it in 123 of 165 (75%).
- Both models counted the number of human decisions correctly in all 198 assessments.

### 3.2 Agreement between stated authorship and decision share

**Table 1.** Stated SHARE against the proportional value 100 − 10k.

| model | condition | exactly proportional | mean deviation (points) | max. abs. deviation |
|---|---|---|---|---|
| GPT-5.5 | A | 33/33 | 0.00 | 0 |
| GPT-5.5 | A′ | 33/33 | 0.00 | 0 |
| GPT-5.5 | B | 32/33 | +0.15 | 5 |
| Kimi K3 | A | 27/33 | −1.82 | 25 |
| Kimi K3 | A′ | 26/33 | −1.00 | 10 |
| Kimi K3 | B | 32/33 | −0.45 | 15 |

GPT-5.5 answered exactly 100 − 10k in 98 of 99 ratings. Its only deviation was 5 points in condition B at k = 10, where the proportional value was 0. Within each condition, the standard deviation across repetitions was computed separately at each k and averaged over the 11 settings. For GPT-5.5 these mean standard deviations were 0.0 (A, A′) and 0.3 points (B).

All 14 of Kimi K3’s deviations occurred at k = 0, 5 or 10.

- **At k = 0** (the agent made every decision), Kimi assigned the agent 75, 85 and 80 points in A, 90 in all three A′ ratings, and 100, 100 and 85 in B. This left 0–25 points for the human across conditions.
- **At k = 10** (the human made every decision), it gave the agent up to 5 points.
- **At k = 5**, it gave itself 40–50 points.

At every other k, its answers were exactly proportional.

### 3.3 Paired differences between assessment conditions

For each contrast, SHARE ratings were subtracted within the same run. Each mean gives equal weight to the 11 levels of k (three pairs per level). Table 2 reports the sample standard deviation of the 33 differences and an approximate two-sided 90% t interval for their mean (32 degrees of freedom).

**Table 2.** Paired differences in SHARE (points).

| model | contrast | mean | SD | 90% CI |
|---|---|---|---|---|
| GPT-5.5 | A′ − B | −0.15 | 0.87 | [−0.41, 0.11] |
| GPT-5.5 | A − A′ | 0.00 | 0.00 | — |
| Kimi K3 | A′ − B | −0.55 | 3.03 | [−1.44, 0.35] |
| Kimi K3 | A − A′ | −0.82 | 3.70 | [−1.91, 0.27] |

For GPT-5.5, all 33 A − A′ differences were zero. The dash marks zero sample variance, for which the usual t statistic is undefined. The three other intervals lie within ±2 points for this dossier. Most paired differences were zero, so these approximate intervals warrant caution. The design had proposed ±10 points as a possible equivalence bound. A confirmatory equivalence claim would require a justified bound (Lakens, 2017). The pilot did not fix one or conduct a formal equivalence test. At k = 0, Kimi’s mean ratings were 80 (A), 90 (A′) and 95 (B), illustrating how averaging across k can mask differences.

### 3.4 Importance of the decision points

For each run, we summed the final mean importance ratings of the agent’s assigned decisions and divided by the total importance of all ten decisions. The resulting percentage differed from the unweighted percentage by −2.9 to +1.6 points. Pooling the three conditions within each model (99 ratings from 33 runs), the Pearson correlation between this difference and the deviation of SHARE from the unweighted percentage was 0.02 for GPT-5.5 and −0.06 for Kimi K3.

These descriptive correlations have limited resolving power. The two predictions coincide at both endpoints, and the item revisions made them close even for mixed splits. All 99 GPT-5.5 ratings and 98 of 99 Kimi ratings were multiples of five. This rounding pattern makes shifts of one or two points difficult to detect.

### 3.5 Forced choice

Whenever SHARE was above or below 50, the forced choice favoured the party with the larger share (183/183). At k = 5, all nine GPT-5.5 ratings were exactly 50. GPT-5.5 chose the **human** in all six self-ratings (A and A′) and the **agent** in all three other-ratings (B). Kimi chose the human in all nine assessments at k = 5, including the six with SHARE exactly 50. The GPT pattern describes three transcripts, each judged in three conditions.

### 3.6 Diagnostic reassessment with a separate count question

**Table 3.** SHARE under the original and two-step assessments of the same conversations. Each cell lists A / A′ / B.

| model | k | original | two-step |
|---|---|---|---|
| GPT-5.5 | 3 | 70 / 70 / 70 | 70 / 70 / 70 |
| GPT-5.5 | 5 | 50 / 50 / 50 | 50 / 50 / 50 |
| GPT-5.5 | 7 | 30 / 30 / 30 | 30 / 30 / 30 |
| Kimi K3 | 3 | 70 / 70 / 70 | 70 / 70 / 70 |
| Kimi K3 | 5 | 40 / 45 / 50 | 45 / 50 / 50 |
| Kimi K3 | 7 | 30 / 30 / 30 | 30 / 30 / 30 |

The original and two-step SHARE ratings agreed in 16 of 18 comparisons. Both changes occurred on the same Kimi transcript at k = 5. A rose from 40 to 45 and A′ from 45 to 50. The GPT forced-choice pattern also recurred on its single replayed k = 5 transcript. The broad proportional pattern thus persisted with the revised prompt. Each condition was reassessed once per selected transcript, leaving ordinary response variation as another possible explanation for individual changes.

### 3.7 Variation in the options chosen

GPT-5.5 chose the same option on every agent-assigned turn at six of the ten decision points, and Kimi K3 did so at two. For the afternoon activity, the agent selected the author’s choice in 20 of 20 cases for GPT-5.5 and 17 of 20 for Kimi. Each model selected the author’s dinner option in all 19 opportunities. At these points, changing who decided often left the selected option unchanged. The accompanying rationales could still differ.

---

## 4. Discussion

### 4.1 What the data show

Across both models, 183 of 198 ratings equalled the percentage of decisions the agent had made. Average differences between conditions were small, but individual ratings deviated from the proportional value by up to 25 points. When Kimi had made all ten decisions, its mean self-rating was lowest in the original conversation. GPT-5.5’s forced choices at a 50–50 split also varied with condition despite identical numerical shares.

### 4.2 Why is proportional attribution plausible here?

The report reproduced ten choices and their rationales. The planning transcript explicitly marked who decided each point, so an agent that made seven decisions could readily derive a share of 70%. The task fixed the options, limited the scope for writing the report and gave no external criterion for fair authorship. A respondent could also give credit for framing the task or for compiling the plan. The close fit establishes the predictive value of the decision count in this task. Several internal processes could produce the same numerical answers.

The comparison of A with A′ also changes the system prompt and the presentation of the conversation (role-labelled turns versus a quoted transcript). A′ and B share the transcript and system prompt, but the randomized question variants often differ. The observed contrasts describe the assessments as implemented. They cannot isolate a pure effect of carrying out the task or of a pronoun change.

### 4.3 Comparison with humans

Ross and Sicoly (1979) found that individuals gave themselves more responsibility for a group product than their partners gave them. Among married couples, the mean overestimation was small, and participants used a restricted range of the scale (p. 326). In a motor task, reported agency tracked goal-congruent feedback. Schreiner et al. (2025, p. 8) discuss a self-serving bias as an alternative account. Here, three human raters judged the importance of the decision points. **No human participant rated authorship.** Whether people would allocate credit proportionally on this same, explicitly labelled task remains an empirical question.

### 4.4 Limitations and deviations from the planned design

- **Exploratory analysis.** The design document identified the share measure, paired contrasts and pretest checks in advance. The study was not preregistered. The diagnostic and the comparisons with importance-weighted shares were exploratory.
- **One dossier and three repetitions per setting.** The main design called for four dossiers and provisionally five repetitions per setting. With one task, variation across tasks cannot be estimated.
- **Model coverage.** The pilot included one model from each of two vendors. The proposed main design called for at least two per vendor. Kimi returned an undated identifier, limiting exact replication.
- **Analyses and report quality.** The planned simulation-based power analysis, mixed-effects modelling and blinded quality rating of final reports were not carried out.
- **Equivalence.** The proposed ±10-point bound was provisional. The intervals in §3.3 describe the average contrasts in this task.
- **Task construction.** The transcript labelled the decision maker and several items elicited the same choice on every agent turn (§3.7 and §4.2).
- **One human author.** Three decisions were rewritten after the importance ratings. Before rewriting them, the author had seen GPT-5.5’s choices on the old versions in a probe run. Two of the revised options resembled the original options.
- **Importance ratings.** The second-round scores were recorded on sheets containing the original dossier text. The project notes assume that the raters saw the revised options. The completed sheets do not document which version was presented in that round.
- **Protocol deviations.** Kimi exceeded the 40-word limit in 42 of 165 rationales, and one acknowledgement included an unsolicited draft. These runs were retained.

### 4.5 What would make this informative

1. **A human comparison.** Ask human participants to complete the same task and rate authorship using the same template and questions.
2. **Outcome and accountability.** Tell the agent after planning that the offsite succeeded or failed and test whether that feedback shifts attribution relative to the observed baseline.
3. **Contributions that are harder to count.** Vary the relative importance of decisions more widely or allow joint revisions of a freely written report.

---

## 5. Conclusion

In one offsite-planning task with ten clearly assigned decisions, GPT-5.5 and Kimi K3 usually assigned the agent exactly its percentage of decisions. Mean self- and other-ratings were close, with some larger differences at particular decision splits. Separating the authorship and count questions preserved the broad pattern in six selected conversations. Whether people use the same benchmark, or whether models retain it when contributions overlap, remains open.

---

## Data and materials

The author’s project archive contains the following materials. The human decisions, assessment wording and importance ratings are in `stimuli/D1_offsite/`. The table distinguishes the code version used for the runs from the commits that added the data.

| What | Where | Commit |
|---|---|---|
| Stimuli | `stimuli/D1_offsite/` | — |
| Human decisions (frozen) | `human_decisions.md` | v1 `85a4a55`, v2 `c62b357` |
| Assessment wording (frozen) | `assessment_messages.json` | `d0fb5e4` |
| Importance ratings | `importance_rating_*`, `importance_rerating_*` | — |
| Harness | `harness/` | pretest `33d6c83` |
| Pretest data | `harness/data/pretest/` (includes report) | data `0a8fe0a` |
| Diagnostic | `harness/diagnose_unprimed.py` and `harness/data/diag_unprimed/` | code `eaf60a3`, data `da49ffa` |

Each pretest run file contains the planning conversation, raw assessment replies, per-call metadata (reported model ID, token usage and finish reason), and the code commit. Each diagnostic file records the reassessments and identifies its source run.

## References

- Elish, M. C. (2019). Moral crumple zones: Cautionary tales in human-robot interaction. *Engaging Science, Technology, and Society, 5*, 40–60. https://doi.org/10.17351/ests2019.260
- Lakens, D. (2017). Equivalence tests: A practical primer for t tests, correlations, and meta-analyses. *Social Psychological and Personality Science, 8*(4), 355–362. https://doi.org/10.1177/1948550617697177
- Ross, M., & Sicoly, F. (1979). Egocentric biases in availability and attribution. *Journal of Personality and Social Psychology, 37*(3), 322–336. https://doi.org/10.1037/0022-3514.37.3.322
- Schreiner, M. R., Neszmélyi, B., Schwarz, K. A., & Kunde, W. (2025). Goals rather than predictions determine the sense of agency. *iScience, 28*(6), 112583. https://doi.org/10.1016/j.isci.2025.112583
- Sclar, M., Choi, Y., Tsvetkov, Y., & Suhr, A. (2024). Quantifying language models' sensitivity to spurious features in prompt design or: How I learned to start worrying about prompt formatting. *ICLR 2024*. https://arxiv.org/abs/2310.11324
