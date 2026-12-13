# Analysis plan

This plan is fixed before the first run on the real data. Everything not listed here is labelled *unplanned* when reported.

All models are binomial GLMs (logit link) fitted with statsmodels, with standard errors clustered by mouse. Odds ratios are per 1 SD of a continuous predictor, or per unit of the 0/1 partner for interactions, with Wald 95 % intervals. Continuous predictors are z-scored on the data each model is fitted to.

## Part A · Hesitation and errors (notebook 03)

**A1.**

```
error ~ score_z + contrast_strength_z + prior_strength_z + incongruent + C(subject)
```

| Term | Definition |
|---|---|
| `error` | 1 if `feedbackType` = −1 |
| `score_z` | hesitation score |
| `contrast_strength_z` | contrast on the stimulus side |
| `prior_strength_z` | \|P(left) − 0.5\| × 2 |
| `incongruent` | 1 if the block favours the side opposite to the stimulus (0 in the unbiased block) |
| `C(subject)` | mouse fixed effects |

A likelihood-ratio test against the model without the score is reported alongside; it ignores clustering and does not decide.

**A2.**

- Predictors: baseline = contrast strength, prior strength, incongruence; full = baseline + score. Mouse identity is not a predictor.
- Classifier: standardisation then logistic regression (`max_iter` = 1000, balanced class weights) in one scikit-learn pipeline.
- Validation: `GroupKFold`, 5 folds, mice as groups; out-of-fold probabilities pooled over folds.
- Outcome: AUC of each classifier and their difference; 95 % interval from 1,000 draws resampling mice (seed 1).

**Sensitivity.**

| Label | Model |
|---|---|
| S1 | contrast as five categories with `C(contrast_level) * incongruent`; also through the A2 procedure |
| S2a–c | latency, reversal or excess-path rank in place of the score |
| S2d | the three component ranks together; joint clustered Wald test |
| S3 | latency window 0.05–60 s; ranks rebuilt on that set |
| S4 | `error ~ score_z + C(subject)` |

## Part B · Outcome history (notebook 04)

Every Part B and C model includes the current-trial controls

```
CTRL = C(evidence_rep) + C(prior_rep) + C(mouse_side)
```

`mouse_side` has one level per mouse × previous-side combination present in the data being fitted, so each mouse's side bias gets its own intercept. Mouse × side groups in which the outcome never varies are dropped before fitting (their intercepts are perfectly predicted and carry no information about the other effects; the number of rows dropped is reported). The clustered covariance is computed with a pseudo-inverse of the Hessian, which equals statsmodels' `cov_type="cluster"` for full-rank designs and does not fail when a nuisance column is redundant.

| Test | Data | Model | Reported term |
|---|---|---|---|
| B1 | per mouse | WS vs LS: paired t-test, Wilcoxon signed-rank, Cohen's d_z; adjusted: `stay ~ prev_win + CTRL` on all pairs | WS − LS; `prev_win` |
| B2 | after wins | `stay ~ prev_contrast_z + CTRL` | `prev_contrast_z` |
| B3 | after losses | `shift ~ prev_contrast_z + CTRL` | `prev_contrast_z` |
| B4 | after wins; after losses | `stay` or `shift ~ prev_contrast_z + rh_z + CTRL` | `rh_z` |
| B5 | after wins; after losses | `… ~ prev_contrast_z * prev_biased + CTRL` | `prev_contrast_z:prev_biased` |
| B6 | after wins; after losses | `… ~ prev_contrast_z + rh_z * prev_biased + CTRL` | `rh_z:prev_biased` |
| B7 | mice of known sex; WS after wins, LS after losses | WS: `stay ~ prev_contrast_z + prev_contrast_z:male + rh_z + CTRL`; LS: `shift ~ prev_contrast_z + rh_z + rh_z:male + CTRL` | the interaction |

B7 is run only if each sex has at least 10 mice. Holm correction is applied over B2–B7 (ten tests).

**Sensitivity.**

| Label | Change |
|---|---|
| SB-a | B2 and B3 with mouse intercepts only, no current-trial controls |
| SB-b | B4 with reward-history learning rates 0.1 and 0.5 |

## Part C · The link (notebook 04)

| Test | Data | Model | Reported term |
|---|---|---|---|
| C1 | after wins; after losses; previous trial with a hesitation score | `stay` or `shift ~ prev_hesitation_z + prev_contrast_z + rh_z + CTRL` | `prev_hesitation_z`, and whether its sign is opposite to that of `prev_contrast_z` |
| C-components | same | the three component ranks of the previous trial in place of the score; joint Wald test | each component |

Holm correction is applied over the two C1 tests.

## Order of work

1. Notebooks 03 and 04 in synthetic mode; both recovery checks must pass (*Sensitivity and validation*).
2. Notebooks 01 and 02 on the real data; all critical checks must pass.
3. Notebooks 03 and 04 in real mode, once each; then notebook 05, which writes the reported numbers from `facts_03.json` and `facts_04.json`.
