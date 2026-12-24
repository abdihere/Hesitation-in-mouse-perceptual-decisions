# Analysis

Population decoding is primary; single-neuron encoding is secondary. Every test is run per region and session, compared with a null distribution from imposter sessions, and combined across the sessions of a region. Variables, windows and covariates are defined in [Measures](04_measures.md).

## Decoders

| Test | Decoder | Validation | Score |
|---|---|---|---|
| N1, N3b, N3c | ridge regression (Hoerl & Kennard, 1970) | 5-fold cross-validation over trials; penalty chosen by inner 3-fold cross-validation (mean squared error) from 10⁻³ to 10³ (7 values) | out-of-fold R² (1 − residual sum of squares / total sum of squares, pooled over folds) |
| N2, N3a | L2-regularised logistic regression, balanced class weights | **cross-condition within 5-fold cross-validation**: in each fold, the covariates are removed by a Poisson regression per unit fitted on the training trials (decoder input: Pearson residuals); a decoder trained on the training trials of one condition predicts the held-out trials of the other condition, and the reverse; penalty (C from 10⁻³ to 10³, 7 values) chosen by inner 3-fold cross-validation on the training trials of the condition (balanced log loss) | balanced accuracy on each condition's held-out trials, averaged over the two directions |
| P1, P2 | as N2 | 5-fold stratified cross-validation | balanced accuracy |

Inputs are standardised inside the training folds. Ties in the penalty choice go to the stronger penalty. Fold assignments use seed 1 and are the same for the real data and every null sample (for P1 and P2 they are stratified on the real target). The decoders are implemented in `notebooks/phase2_lib.py`, which fits the real target and all imposter targets at once; on single targets they agree with scikit-learn's `Ridge` and `LogisticRegression` (Pedregosa et al., 2011) to numerical precision, which notebook 07 checks.

**Cross-condition decoding** (Bernardi et al., 2020). In N2 the condition is the stimulus side: on stimulus-left trials the correct choice is one wheel direction, on stimulus-right trials the other. A decoder that reads out the choice from one side therefore predicts the outcome *wrongly* on the other, and a decoder that reads out the stimulus side has nothing to work with on a test set of one side. The score exceeds chance only if the activity carries outcome information that does not depend on the side or the choice (Figure P1, under [Measures](04_measures.md)). N3a uses the previous choice as the condition in the same way, so that encoding of the previous choice, the upcoming choice or the block prior cannot produce a stay/shift score.

Within one side, the outcome and the choice are the same variable, so a decoder trained on one side also learns any choice coding, which then predicts the outcome wrongly on the other side and pulls the score below chance. In the simulations this masked a planted outcome signal entirely wherever choice was encoded. The main effects of side and choice (in N3a: previous choice and choice) are therefore removed from the activity before decoding; what remains of the outcome is their interaction, which is the side-independent signal the test asks about. The removal is fitted on the training folds only: fitted on all trials, it forces the residuals of the two sides to mirror each other, which itself creates a pattern that generalises across sides and produced false positives in the simulations. It is a Poisson regression on the raw counts (log link) rather than a linear regression on square-root counts: neurons that code the stimulus and the choice as multiplicative gains on the firing rate carry a side × choice term on any other scale, and that term is the outcome. In simulated regions with strong mixed coding of side and choice, the linear removal gave N2 false positives in 48 % of sessions; the Poisson removal, with the stimulus as one variable (side × contrast), in none.

## Null distribution: imposter sessions

Hesitation, outcomes and stay/shift are produced by the mouse, not drawn by the experimenter, so the pseudo-session method, which needs an experimenter-randomised variable, does not apply; instead, the behaviour of other recordings is used (Harris, 2020). For each session, M imposter sessions are drawn at random from sessions of *other* mice that have at least as many eligible trials (or pairs) and whose first *n* eligible trials meet the test's minimum (below). The imposter's target, condition labels and covariates for the target are taken from its first *n* eligible trials, where *n* is the real session's count, and decoded from the real session's neural data, with the real session's covariates removed as before, by the same procedure. Continuous imposter targets (N1, N3b, N3c) have their own session's covariates removed and then the real session's covariates, as the real target has; without the second step the imposters' scores spread less than the real score does, and small p-values come too often. This keeps the slow drifts and autocorrelation of real behaviour in the null, as the Brain-Wide Map did for wheel movements (International Brain Laboratory et al., 2025). M = 200 for the a priori regions and the positive controls, M = 100 for the brain-wide and the sensitivity analyses, M = 25 for the time-resolved decoding. The imposters of a session are drawn once per test and shared by its regions. In N3, the rule on the previous stimulus (see [Measures](04_measures.md)) applies to the real session's pairs; the imposters' pairs are their eligible pairs in trial order.

