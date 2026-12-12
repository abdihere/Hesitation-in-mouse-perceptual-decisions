# Analysis plan

This plan is fixed before the first run on the real data. Everything not listed here is labelled *unplanned* when reported.

## H1: association

Binomial GLM (logit link), fitted with statsmodels:

```
error ~ score_z + contrast_strength_z + prior_strength_z + incongruent + C(subject)
```

| Term | Definition |
|---|---|
| `error` | 1 if `feedbackType` = −1 |
| `score_z` | hesitation score, z-scored on the analysis set |
| `contrast_strength_z` | contrast on the stimulus side, z-scored |
| `prior_strength_z` | \|P(left) − 0.5\| × 2, z-scored |
| `incongruent` | 1 if the block favours the side opposite to the stimulus (0 in the unbiased block) |
| `C(subject)` | mouse fixed effects |

Standard errors are clustered by mouse. The odds ratio per 1 SD of the score is exp(β), with a Wald 95 % interval. A likelihood-ratio test against the model without the score is reported alongside; it ignores clustering and does not decide.

## H2: prediction in new mice

- Predictors: baseline = contrast strength, prior strength, incongruence; full = baseline + score. Mouse identity is not a predictor.
- Classifier: standardisation then logistic regression (`max_iter` = 1000, balanced class weights), in one scikit-learn pipeline.
- Validation: `GroupKFold` with 5 folds and mice as groups; out-of-fold probabilities pooled over folds.
- Outcome: AUC of each classifier on the pooled predictions and their difference.
- Interval: 1,000 draws resampling mice with replacement over the out-of-fold predictions (seed 1); 2.5th and 97.5th percentiles.

## Sensitivity analyses

| Label | Model |
|---|---|
| S1 | `error ~ score_z + C(contrast_level) * incongruent + prior_strength_z + C(subject)`; also through the H2 procedure with dummy-coded contrast and its products with incongruence |
| S2a–c | latency rank, reversal rank or excess-path rank (each z-scored) in place of the score |
| S2d | the three component ranks together; joint clustered Wald test |
| S3 | primary model with the latency window 0.05–60 s; ranks rebuilt on that set |
| S4 | `error ~ score_z + C(subject)` |

## Order of work

1. Notebook 03 in synthetic mode; the recovery check must pass (*Sensitivity and validation*).
2. Notebooks 01 and 02 on the real data; all critical checks must pass.
3. Notebook 03 in real mode, once. Notebook 04 then writes the abstract's numbers from `facts_03.json`.
