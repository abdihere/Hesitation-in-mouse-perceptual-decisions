# Contingencies, existing data and deviations

## Existing data

The study uses public data recorded by the IBL before the study began. Nothing in this repository collects new data.

| What has been run | Where | Relation to the outcomes |
|---|---|---|
| Synthetic runs of notebooks 03–05 | `results/analysis/synthetic/` | simulated data only |
| Real runs of notebooks 01–02 (2026-12-13) | `results/data/`, `results/features/` | trial table, checks and feature descriptions; no outcome model |
| Real run of notebook 03 (2026-12-13) | `results/analysis/real/facts_03.json` | Part A results |
| Two real runs of notebook 04 that stopped in Part C (2026-12-13) | not kept | Part B estimates were printed; the runs stopped with a singular-matrix error before any Part C estimate; see deviations 1 and 2 |
| Real runs of notebooks 04–05 after deviations 1 and 2 (2026-12-13) | `results/analysis/real/` | Parts B and C results |

## If something goes wrong

| Situation | Rule |
|---|---|
| A critical data check fails | the run stops; the cause is fixed and recorded below; notebook 01 is rerun from the start |
| Some sessions cannot be downloaded | they are listed in `extraction_failures.csv` and left out; the report gives the number |
| A synthetic recovery check fails | the code is fixed and the synthetic run repeated before any real run |
| A GLM does not converge | reported as such (`converged` in the facts files); no other model is substituted |
| Fewer than 10 mice of one sex | B7 is not tested; the counts are reported |
| A Part A result depends on S1–S4, or a Part B result on SB-a or SB-b | the primary answer stands; the dependence is reported next to it |

## Deviations from the plan

| Date | Change | Reason |
|---|---|---|
| 2026-12-13 | 1. The mouse × previous-side intercepts of `CTRL` are coded as one factor, `C(mouse_side)`, instead of `C(subject):C(prev_side)`. | In a subset where a mouse × side combination is absent, the interaction coding adds an all-zero column, and statsmodels' clustered covariance then fails (singular matrix). The two codings give identical estimates wherever both can be fitted. |
| 2026-12-13 | 2. In notebook 04 the clustered covariance is computed with a pseudo-inverse of the Hessian (otherwise as statsmodels' `cov_type="cluster"`, same small-sample correction), and mouse × side groups in which the outcome never varies are dropped before fitting (reported as `n_dropped_no_variation`). | The run still stopped in Part C after deviation 1. For full-rank designs the covariance is identical to statsmodels' (on test data the standard errors and Wald statistics agreed to 10⁻¹³); dropped groups carry no information about the other terms, as in a conditional logit. Every Part B model of the real run (B1–B7, SB-a, SB-b) dropped 0 rows, so the Part B estimates are the same as in the stopped runs. In Part C, the models after losses dropped 10 of 31,158 pairs; the models after wins dropped none. |
| 2026-12-13 | 3. Notebook 05 reports the adjusted B1 odds ratio with its interval and p-value, and states for C1 whether the hesitation and previous-contrast terms have opposite signs. | The first real-mode text said a win "raised" the odds by a factor of 0.95, which misreports a ratio below 1 whose interval covers 1; the C1 sign comparison is part of the planned test (analysis plan, C1) but was not in the text. Reporting only; no estimate changes. |

## Known limits

- Engagement states are not modelled; disengagement can produce slow, irregular movements, errors and history effects together.
- The unbiased block occurs only at the start of each session, so block comparisons (B5, B6) are confounded with time in session.
- The composite weights (0.5 latency, 0.25 each wheel feature) and the reward-history learning rate (0.3) were set by design, not fitted.
- Mouse fixed effects enter the GLMs but not the cross-validated classifiers of A2, which must predict for unseen mice.
- Contrast measures stimulus uncertainty directly, whereas Kalhan et al. (2026) inferred uncertainty from a fitted reinforcement-learning model; Part B is a test of the same questions in a different task, not a replication.
- The sample is trained mice in recording sessions.