For each region and session: null-corrected score = real score − median of the null scores; p = (1 + number of null scores ≥ real score) / (M + 1).

## Combining sessions and inference

Session p-values of a region are combined with Fisher's method (Fisher, 1925), as in the Brain-Wide Map and its companion paper (International Brain Laboratory et al., 2025; Findling et al., 2025). The region's effect size is the median null-corrected score across its sessions; the fraction of sessions with p < 0.05 is reported alongside.

| Family | Correction | Decision |
|---|---|---|
| **Primary (confirmatory):** each of N1, N2, N3a-wins, N3a-losses, N3b-wins, N3b-losses in the six a priori regions | Holm (Holm, 1979) across the six regions, separately for each test | supported in a region if Holm-adjusted p < 0.05 and median null-corrected score > 0 |
| **Secondary:** N2b, N3c, and the encoding tests in the a priori regions | Holm across the six regions per test | reported with the same rule, labelled secondary |
| **Exploratory:** every test in every included region | Benjamini–Hochberg false discovery rate at q = 0.01 across regions per test (Benjamini & Hochberg, 1995), as in the Brain-Wide Map | brain-wide maps; no confirmatory claims |
| **Positive controls** P1 (VISp), P2 (GRN; MRN if GRN is not included) | none | must reach Fisher p < 0.05 before the hypothesis tests are run |

The six tests of the primary family are not further corrected against each other; they are separate hypotheses, each with its own decision.

## Minimums per test

A session enters a test in a region only if the region is included in that session ([Data](03_data.md)) and:

| Test | Additional minimum |
|---|---|
| N1, P1, P2 | 100 eligible trials |
| N2 | 10 errors and 10 correct trials on each stimulus side |
| N3a | in the subset (after wins or after losses), 10 stay and 10 shift pairs for each previous-choice side |
| N3b, N3c | 100 pairs in the subset |

A test in a region needs at least 2 sessions that meet its minimum; otherwise it is not run and the region is listed as not tested.

## Secondary analyses

**N2b (decoded error probability and hesitation).** For each session in N2, the decoder's out-of-condition log-odds of an error (from both directions) are correlated with the wheel-hesitation rank, both with the N2 covariates and the slow changes regressed out (Spearman); an imposter's hesitation ranks have their own session's covariates removed and then the real session's. N2b counts only in regions where N2 is supported (brain-wide: significant): elsewhere a decoder of the outcome can read out a hesitation signal, which predicts errors, and its output then correlates with hesitation without any error-predictive signal. The null correlates the same decoder output with the wheel-hesitation ranks of the imposter sessions. The test is one-sided, for a positive correlation.

**N3c (previous hesitation before the next stimulus).** Ridge decoding as N1, with the target and covariates in [Measures](04_measures.md).

**Encoding models.** For each unit, a linear regression of the processed counts on the target and covariates of the test, with the following term tested:

| Test | Model | Unit counted if |
|---|---|---|
| N1-enc | counts ~ wheel-hesitation rank + N1 covariates | wheel-hesitation coefficient p < 0.05 |
| N2-enc | counts ~ contrast strength × outcome + stimulus side + choice + block prior + latency decile + previous outcome | interaction p < 0.05 and the contrast slopes on correct and error trials have opposite signs (Hangya et al., 2016) |
| N3-enc | counts ~ previous outcome × previous contrast + previous choice + block prior | interaction p < 0.05 |

The counts are square-root transformed and z-scored, not residualised (the covariates are in the model). The session statistic is the fraction of counted units; its null comes from 50 imposter sessions (a priori regions only), whose behaviour replaces every variable of the model, and session p-values are combined with Fisher's method. Brain-wide, the encoding fractions are reported descriptively. Minimums: N1-enc 100 trials; N2-enc 100 trials with at least 10 errors; N3-enc 100 pairs with at least 10 wins and 10 losses.

