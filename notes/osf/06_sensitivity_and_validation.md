# Sensitivity and validation

## Data checks (notebook 01)

A failed critical check stops the notebook. Results are written to `results/data/checks.csv`.

| Check | Rule | Critical |
|---|---|---|
| One row per (session, trial) | no duplicates | yes |
| Stimulus side defined | ≥ 99.9 % of trials | yes |
| Block priors | only 0.2, 0.5, 0.8 | yes |
| Feedback agrees with choice and stimulus side | ≥ 99 % of go trials | yes |
| Wheel turns the way the choice says | ≥ 90 % agreement in ≥ 99 % of sessions, either sign, checked per session | yes |
| All sessions extracted | all sessions in `sessions.csv` | no; failures listed |
| Latency longer at 0 % than at 100 % contrast | median comparison | no; a failure is looked into before going on |

In the real run (13 December 2026) every critical check passed: no duplicate trials; stimulus side defined on every trial; only the three block priors; feedback agreeing with choice and stimulus side on 100 % of go trials; the wheel turning the way the choice says in all 463 sessions, all with the same sign. All 463 sessions were extracted, and median latency was 0.192 s at 0 % contrast against 0.131 s at 100 %.

The feedback and wheel-direction checks confirm that each trial's labels and wheel trace belong together: if they came from different trials, both would fall towards 50 %. Parts B and C also depend on trial order, which the one-row-per-trial check and the use of the `alf` trial index protect.

## Synthetic recovery

Before any real run, each analysis notebook runs on two simulated datasets that mimic the real structure (mice with 2–3 sessions, IBL contrasts and blocks, mouse-specific accuracy, speed and side bias, latency falling with contrast).

| Notebook | Planted data | Null data | Passes if |
|---|---|---|---|
| 03 (Part A) | error trials are slower, reverse more and take longer paths | movements do not depend on the outcome | the planted A1 and A2 intervals exclude the null value and the null intervals do not |
| 04 (Parts B, C) | after a win, staying is more likely when the previous contrast was low and reward history high; a hesitant previous trial increases staying after wins and shifting after losses | the same, without the hesitation effect | B2 is found in both datasets; both C1 intervals lie above 1 in the planted data and cover 1 in the null data |

Both checks passed (`results/analysis/synthetic/`). The null run of notebook 03 also shows why adjustment matters: there, the unadjusted odds ratio (S4) is above 1 only because both latency and errors depend on contrast.

## Robustness

Sensitivity analyses S1–S4 (Part A) and SB-a, SB-b (Part B) test whether the answers depend on contrast coding, composite weighting, the latency cap, adjustment for the current trial, and the reward-history learning rate. The C-components analysis shows which part of the score carries any Part C effect. The Part A results of S1–S4 are in *Results of phase 1*: every variant kept the interval of the odds ratio above 1.
