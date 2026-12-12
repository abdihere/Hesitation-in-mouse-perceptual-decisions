# Sensitivity and validation

## Data checks (notebook 01)

A failed critical check stops the notebook. Results are written to `results/data/checks.csv`.

| Check | Rule | Critical |
|---|---|---|
| One row per (session, trial) | no duplicates | yes |
| Stimulus side defined | ≥ 99.9 % of trials | yes |
| Block priors | only 0.2, 0.5, 0.8 | yes |
| Feedback agrees with choice and stimulus side | ≥ 99 % of go trials | yes |
| Wheel turns the way the choice says | ≥ 90 % of go trials, either sign convention | yes |
| All sessions extracted | 221 of 221 | no; failures listed |
| Latency longer at 0 % than at 100 % contrast | median comparison | no; a failure is looked into before going on |

The feedback and wheel-direction checks confirm that each trial's labels and wheel trace belong together: if they came from different trials, both would fall towards 50 %.

## Synthetic recovery (notebook 03)

Before any real run, the whole analysis runs on two simulated datasets that mimic the real structure (95 mice, 2–3 sessions each, IBL contrasts and blocks, mouse-specific accuracy and speed, latency falling with contrast):

- **planted:** error trials are slower, reverse more and take longer paths;
- **null:** movements do not depend on the outcome.

The check passes if the planted effect is found (odds-ratio interval above 1, AUC-difference interval above 0) and the null is not (both intervals cover the null value). The synthetic run in `results/analysis/synthetic/` passed. The null run also shows why adjustment matters: there, the unadjusted odds ratio (S4) is above 1 only because both latency and errors depend on contrast.

## Robustness of the result

The sensitivity analyses S1–S4 (*Analysis plan*) test whether the answer depends on how contrast enters the model, on the composite weighting, on the latency cap, and on adjustment.