## Sensitivity analyses

| Label | Change | Applies to |
|---|---|---|
| SN-a | latency range 80 ms–2 s, as in the Brain-Wide Map | N1, N2 |
| SN-b | video movement covariates (whisker-pad motion energy, paw speed) added, in sessions where the video passes quality control; they are removed from the activity and, with the real session's other covariates, from the real and the imposter targets | N1, N2 |
| SN-c | L1-regularised decoders, as in Findling et al. (2025) (Tibshirani, 1996): Lasso (penalty 10⁻⁴ to 1, 7 values) and L1 logistic regression (C 10⁻³ to 10³) | all primary tests |
| SN-d | at least 10 units per region and session | all primary tests |
| SN-e | ITI window [−400, −100] ms | N3a, N3b |
| SN-f | five different fold seeds; median score | primary tests in the a priori regions |

A primary result keeps its status whatever the sensitivity analyses show; any dependence on them is reported next to it.

## Exploratory analyses

Brain-wide maps of all tests; time-resolved decoding in sliding 100 ms windows (step 50 ms) in the a priori regions, from 300 ms before to 200 ms after the first movement (N1, N2) and over the inter-trial interval (N3); comparisons of effect sizes between regions; the relation of region-level N2 and N3 effects to the behavioural effects of each mouse.

## Validation on simulated data, and power

Before the plan is registered, the full pipeline runs on simulated spike counts ([Work plan](07_work_plan.md), step 2). The simulated sessions use the real trial structure and behaviour of the 463 sessions (known from phase 1), and simulated units that encode the stimulus side and contrast, the choice, the block prior and a subjective prior (a decaying average of past choices), the latency, the previous choice and outcome, a slow drift and shared fluctuations, with or without a planted signal for each target (`phase2_lib.simulate_region`). A recovery check of this kind is the basic test that an analysis can answer its question (Wilson & Collins, 2019).

| Check | Pass criterion |
|---|---|
| False positives with confounds only (no planted signal) | session-level rate of p < 0.05 at most 0.07 for every test; region-level rate of Holm-significant results at most 0.05, in families of six regions of 5 and of 20 sessions (a small bias that is invisible with 5 sessions can become significant with the 20–50 sessions a region may have) |
| False positives, mixed coding | in simulated regions that code stimulus side and choice (and previous choice) strongly and multiplicatively, the session-level rate of p < 0.05 for N2 and N3a is at most 0.07 |
| Cross-condition design | a pure choice code gives N2 scores at or below chance; a pure prior code (with a fast or a slow subjective prior) or a pure previous-choice code gives N3a scores at or below chance (mean score not above 0.5 in a one-sided t-test over simulated sessions, Holm-adjusted over the seven checks, p ≥ 0.05) |
| Recovery | a planted signal that shifts half of the units by 0.2 SD per unit of the target (per SD for continuous targets) is detected in at least 80 % of simulated regions of 10 units per session with at most 20 sessions; the number of sessions this takes is recorded per test |

