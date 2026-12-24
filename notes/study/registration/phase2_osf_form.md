# Phase 2 registration: answers for the OSF Secondary Data Preregistration form

Create the registration directly in OSF Registries (osf.io/registries/osf/new), answering "No" to "Do you have content for registration in an existing OSF project?", and paste each answer into the field of the same name (template: *Secondary Data Preregistration*, based on van den Akker et al., 2021). Fields marked * are required. Where an answer says "see", the linked page is part of the registration; the links point to the tag `phase2-registration`, which is created just before the registration is submitted ([Work plan](../phase2/07_work_plan.md), step 3).

Base URL of the pages: `https://github.com/abdihere/Hesitation-in-mouse-perceptual-decisions/blob/phase2-registration/notes/study/phase2/`

In the registration, cite the tag `phase2-registration` and its full commit hash (`git rev-parse phase2-registration^{commit}`).

---

## Metadata

**Title\***
Hesitation in mouse perceptual decisions, phase 2: neural signals of hesitation, error prediction and outcome history in the IBL Brain-Wide Map

**Description\***
Phase 1 of this project found, in 463 sessions of the International Brain Laboratory (IBL) visual decision task, that wheel movements that look like hesitation predict errors beyond the task variables, and that the previous trial's contrast, outcome and hesitation shape the next choice. Phase 2 asks whether the same signals are present in the Neuropixels recordings of the same sessions (IBL Brain-Wide Map): whether activity before the first wheel movement predicts the coming hesitation (N1) and, independently of stimulus side and choice, the coming error (N2); and whether activity before the next stimulus carries a side-independent signal of repeating the choice and the previous trial's contrast (N3). Population decoding against imposter-session nulls is primary, in six a priori regions (Holm-corrected) and brain-wide (exploratory, FDR); single-neuron encoding models are secondary. No neural data of these sessions had been accessed when this plan was registered.

**Contributors\*** Muhammad Abdi (Tarbiat Modares University), Rosita Jamalzadeh (Amirkabir University of Technology), Pedram Hamidi Rad (Sharif University of Technology), Zahra Ghazi (University of Tehran).

**License\*** CC-By Attribution 4.0 International.

**Subject\*** Life Sciences › Neuroscience and Neurobiology (choose the systems, behavioural and computational neuroscience subjects offered).

**Tags** decision-making; confidence; hesitation; mouse; Neuropixels; International Brain Laboratory; decoding; secondary data; preregistration

## Study information

**Research questions\***

- N1. Does activity in the 100 ms before the first wheel movement predict how hesitant the coming movement will be, beyond the trial's contrast, stimulus side, choice, outcome, block prior and latency and the previous trial's outcome?
- N2. Before the movement, does activity carry information about whether the choice will be correct, in a form that does not depend on the stimulus side or the choice?
- N3a. Before the next stimulus, does activity carry a side-independent signal of whether the mouse will repeat its previous choice, after wins and after losses?
- N3b. Before the next stimulus, does activity encode the contrast of the previous trial, after wins and after losses?

Regions: MOs, ACAd, PL, ORB (ORBl + ORBm + ORBvl), CP and MRN as confirmatory tests; all other Brain-Wide Map regions as exploratory tests. See `02_questions_and_hypotheses.md` and `01_background.md`.

**Hypotheses\***

All one-sided (decoding score above its null). Each is decided per a priori region: supported if the Holm-adjusted (six regions) Fisher-combined p < 0.05 and the median null-corrected score across sessions > 0.

