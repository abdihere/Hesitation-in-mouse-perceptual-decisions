# Analysis

The analysis plan below was written, together with the code, before the real data were analysed. It was not formally registered; the repository history shows its state before the real runs, and changes made afterwards are listed under [Existing data, deviations and limits](09_deviations_and_limits.md). Anything not listed here is labelled *unplanned* when reported.

## Models

All association models are binomial generalised linear models with a logit link (McCullagh & Nelder, 1989), fitted with statsmodels (Seabold & Perktold, 2010). Trials of the same mouse are not independent, so standard errors are clustered by mouse (Liang & Zeger, 1986; Cameron & Miller, 2015), with the usual small-sample correction G/(G − 1) × (N − 1)/(N − K) for G mice, N trials and K parameters. Odds ratios are per 1 SD of a continuous predictor, or per unit of the 0/1 partner for interactions, with Wald 95 % intervals. Continuous predictors are z-scored on the data each model is fitted to.

Mouse fixed effects (one intercept per mouse, or per mouse and previous side) absorb stable differences between mice. With many trials per mouse, the incidental-parameter bias of fixed-effects logit is small; groups whose outcome never varies carry no information about the other effects, as in conditional logit (Chamberlain, 1980), and are dropped before fitting (Parts B and C).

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

A likelihood-ratio test against the model without the score (Wilks, 1938) is reported alongside; it ignores clustering and does not decide.

**A2.** Association within mice does not show that the score helps to predict errors in new mice, so prediction is tested with mice held out (Roberts et al., 2017).

- Predictors: baseline = contrast strength, prior strength, incongruence; full = baseline + score. Mouse identity is not a predictor.
- Classifier: standardisation then logistic regression (`max_iter` = 1000, balanced class weights) in one scikit-learn pipeline (Pedregosa et al., 2011).
- Validation: `GroupKFold`, 5 folds, mice as groups; out-of-fold probabilities pooled over folds.
- Outcome: the area under the ROC curve (AUC; Hanley & McNeil, 1982) of each classifier and their difference. The 95 % interval of the difference comes from 1,000 draws resampling mice with replacement (seed 1), which keeps each mouse's trials together (Field & Welsh, 2007).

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

`mouse_side` has one level per mouse × previous-side combination present in the data being fitted, so each mouse's side bias gets its own intercept. Mouse × side groups in which the outcome never varies are dropped before fitting, and the number of rows dropped is reported. The clustered covariance is computed with a pseudo-inverse of the Hessian, which equals statsmodels' `cov_type="cluster"` for full-rank designs and does not fail when a nuisance column is redundant.

| Test | Data | Model | Reported term |
|---|---|---|---|
| B1 | per mouse | WS vs LS: paired t-test, Wilcoxon signed-rank test (Wilcoxon, 1945), Cohen's d_z (Lakens, 2013); adjusted: `stay ~ prev_win + CTRL` on all pairs | WS − LS; `prev_win` |
| B2 | after wins | `stay ~ prev_contrast_z + CTRL` | `prev_contrast_z` |
| B3 | after losses | `shift ~ prev_contrast_z + CTRL` | `prev_contrast_z` |
| B4 | after wins; after losses | `stay` or `shift ~ prev_contrast_z + rh_z + CTRL` | `rh_z` |
| B5 | after wins; after losses | `… ~ prev_contrast_z * prev_biased + CTRL` | `prev_contrast_z:prev_biased` |
| B6 | after wins; after losses | `… ~ prev_contrast_z + rh_z * prev_biased + CTRL` | `rh_z:prev_biased` |
| B7 | mice of known sex; WS after wins, LS after losses | WS: `stay ~ prev_contrast_z + prev_contrast_z:male + rh_z + CTRL`; LS: `shift ~ prev_contrast_z + rh_z + rh_z:male + CTRL` | the interaction |

B7 follows the recommendation to consider sex as a biological variable (Clayton & Collins, 2014) and the sex-specific effects reported by Kalhan et al. (2026); it is run only if each sex has at least 10 mice. The sex main effect is absorbed by the mouse intercepts, so only interactions with sex are estimated.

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

## Multiple comparisons

Holm's step-down correction (Holm, 1979) is applied within Part B (B2–B7, ten tests) and within Part C (the two C1 tests). B1 is descriptive. A result is called *reliable* when its 95 % interval excludes the null value and, for tests in a Holm family, its corrected p-value is below 0.05. Part A has two primary tests with separate decision rules (A1: interval of the odds ratio above 1; A2: interval of the AUC difference above 0).

## Validation on simulated data

Before any real run, notebooks 03 and 04 ran on simulated datasets with the structure of the real data (mice with 2–3 sessions, the IBL contrasts and blocks, mouse-specific accuracy, speed and side bias, latency falling with contrast), once with a planted effect and once without. Recovering a known effect, and not finding an absent one, is the basic check that an analysis can answer its question (Wilson & Collins, 2019).

| Notebook | Planted data | Null data | Passes if | Result |
|---|---|---|---|---|
| 03 (Part A; 95 simulated mice) | error trials slower, more reversals, longer paths | movements independent of the outcome | planted A1 and A2 intervals exclude the null value; null intervals do not | passed: planted OR 2.25 (2.22–2.29), ΔAUC +0.054 (+0.052 to +0.056); null OR 0.995 (0.983–1.008), ΔAUC +0.0003 (−0.00003 to +0.0007) |
| 04 (Parts B, C; 40 simulated mice) | staying after a win more likely when the previous contrast was low and reward history high; a hesitant previous trial increases staying after wins and shifting after losses | the same, without the hesitation effect | B2 found in both; both C1 intervals above 1 in the planted data and covering 1 in the null data | passed: planted C1 OR 1.31 (wins) and 1.35 (losses); null 0.99 (0.97–1.02) and 1.02 (0.97–1.07) |

