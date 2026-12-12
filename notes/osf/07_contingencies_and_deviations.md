# Contingencies, existing data and deviations

## Existing data

The study uses public data recorded by the IBL before the study began. Nothing in this repository collects new data.

| What has been run | Where | Relation to the outcomes |
|---|---|---|
| Synthetic runs of notebooks 03–05 | `results/analysis/synthetic/` | simulated data only |

Anything computed on the real data before the real runs of notebooks 03 and 04 is added to this table.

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
| — | none so far | — |

## Known limits

- Engagement states are not modelled; disengagement can produce slow, irregular movements, errors and history effects together.
- The unbiased block occurs only at the start of each session, so block comparisons (B5, B6) are confounded with time in session.
- The composite weights (0.5 latency, 0.25 each wheel feature) and the reward-history learning rate (0.3) were set by design, not fitted.
- Mouse fixed effects enter the GLMs but not the cross-validated classifiers of A2, which must predict for unseen mice.
- Contrast measures stimulus uncertainty directly, whereas Kalhan et al. (2026) inferred uncertainty from a fitted reinforcement-learning model; Part B is a test of the same questions in a different task, not a replication.
- The sample is trained mice in recording sessions.