- H-N1. The wheel-hesitation rank (reversals and excess path), with stimulus, choice, outcome, block prior, latency and previous outcome regressed out, is decoded from pre-movement activity ([−100, 0] ms from first movement) better than in imposter sessions. Rationale: single-trial motor-cortex activity reveals vacillation and indecision (Kaufman et al., 2015); in phase 1, reversals and excess path predicted errors.
- H-N2. After the stimulus (side and contrast) and the choice are removed from the activity as multiplicative effects (Poisson regression per unit, fitted on training folds), a decoder of the outcome trained on stimulus-left trials predicts the outcome on held-out stimulus-right trials, and the reverse, better than in imposter sessions (cross-condition generalisation). Rationale: correctness is the interaction of side and choice, both widely encoded; with their main effects removed, only a signal of whether the choice matches the side remains, and only a side-independent one generalises; decision confidence is encoded in orbitofrontal cortex (Kepecs et al., 2008; Masset et al., 2020).
- H-N3a (after wins; after losses). After the main effects of the previous and the upcoming choice and the side and strength of the choice history are removed (fitted on training folds), a decoder of stay versus shift trained on pairs with a left previous choice predicts stay/shift on held-out pairs with a right previous choice, and the reverse, from activity [−600, −100] ms before the next stimulus, better than in imposter sessions.
- H-N3b (after wins; after losses). The previous trial's contrast, with block prior, previous choice, side and hesitation and stay/shift regressed out, is decoded from the same window better than in imposter sessions. Rationale for N3: in phase 1 the previous contrast and outcome changed repeating; confidence-weighted learning involves medial prefrontal and dopaminergic circuits (Lak et al., 2020).

Secondary: N2b (decoded error probability correlates positively with hesitation, both beyond the N2 covariates; in regions where N2 is supported), N3c (previous hesitation decodable before the next stimulus), and single-neuron encoding tests N1-enc, N2-enc (confidence signature: opposite contrast dependence on correct and error trials; Hangya et al., 2016), N3-enc. Positive controls: stimulus side in VISp, choice in GRN (MRN if GRN is not included).

## Data description

**Datasets used\***
IBL Brain-Wide Map data release (ONE tag `Brainwidemap`): for the 463 sessions (139 mice) used in phase 1, the trials and wheel objects, spike-sorting output (`spikes`, `clusters` with quality metrics) and histology-aligned channel locations of all probe insertions, and, for a sensitivity analysis only, video-derived motion energy and paw tracking. See `03_data.md`.

**Data availability\*** Publicly available.

**Data access**
Through the ONE API from the IBL public database (openalyx.internationalbrainlab.org); a free personal account is required.

**Data identifiers**
https://doi.org/10.1038/s41586-025-09235-0 (data paper); release documentation: https://int-brain-lab.github.io/iblenv/notebooks_external/data_release_brainwidemap.html; technical paper: https://figshare.com/articles/preprint/Data_release_-_Brainwide_map_-_Q4_2022/21400815

**Access date\***
Behavioural data (trials, wheel, subject records): 12–13 December 2026. Neural data: not yet accessed; first access after registration (date to be recorded in the repository).

**Data collection procedures\***
Head-fixed mice were trained in the IBL standardised visual decision task and recorded with Neuropixels probes in 12 laboratories with standardised hardware, training and processing (International Brain Laboratory et al., 2021, 2025). The sample is trained mice in recording sessions; electrode targeting and coverage differ between regions, which limits power in sparsely sampled regions.

**Data collection procedures documentation**
International Brain Laboratory et al. (2021, 2025); the release technical paper above.

**Codebook**
ALF dataset definitions in the IBL documentation; variable definitions of this study in `04_measures.md`.

**Codebook documentation**
`firstMovement_times`, `stimOn_times`, `feedbackType`, `choice`, `contrastLeft/Right`, `probabilityLeft`; `spikes.times`, `spikes.clusters`; `clusters.metrics` (`label`); channel locations (Allen atlas, Beryl mapping).

## Variables

**Manipulated variables**
Set by the task, not by this study: stimulus side, contrast (0, 6.25, 12.5, 25, 100 %) and block prior (P(left) = 0.2, 0.5, 0.8). They enter as covariates or conditions, as listed in `04_measures.md`.

**Manipulated variables documentation** International Brain Laboratory et al. (2021).

**Measured variables\***
Neural: spike counts per unit in three windows (pre-movement [−100, 0] ms from first movement; ITI [−600, −100] ms before stimulus onset; stimulus [0, 100] ms), with the covariates of each test removed per unit by a Poisson regression (log link; decoder input: Pearson residuals; in N2 and N3a fitted on the training folds); every decoding test also removes slow changes over the session (cosines of trial order with periods down to 50 trials) from the activity and the targets. Behavioural targets: wheel-hesitation rank (mean within-session rank of reversals and excess path), outcome (error/correct), stay/shift, previous contrast (levels 0–4). Covariates and conditions per test: see the table in `04_measures.md`.

