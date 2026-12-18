# Results: Part A, hesitation and errors

Real run of 13 December 2026. The numbers are copied from `results/analysis/real/facts_03.json`, `forest_table.csv` and `abstract_numbers.md` (notebooks 03 and 05); where this page and those files differ, the files are correct. Odds ratios (OR) are per 1 SD of the predictor, with 95 % mouse-clustered intervals.

## Analysis set

213,361 trials from 463 sessions and 139 mice (exclusions in [Data](03_data.md)); the error rate was 14.67 %. The mean hesitation score was 0.488 on correct trials and 0.576 on error trials.

![Hesitation score by outcome and error rate by score quintile](../../../results/analysis/real/figures_05/F1_score_by_outcome.png)

*Figure A1. Left: distribution of the hesitation score (within-session rank) on correct and error trials; dashed lines are quartiles. Right: error rate in within-session quintiles of the score, mean over mice with 95 % intervals.*

Error rates rose steeply over the upper quintiles of the score. The relation was not monotonic at the low end: the least hesitant fifth of trials had a higher error rate than the second fifth (Figure A1, right).

## A1 · Association (supported)

With contrast strength, prior strength and prior–stimulus incongruence held constant and within mice, 1 SD more hesitation was associated with higher odds of an error: **OR 1.276, 95 % CI 1.219–1.337, p < 0.001**. The likelihood-ratio test against the model without the score agreed (p < 0.001).

## Sensitivity

Every variant kept the interval above 1.

![Primary and sensitivity odds ratios](../../../results/analysis/real/figures_05/F3_forest.png)

*Figure A2. Odds ratio of an error per 1 SD of the score (or of one component) with 95 % mouse-clustered intervals.*

| Model | OR | 95 % CI |
|---|---|---|
| Primary | 1.276 | 1.219–1.337 |
| S1 contrast as categories, incongruence by contrast | 1.245 | 1.194–1.298 |
| S2a latency rank alone | 1.123 | 1.078–1.170 |
| S2b reversal rank alone | 1.270 | 1.229–1.313 |
| S2c excess-path rank alone | 1.285 | 1.243–1.327 |
| S3 no upper latency limit (241,598 trials) | 1.487 | 1.421–1.556 |
| S4 unadjusted (mouse intercepts only) | 1.564 | 1.484–1.649 |

With the three component ranks in one model (S2d), excess path carried most of the association (OR 1.251), latency less (1.093) and reversals little (1.022); the joint Wald test gave χ²(3) = 240.2, p < 0.001. Because reversals and excess path are strongly correlated (ρ = 0.88, [Measures](04_measures.md)), this split between the two wheel features is not well determined. Adjustment for the task variables reduced the odds ratio from 1.56 (S4) to 1.28, so part of the raw association reflects trial difficulty. Removing the upper latency limit (S3) strengthened it.

## A2 · Prediction in held-out mice (supported)

![ROC curves with mice held out](../../../results/analysis/real/figures_05/F2_roc_mouse_held_out.png)

*Figure A3. ROC curves of the classifier with the task variables alone and with the hesitation score added, from pooled out-of-fold predictions; mice were held out from fitting.*

The task variables alone gave an AUC of 0.782 in held-out mice. Adding the score raised it to **0.790**; the difference was **+0.0079, 95 % CI +0.0046 to +0.0111** (resampling mice). With contrast coded as categories (S1), the AUC rose from 0.798 to 0.806 (difference +0.0082, 95 % CI +0.0064 to +0.0100).

## Summary

Hesitation was associated with errors beyond the task variables, and the association generalised to mice not used for fitting. The gain in discrimination was small. Interpretation is in the [Discussion](08_discussion.md).