Power is estimated by the same simulation, as the detection rate for planted signals of 0.1, 0.2 and 0.3 SD over 2–20 sessions and 5–50 units per session; the curves are published with the registration. A simulated region counts as detected if its Fisher p is below 0.05/6 (the first step of Holm's procedure over the six a priori regions) and its median null-corrected score is above 0. Region-level false positives are counted in families of six simulated null regions of 5 and of 20 sessions. The false-positive checks use 1,000 simulated sessions per test (500 with mixed coding), so that a correctly calibrated test does not exceed the 0.07 limit by chance (with 300 sessions it would in about one run in 18). Each simulated session is decoded against M = 100 imposters. No effect size is predicted: any signal that passes the decision rule is of interest, and effect sizes are reported for every region.

**Design changes made after the first simulations.** Four changes were made before registration, after the first runs of the checks: (1) N2 and N3a remove the main effects of side and choice (previous choice and choice), fitted on the training folds, as described above; as first written, N2 detected almost no planted signal, and with the main effects removed on all trials it gave false positives; (2) the previous outcome is a covariate of N1 and N2, because simulated units that encoded it raised the N2 scores without any planted signal, through the dependence of the outcome on the previous trial; (3) stay is a covariate of N3b (and N3c, which has the same problem), because in the run of the whole pipeline on simulated session files a planted stay signal was also detected as N3b (the repeat decision depends on the previous contrast); (4) as a precaution, latency enters as deciles rather than as a linear rank, because the simulated units encode latency on a log scale, which a linear rank does not remove completely.

The first run of the checks on the real behaviour of the 463 sessions, and a second run of the whole pipeline on simulated session files, led to six more changes: (5) N3a removes the strength of the choice history (how many of the five, and of the ten before those, earlier choices matched the previous choice) and its side (the mean of the last ten and of the ten before those choices), because a pure code of the prior predicted staying in both conditions (mean score 0.523 after wins, p < 10⁻⁸): a prior coded non-linearly carries how strong the history is, whatever its side, and a strong history predicts staying; (6) N2b removes all N2 covariates from both variables rather than the contrast only (its false-positive rate was 0.073); (7) N2 and N3a remove the covariates with a Poisson regression per unit, and N2 codes the stimulus as side × contrast, because in the run of the pipeline on simulated session files N2 was supported in MRN, which had no planted signal but coded side and choice strongly (see the cross-condition paragraph above); a check with strong mixed coding was added to the validation; (8) N1 removes the outcome and codes the stimulus as side × contrast, N3b uses the Part C pairs and removes the previous hesitation, and N2b counts only where N2 holds, because in the run of the pipeline on simulated files with the real behaviour, planted signals for one test were detected by another (an error signal as N1, a previous-hesitation signal as N3b, a hesitation signal as N2b) and N1 was significant in VISp; (9) in the next run of the pipeline, N1 was still significant brain-wide in VISp (whose simulated units code the stimulus strongly and multiplicatively), N3b after losses had too few sessions once it used the Part C pairs, and N3a after wins was supported in MRN (Holm p 0.047): every test now removes its covariates with a Poisson regression rather than a linear one, N1 and N2 also remove the continuous log latency, N3b is back on the Part B pairs with the previous hesitation as a covariate where it exists, and the region-level false-positive check uses families of 20 sessions as well as 5; (10) the recovery criterion was 80 % detection with 5 sessions of 10 units, which N2 (0.53) and N3a after losses (0.40) did not reach because errors and losses are few. These tests are kept; the criterion is now 80 % within 20 sessions, the number of sessions each test needs is recorded, and a region with fewer sessions is reported as underpowered (below). A third run with the real behaviour led to (11): the session-level false-positive rate was 0.083 for N1 and 0.073 for N3b after losses and for N3c (limit 0.07), with p-values too often small and too often large. The cause was in the null, not in a confound. Even with no simulated confound, 0.065 of the N1 p-values were below 0.05 and 0.059 above 0.95, because the imposter targets had only their own session's covariates removed while the real target and the activity had the real session's removed, so the imposters' scores spread less than the real score. In addition, a real session runs to its end, when the mouse disengages, while an imposter is the first *n* trials of a longer session, so real targets carried more slow trend (share of variance in six slow cosines of trial order: 0.022 against 0.018 for N1, 0.027 against 0.019 for N3c). Imposter targets now also have the real session's covariates removed, and every decoding test removes slow changes over the session (periods down to 50 trials) from the activity and the targets. Over 1,600 simulated sessions per test the rate is now 0.049 for N1, 0.052 for N3c and 0.045 for N3b after losses (classification tests, 400 sessions: N2 0.055, N3a 0.040 and 0.028, N2b 0.048), and detection of planted signals is unchanged (N2 0.61 against 0.66 at 5 sessions, N3a after losses 0.48 against 0.43). The checks were also enlarged (1,000 sessions per test for false positives, 500 with mixed coding) and the seven cross-condition checks are Holm-corrected: at the earlier sizes, a correctly calibrated pipeline would have failed at least one check by chance in about two runs of three. The results of the checks in `results/analysis/synthetic/phase2/` are those of the design as registered.

**Underpowered regions.** For each primary test, the validation records the number of sessions (10 units each) at which a 0.2 SD signal is detected in 80 % of simulated regions. A region tested with fewer sessions is reported as underpowered: if it is not supported, that is not taken as evidence that the region lacks the signal.

## Software

ONE and the IBL loaders for spike sorting and histology (International Brain Laboratory et al., 2023), iblatlas for the Beryl mapping, NumPy (Harris et al., 2020), SciPy (Virtanen et al., 2020), scikit-learn (Pedregosa et al., 2011) and statsmodels (Seabold & Perktold, 2010). The analysis code shared by notebooks 06–09 is `notebooks/phase2_lib.py`.

## References

Benjamini, Y., & Hochberg, Y. (1995). Controlling the false discovery rate: A practical and powerful approach to multiple testing. _Journal of the Royal Statistical Society: Series B, 57_(1), 289–300. https://doi.org/10.1111/j.2517-6161.1995.tb02031.x

Bernardi, S., Benna, M. K., Rigotti, M., Munuera, J., Fusi, S., & Salzman, C. D. (2020). The geometry of abstraction in the hippocampus and prefrontal cortex. _Cell, 183_(4), 954–967.e21. https://doi.org/10.1016/j.cell.2020.09.031

Findling, C., Hubert, F., International Brain Laboratory, Acerbi, L., Benson, B., Benson, J., et al. (2025). Brain-wide representations of prior information in mouse decision-making. _Nature, 645_(8079), 192–200. https://doi.org/10.1038/s41586-025-09226-1

Fisher, R. A. (1925). _Statistical methods for research workers_. Oliver and Boyd.

Hangya, B., Sanders, J. I., & Kepecs, A. (2016). A mathematical framework for statistical decision confidence. _Neural Computation, 28_(9), 1840–1858. https://doi.org/10.1162/NECO_a_00864

Harris, C. R., Millman, K. J., van der Walt, S. J., Gommers, R., Virtanen, P., Cournapeau, D., et al. (2020). Array programming with NumPy. _Nature, 585_(7825), 357–362. https://doi.org/10.1038/s41586-020-2649-2

Harris, K. D. (2020). _Nonsense correlations in neuroscience_ [Preprint]. bioRxiv. https://doi.org/10.1101/2020.11.29.402719

Hoerl, A. E., & Kennard, R. W. (1970). Ridge regression: Biased estimation for nonorthogonal problems. _Technometrics, 12_(1), 55–67. https://doi.org/10.1080/00401706.1970.10488634

Holm, S. (1979). A simple sequentially rejective multiple test procedure. _Scandinavian Journal of Statistics, 6_(2), 65–70.

International Brain Laboratory, Angelaki, D., Benson, B., Benson, J., Birman, D., Bonacchi, N., et al. (2025). A brain-wide map of neural activity during complex behaviour. _Nature, 645_(8079), 177–191. https://doi.org/10.1038/s41586-025-09235-0

International Brain Laboratory, Bonacchi, N., Chapuis, G. A., Churchland, A. K., DeWitt, E. E. J., Faulkner, M., Harris, K. D., et al. (2023). A modular architecture for organizing, processing and sharing neurophysiology data. _Nature Methods, 20_(3), 403–407. https://doi.org/10.1038/s41592-022-01742-6

Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., et al. (2011). Scikit-learn: Machine learning in Python. _Journal of Machine Learning Research, 12_, 2825–2830.

Seabold, S., & Perktold, J. (2010). statsmodels: Econometric and statistical modeling with Python. In S. van der Walt & J. Millman (Eds.), _Proceedings of the 9th Python in Science Conference_ (pp. 92–96). https://doi.org/10.25080/Majora-92bf1922-011

Tibshirani, R. (1996). Regression shrinkage and selection via the lasso. _Journal of the Royal Statistical Society: Series B, 58_(1), 267–288. https://doi.org/10.1111/j.2517-6161.1996.tb02080.x

Virtanen, P., Gommers, R., Oliphant, T. E., Haberland, M., Reddy, T., Cournapeau, D., et al. (2020). SciPy 1.0: Fundamental algorithms for scientific computing in Python. _Nature Methods, 17_(3), 261–272. https://doi.org/10.1038/s41592-019-0686-2

Wilson, R. C., & Collins, A. G. E. (2019). Ten simple rules for the computational modeling of behavioral data. _eLife, 8_, e49547. https://doi.org/10.7554/eLife.49547
