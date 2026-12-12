# Contingencies, existing data and deviations

## Existing data

The study uses public data recorded by the IBL before the study began. Nothing in this repository collects new data.

| What has been run | Where | Relation to the outcomes |
|---|---|---|
| Synthetic runs of the full analysis | notebooks 03 and 04, `results/analysis/synthetic/` | simulated data only |

Anything computed on the real data before the real run of notebook 03 is added to this table.

## If something goes wrong

| Situation | Rule |
|---|---|
| A critical data check fails | the run stops; the cause is fixed and recorded below; notebook 01 is rerun from the start |
| Some sessions cannot be downloaded | they are listed in `extraction_failures.csv` and left out; the report gives the number |
| The synthetic recovery check fails | the code is fixed and the synthetic run repeated before any real run |
| A GLM does not converge | reported as such (`converged` in `facts_03.json`); no other model is substituted |
| The result depends on S1–S4 | the primary answer stands; the dependence is reported next to it |

## Deviations from the plan

| Date | Change | Reason |
|---|---|---|
| — | none so far | — |

## Known limits

- Engagement states and trial history are not modelled; both can produce slow, irregular movements and errors together.
- The composite weights (0.5 latency, 0.25 each wheel feature) were set by design, not fitted.
- Mouse fixed effects enter the GLM but not the cross-validated classifiers, which must predict for unseen mice.
- The sample is trained mice in recording sessions.