**Missing data**
Sessions whose spike sorting or histology cannot be loaded are left out and listed. Trials without a first-movement time or wheel features are excluded as in phase 1. In N3, pairs whose ITI window starts before the previous stimulus was turned off are excluded, and sessions without `stimOff_times` are left out of N3. Units with no spike in a window on more than 95 % of trials are dropped from that test.

**Unit of analysis**
Decoding is per region and session; sessions are combined per region. Units: IBL quality-control label = 1. Region in a session: ≥ 5 units; region: ≥ 2 sessions and ≥ 20 units. Per-test minimums: N1 ≥ 100 trials; N2 ≥ 10 errors and ≥ 10 correct trials per stimulus side; N3a ≥ 10 stay and ≥ 10 shift pairs per previous-choice side; N3b, N3c ≥ 100 pairs. Expected: up to 463 sessions; the release reports 75,708 quality-controlled units and 201 regions meeting these criteria across its sessions.

**Statistical outliers** No trial or unit is removed as an outlier; the square-root transform limits the influence of high counts.

**Sampling weights** Not applicable.

## Knowledge of data

**Prior publication/dissemination**
Phase 1 of this project (behaviour of the same sessions): pages and code in the project repository (GitHub), release `v1.0-phase1`. Conference poster on the behavioural question: M. Abdi, R. Jamalzadeh, P. Hamidi Rad, Z. Ghazi, A. Aslefathi, *Can wheel-movement hesitation predict errors in mouse perceptual decisions? A cross-validated IBL reanalysis*, 15th Basic and Clinical Neuroscience Congress (BCNC2026), Tehran, December 2026 (booklet #690); abstract and poster in `dissemination/BCNC2026/` of the repository. Published analyses of the neural data by others: International Brain Laboratory et al. (2025); Findling et al. (2025).

**Prior knowledge\***
The behavioural results of phase 1 are known (hesitation predicts errors; previous contrast, outcome, reward rate and hesitation shape the next choice). The published Brain-Wide Map results are known: where stimulus, choice, feedback, wheel movement and the block prior are decodable. No spike, cluster, channel, histology or video data of these sessions have been downloaded or viewed. Regions, windows and controls were chosen from the published results and phase 1 only. See `03_data.md`.

## Analyses

**Statistical models\***
Per region and session: ridge regression (N1, N3b, N3c; 5-fold cross-validation, inner 3-fold choice of penalty; out-of-fold R²) or L2 logistic regression with balanced class weights (N2, N3a; cross-condition within 5-fold cross-validation: train on one condition, test on the held-out trials of the other, both directions; balanced accuracy). Null: M imposter sessions from other mice (M = 200 a priori, 100 brain-wide and sensitivity analyses), whose behavioural targets and conditions are decoded from the real neural data by the same procedure (continuous imposter targets have their own and the real session's covariates removed); session p = (1 + #null ≥ real)/(M + 1). Sessions combined by Fisher's method; effect size = median of real minus null-median across sessions. Encoding: per-unit linear regressions with the tested terms in `05_analysis.md`, fraction of significant units against 50 imposters. See `05_analysis.md`.

**Effect size**
No effect size is predicted. Effect sizes (null-corrected R² or balanced accuracy, median across sessions; fraction of sessions with p < 0.05) are reported for every region.

**Statistical power**
Estimated before registration by simulation, using the real trial structure of the 463 sessions and simulated units with confounds and planted signals of 0.1–0.3 SD, over 2–20 sessions and 5–50 units per session (a region counts as detected if its Fisher p < 0.05/6 and its median null-corrected score > 0); the power curves and the validation results are in the repository at the registered tag (`results/analysis/synthetic/phase2/`, `power.csv`, `validation.json`, figures in `figures/`).

**Inference criteria**
One-sided tests against the imposter null. Confirmatory: Holm across the six a priori regions, separately for N1, N2, N3a-wins, N3a-losses, N3b-wins, N3b-losses; supported if adjusted p < 0.05 and median null-corrected score > 0. A region tested with fewer sessions than the test needs for 80 % power (from the simulations; recorded in `validation.json`) is reported as underpowered, and a null result there is not taken as absence of the signal. Secondary tests: same rule, labelled secondary. Exploratory: Benjamini–Hochberg FDR q = 0.01 across all included regions per test. Positive controls (P1, P2) must reach Fisher p < 0.05 before any hypothesis test is run.

**Assumption violation/Model non-convergence**
Non-converging decoders: iteration limit raised tenfold, then the session is left out of that test and counted. Too few imposters: use all eligible if ≥ 50, else leave the session out. Untestable a priori regions: Holm over the tested regions. See `06_contingencies.md`.

**Reliability and robustness testing**
SN-a latency 80 ms–2 s; SN-b video movement covariates; SN-c L1 decoders; SN-d ≥ 10 units per region and session; SN-e ITI window [−400, −100] ms; SN-f five fold seeds. Primary results keep their status; dependence is reported. Validation on simulated data before registration: false-positive rate, cross-condition design under pure choice/prior codes, recovery of planted signals (`05_analysis.md`); the design changes made after the first simulation runs, and the change of the recovery criterion, are listed there.

**Exploratory analysis**
Brain-wide maps of all tests; time-resolved decoding in sliding windows in the a priori regions; between-region comparisons of effect sizes; relation of neural effects to each mouse's behavioural effects.

---

## References

Findling, C., Hubert, F., International Brain Laboratory, Acerbi, L., Benson, B., Benson, J., et al. (2025). Brain-wide representations of prior information in mouse decision-making. _Nature, 645_(8079), 192–200. https://doi.org/10.1038/s41586-025-09226-1

Hangya, B., Sanders, J. I., & Kepecs, A. (2016). A mathematical framework for statistical decision confidence. _Neural Computation, 28_(9), 1840–1858. https://doi.org/10.1162/NECO_a_00864

International Brain Laboratory, Aguillon-Rodriguez, V., Angelaki, D., Bayer, H., Bonacchi, N., Carandini, M., et al. (2021). Standardized and reproducible measurement of decision-making in mice. _eLife, 10_, e63711. https://doi.org/10.7554/eLife.63711

International Brain Laboratory, Angelaki, D., Benson, B., Benson, J., Birman, D., Bonacchi, N., et al. (2025). A brain-wide map of neural activity during complex behaviour. _Nature, 645_(8079), 177–191. https://doi.org/10.1038/s41586-025-09235-0

Kaufman, M. T., Churchland, M. M., Ryu, S. I., & Shenoy, K. V. (2015). Vacillation, indecision and hesitation in moment-by-moment decoding of monkey motor cortex. _eLife, 4_, e04677. https://doi.org/10.7554/eLife.04677

Kepecs, A., Uchida, N., Zariwala, H. A., & Mainen, Z. F. (2008). Neural correlates, computation and behavioural impact of decision confidence. _Nature, 455_(7210), 227–231. https://doi.org/10.1038/nature07200

Lak, A., Okun, M., Moss, M. M., Gurnani, H., Farrell, K., Wells, M. J., Reddy, C. B., Kepecs, A., Harris, K. D., & Carandini, M. (2020). Dopaminergic and prefrontal basis of learning from sensory confidence and reward value. _Neuron, 105_(4), 700–711.e6. https://doi.org/10.1016/j.neuron.2019.11.018

Masset, P., Ott, T., Lak, A., Hirokawa, J., & Kepecs, A. (2020). Behavior- and modality-general representation of confidence in orbitofrontal cortex. _Cell, 182_(1), 112–126.e18. https://doi.org/10.1016/j.cell.2020.05.022

van den Akker, O. R., Weston, S., Campbell, L., Chopik, B., Damian, R., Davis-Kean, P., Hall, A., Kosie, J., Kruse, E., Olsen, J., Ritchie, S., Valentine, K. D., van 't Veer, A., & Bakker, M. (2021). Preregistration of secondary data analysis: A template and tutorial. _Meta-Psychology, 5_, 2625. https://doi.org/10.15626/MP.2020.2625