The null run of notebook 03 also shows why adjustment matters: there, the unadjusted odds ratio (S4) is 1.27 only because both latency and errors depend on contrast.

## Order of work

1. Notebooks 03 and 04 in synthetic mode; both recovery checks must pass.
2. Notebooks 01 and 02 on the real data; all critical checks must pass.
3. Notebooks 03 and 04 in real mode; then notebook 05, which writes the reported numbers from `facts_03.json` and `facts_04.json`.

## Software

Python 3.14 with NumPy (Harris et al., 2020), pandas (McKinney, 2010), SciPy (Virtanen et al., 2020), statsmodels (Seabold & Perktold, 2010), scikit-learn (Pedregosa et al., 2011), Matplotlib (Hunter, 2007) and seaborn (Waskom, 2021); exact versions are in `results/data/environment.json` and the facts files.

## References

Cameron, A. C., & Miller, D. L. (2015). A practitioner's guide to cluster-robust inference. _Journal of Human Resources, 50_(2), 317–372. https://doi.org/10.3368/jhr.50.2.317

Chamberlain, G. (1980). Analysis of covariance with qualitative data. _Review of Economic Studies, 47_(1), 225–238. https://doi.org/10.2307/2297110

Clayton, J. A., & Collins, F. S. (2014). Policy: NIH to balance sex in cell and animal studies. _Nature, 509_(7500), 282–283. https://doi.org/10.1038/509282a

Field, C. A., & Welsh, A. H. (2007). Bootstrapping clustered data. _Journal of the Royal Statistical Society: Series B, 69_(3), 369–390. https://doi.org/10.1111/j.1467-9868.2007.00593.x

Hanley, J. A., & McNeil, B. J. (1982). The meaning and use of the area under a receiver operating characteristic (ROC) curve. _Radiology, 143_(1), 29–36. https://doi.org/10.1148/radiology.143.1.7063747

Harris, C. R., Millman, K. J., van der Walt, S. J., Gommers, R., Virtanen, P., Cournapeau, D., et al. (2020). Array programming with NumPy. _Nature, 585_(7825), 357–362. https://doi.org/10.1038/s41586-020-2649-2

Holm, S. (1979). A simple sequentially rejective multiple test procedure. _Scandinavian Journal of Statistics, 6_(2), 65–70.

Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. _Computing in Science & Engineering, 9_(3), 90–95. https://doi.org/10.1109/MCSE.2007.55

Kalhan, S., Magnard, R., Zhang, Z., Cheng, Y., & Janak, P. H. (2026). Uncertainty and reward histories have distinct effects on decisions after wins and losses. _Scientific Reports, 16_, 6795. https://doi.org/10.1038/s41598-026-37554-3

Lakens, D. (2013). Calculating and reporting effect sizes to facilitate cumulative science: A practical primer for t-tests and ANOVAs. _Frontiers in Psychology, 4_, 863. https://doi.org/10.3389/fpsyg.2013.00863

Liang, K.-Y., & Zeger, S. L. (1986). Longitudinal data analysis using generalized linear models. _Biometrika, 73_(1), 13–22. https://doi.org/10.1093/biomet/73.1.13

McCullagh, P., & Nelder, J. A. (1989). _Generalized linear models_ (2nd ed.). Chapman & Hall.

McKinney, W. (2010). Data structures for statistical computing in Python. In S. van der Walt & J. Millman (Eds.), _Proceedings of the 9th Python in Science Conference_ (pp. 56–61). https://doi.org/10.25080/Majora-92bf1922-00a

Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., et al. (2011). Scikit-learn: Machine learning in Python. _Journal of Machine Learning Research, 12_, 2825–2830.

Roberts, D. R., Bahn, V., Ciuti, S., Boyce, M. S., Elith, J., Guillera-Arroita, G., et al. (2017). Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. _Ecography, 40_(8), 913–929. https://doi.org/10.1111/ecog.02881

Seabold, S., & Perktold, J. (2010). statsmodels: Econometric and statistical modeling with Python. In S. van der Walt & J. Millman (Eds.), _Proceedings of the 9th Python in Science Conference_ (pp. 92–96). https://doi.org/10.25080/Majora-92bf1922-011

Virtanen, P., Gommers, R., Oliphant, T. E., Haberland, M., Reddy, T., Cournapeau, D., et al. (2020). SciPy 1.0: Fundamental algorithms for scientific computing in Python. _Nature Methods, 17_(3), 261–272. https://doi.org/10.1038/s41592-019-0686-2

Waskom, M. L. (2021). seaborn: Statistical data visualization. _Journal of Open Source Software, 6_(60), 3021. https://doi.org/10.21105/joss.03021

Wilcoxon, F. (1945). Individual comparisons by ranking methods. _Biometrics Bulletin, 1_(6), 80–83. https://doi.org/10.2307/3001968

Wilks, S. S. (1938). The large-sample distribution of the likelihood ratio for testing composite hypotheses. _Annals of Mathematical Statistics, 9_(1), 60–62. https://doi.org/10.1214/aoms/1177732360

Wilson, R. C., & Collins, A. G. E. (2019). Ten simple rules for the computational modeling of behavioral data. _eLife, 8_, e49547. https://doi.org/10.7554/eLife.49547
