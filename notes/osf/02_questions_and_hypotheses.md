# Research questions and hypotheses

## Primary questions

**H1 — Association.** On trials with the same contrast strength, prior strength and prior–stimulus incongruence, and within mice, is a higher hesitation score associated with higher odds of an error?

- *Test:* binomial GLM with mouse fixed effects and mouse-clustered standard errors (*Analysis plan*).
- *Reported as:* odds ratio per 1 SD of the score, 95 % interval, clustered p-value.
- *Supported if* the 95 % interval lies above 1. An interval below 1 is reported as an association in the opposite direction. An interval that includes 1 is reported as no detectable association, together with the range of odds ratios the interval excludes.

**H2 — Prediction in new mice.** Does adding the score to the task variables improve the discrimination of errors from correct choices in mice held out from fitting?

- *Test:* five-fold cross-validation with mice as groups; logistic classifiers with and without the score.
- *Reported as:* pooled out-of-fold AUC for both classifiers, their difference, and a 95 % interval from resampling mice.
- *Supported if* the interval of the AUC difference lies above 0.

## Sensitivity questions

| Label | Question |
|---|---|
| S1 | Does the answer hold when contrast enters as five categories and the effect of incongruence may differ by contrast? |
| S2 | Which components carry any association: latency, wheel reversals, excess path, or their combination? |
| S3 | Does removing the 2 s upper limit on latency change the answer? |
| S4 | How large is the association before adjustment, i.e. how much of it the task variables explain? |

Sensitivity results are reported in full but do not change the answer to H1 and H2.

## What the study does not claim

A positive result would show that hesitation carries error-related information beyond the task variables; it would not show that mice compute or represent confidence. A null result would show that this score is not a usable proxy here; it would not show that mice lack confidence-related computations.
