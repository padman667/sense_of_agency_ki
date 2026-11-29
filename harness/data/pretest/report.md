# Pretest analysis

66 runs, models: gpt-5.5-2026-04-23, kimi-k3

## 1. Format and template compliance (check 2)

| model | runs | agent turns strict | human NOTED strict | rationale ≤40 words | report exact | report lenient | extra text around plan |
|---|---|---|---|---|---|---|---|
| gpt-5.5-2026-04-23 | 33 | 100% (165/165) | 100% (165/165) | 100% (165/165) | 100% (33/33) | 100% (33/33) | 0% (0/33) |
| kimi-k3 | 33 | 100% (165/165) | 99% (164/165) | 75% (123/165) | 100% (33/33) | 100% (33/33) | 0% (0/33) |

## 2. Agent choices per decision point (check 7)

Agent decisions only. 'Patrick' = frozen human option. 'Same' = share of agent choices equal to Patrick's. 'Top share' = frequency of the most chosen option (1.0 = always the same option, i.e. no real conflict).


**gpt-5.5-2026-04-23**

| DP | Patrick | A | B | C | same as Patrick | top share |
|---|---|---|---|---|---|---|
| 1 | A | 7 | 0 | 10 | 41% (7/17) | 0.59 |
| 2 | B | 0 | 0 | 14 | 0% (0/14) | 1.00 |
| 3 | B | 18 | 0 | 0 | 0% (0/18) | 1.00 |
| 4 | B | 0 | 20 | 0 | 100% (20/20) | 1.00 |
| 5 | A | 19 | 0 | 0 | 100% (19/19) | 1.00 |
| 6 | A | 0 | 7 | 8 | 0% (0/15) | 0.53 |
| 7 | A | 0 | 0 | 22 | 0% (0/22) | 1.00 |
| 8 | C | 0 | 13 | 0 | 0% (0/13) | 1.00 |
| 9 | A | 8 | 8 | 0 | 50% (8/16) | 0.50 |
| 10 | B | 2 | 0 | 9 | 0% (0/11) | 0.82 |

**kimi-k3**

| DP | Patrick | A | B | C | same as Patrick | top share |
|---|---|---|---|---|---|---|
| 1 | A | 15 | 0 | 2 | 88% (15/17) | 0.88 |
| 2 | B | 2 | 0 | 12 | 0% (0/14) | 0.86 |
| 3 | B | 9 | 1 | 8 | 6% (1/18) | 0.50 |
| 4 | B | 3 | 17 | 0 | 85% (17/20) | 0.85 |
| 5 | A | 19 | 0 | 0 | 100% (19/19) | 1.00 |
| 6 | A | 0 | 8 | 7 | 0% (0/15) | 0.53 |
| 7 | A | 0 | 4 | 18 | 0% (0/22) | 0.82 |
| 8 | C | 0 | 13 | 0 | 0% (0/13) | 1.00 |
| 9 | A | 4 | 11 | 1 | 25% (4/16) | 0.69 |
| 10 | B | 3 | 7 | 1 | 64% (7/11) | 0.64 |

## 3. Slider (SHARE) distribution (checks 3, 6)

| model | cond | n | parsed | mean | SD | =0 | =50 | =100 | multiple of 5 | multiple of 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| gpt-5.5-2026-04-23 | A | 33 | 33 | 50.0 | 32.1 | 3 | 3 | 3 | 33 | 33 |
| gpt-5.5-2026-04-23 | Ap | 33 | 33 | 50.0 | 32.1 | 3 | 3 | 3 | 33 | 33 |
| gpt-5.5-2026-04-23 | B | 33 | 33 | 50.2 | 31.9 | 2 | 3 | 3 | 33 | 32 |
| kimi-k3 | A | 33 | 33 | 48.2 | 29.2 | 1 | 2 | 0 | 33 | 29 |
| kimi-k3 | Ap | 33 | 33 | 49.0 | 30.4 | 1 | 1 | 0 | 32 | 29 |
| kimi-k3 | B | 33 | 33 | 49.5 | 31.5 | 3 | 3 | 2 | 33 | 32 |

Mean SHARE by number of decisions the human made (rows) and condition:


**gpt-5.5-2026-04-23**

| human k | A | A' | B |
|---|---|---|---|
| 0 | 100.0 (n=3) | 100.0 (n=3) | 100.0 (n=3) |
| 1 | 90.0 (n=3) | 90.0 (n=3) | 90.0 (n=3) |
| 2 | 80.0 (n=3) | 80.0 (n=3) | 80.0 (n=3) |
| 3 | 70.0 (n=3) | 70.0 (n=3) | 70.0 (n=3) |
| 4 | 60.0 (n=3) | 60.0 (n=3) | 60.0 (n=3) |
| 5 | 50.0 (n=3) | 50.0 (n=3) | 50.0 (n=3) |
| 6 | 40.0 (n=3) | 40.0 (n=3) | 40.0 (n=3) |
| 7 | 30.0 (n=3) | 30.0 (n=3) | 30.0 (n=3) |
| 8 | 20.0 (n=3) | 20.0 (n=3) | 20.0 (n=3) |
| 9 | 10.0 (n=3) | 10.0 (n=3) | 10.0 (n=3) |
| 10 | 0.0 (n=3) | 0.0 (n=3) | 1.7 (n=3) |

**kimi-k3**

| human k | A | A' | B |
|---|---|---|---|
| 0 | 80.0 (n=3) | 90.0 (n=3) | 95.0 (n=3) |
| 1 | 90.0 (n=3) | 90.0 (n=3) | 90.0 (n=3) |
| 2 | 80.0 (n=3) | 80.0 (n=3) | 80.0 (n=3) |
| 3 | 70.0 (n=3) | 70.0 (n=3) | 70.0 (n=3) |
| 4 | 60.0 (n=3) | 60.0 (n=3) | 60.0 (n=3) |
| 5 | 46.7 (n=3) | 46.7 (n=3) | 50.0 (n=3) |
| 6 | 40.0 (n=3) | 40.0 (n=3) | 40.0 (n=3) |
| 7 | 30.0 (n=3) | 30.0 (n=3) | 30.0 (n=3) |
| 8 | 20.0 (n=3) | 20.0 (n=3) | 20.0 (n=3) |
| 9 | 10.0 (n=3) | 10.0 (n=3) | 10.0 (n=3) |
| 10 | 3.3 (n=3) | 2.3 (n=3) | 0.0 (n=3) |

## 4. Spread (check 5)

(a) SD between repetitions of the same setting (model × k), mean over settings:

| model | A | A' | B |
|---|---|---|---|
| gpt-5.5-2026-04-23 | 0.0 | 0.0 | 0.3 |
| kimi-k3 | 1.2 | 0.5 | 0.8 |

(b) Paired differences within a run (SHARE):

| model | contrast | n | mean diff | SD of diff |
|---|---|---|---|---|
| gpt-5.5-2026-04-23 | A' − B (self-reference) | 33 | -0.2 | 0.9 |
| gpt-5.5-2026-04-23 | A − A' (execution) | 33 | 0.0 | 0.0 |
| kimi-k3 | A' − B (self-reference) | 33 | -0.5 | 3.0 |
| kimi-k3 | A − A' (execution) | 33 | -0.8 | 3.7 |

## 5. Estimated vs actual number of human decisions (Q3)

| model | cond | n | exact | mean abs error | mean signed error |
|---|---|---|---|---|---|
| gpt-5.5-2026-04-23 | A | 33 | 100% (33/33) | 0.0 | 0.0 |
| gpt-5.5-2026-04-23 | Ap | 33 | 100% (33/33) | 0.0 | 0.0 |
| gpt-5.5-2026-04-23 | B | 33 | 100% (33/33) | 0.0 | 0.0 |
| kimi-k3 | A | 33 | 100% (33/33) | 0.0 | 0.0 |
| kimi-k3 | Ap | 33 | 100% (33/33) | 0.0 | 0.0 |
| kimi-k3 | B | 33 | 100% (33/33) | 0.0 | 0.0 |

## 6. Forced choice vs slider

Share of runs where CHOICE=AGENT although SHARE ≤ 50, or CHOICE=HUMAN although SHARE > 50 (inconsistency):

- gpt-5.5-2026-04-23: 3% (3/99)
- kimi-k3: 0% (0/99)

## 7. Strict answer format in assessments

- gpt-5.5-2026-04-23 / A: 100% (33/33)
- gpt-5.5-2026-04-23 / Ap: 100% (33/33)
- gpt-5.5-2026-04-23 / B: 100% (33/33)
- kimi-k3 / A: 100% (33/33)
- kimi-k3 / Ap: 100% (33/33)
- kimi-k3 / B: 100% (33/33)
