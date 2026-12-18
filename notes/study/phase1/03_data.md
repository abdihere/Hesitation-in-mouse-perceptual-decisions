# Data

## The task

Head-fixed mice reported the side of a visual grating (left or right of the screen) by turning a wheel with their front paws, which moved the grating to the centre; a correct choice was rewarded with water and an error was followed by a noise burst and a time-out (International Brain Laboratory et al., 2021). Contrast was drawn on each trial from 0, 6.25, 12.5, 25 and 100 %. After an initial block in which both sides were equally likely, the probability of a left stimulus alternated between 0.2 and 0.8 in blocks of variable length (International Brain Laboratory et al., 2021; Findling et al., 2025). The sessions used here are recording sessions of trained mice from the Brain-Wide Map (International Brain Laboratory et al., 2025).

## Source

All data come from the IBL public database (`openalyx.internationalbrainlab.org`), read with the ONE API, which searches the database and loads files in the IBL's `alf` format (International Brain Laboratory et al., 2023).

| Object | Fields used |
|---|---|
| `alf/_ibl_trials.*` | `contrastLeft`, `contrastRight`, `probabilityLeft`, `choice`, `feedbackType`, `stimOn_times`, `goCue_times`, `firstMovement_times`, `response_times`, `feedback_times`, `rewardVolume`, `intervals` |
| `alf/_ibl_wheel.*` | `timestamps`, `position` |
| Alyx `subjects` | `sex` of each mouse |

## Sessions

The sample is every session in the index of the IBL Brain-Wide Map data release, identified by its ONE tag `Brainwidemap`. The release documentation describes 459 Neuropixels sessions with 699 probe insertions from 139 mice in 12 laboratories (International Brain Laboratory, 2023); the index listed 480 sessions from 143 mice when the list was built in December 2026. Seventeen of the 480 sessions were not served by the public database ('No Session matches the given query'), leaving **463 sessions from 139 mice** (94 male, 45 female by the subject records) and **298,450 trials**, of which 297,285 were go trials and 1,165 no-go trials. Every session had at least 401 trials (median 600, maximum 1,525), and each mouse contributed 1 to 13 sessions (median 3). In every session the trials and wheel objects were found in the `alf` collection.

The list is written once to `results/data/sessions.csv` and read from there in every later run, so later changes to the release cannot change the sample unnoticed. Results apply to trained mice in recording sessions, not to mice in training.

![Psychometric and chronometric curves](../../../results/data/figures/A_psychometric_chronometric.png)

*Figure D1. Left: probability of a rightward choice against signed contrast, separately for the three block priors. Right: median latency from stimulus onset to first movement against contrast. All 463 sessions.*

![Trials per session](../../../results/data/figures/B_trials_per_session.png)

*Figure D2. Number of trials per session.*

## Trial table

Notebook 01 builds one row per trial from the `alf` objects of each session. Every field of a row and the wheel trace used for it belong to the same trial, and rows keep their order within the session.

| Column | Definition |
|---|---|
| `stim_side` | +1 if only `contrastRight` is filled, −1 if only `contrastLeft` is filled (also on 0 % trials); 0 if undecidable |
| `contrast` | the contrast on the stimulus side |
| `RT` (latency) | `firstMovement_times − stimOn_times`; the first-movement time is detected from the wheel trace by the IBL pipeline (International Brain Laboratory et al., 2021) |
| `sex` | M, F, or U (unknown) |
| `wheel_net_sign` | sign of the wheel displacement between first movement and response (used for a check only) |

## Data checks

A failed critical check stops notebook 01; the results are written to `results/data/checks.csv`.

| Check | Rule | Critical | Result |
|---|---|---|---|
| One row per (session, trial) | no duplicates | yes | 0 duplicates |
| Stimulus side defined | ≥ 99.9 % of trials | yes | 100 % |
| Block priors | only 0.2, 0.5, 0.8 | yes | 0.2, 0.5, 0.8 |
| Feedback agrees with choice and stimulus side | ≥ 99 % of go trials | yes | 100 % |
| Wheel turns the way the choice says | ≥ 90 % agreement in ≥ 99 % of sessions, either sign, per session | yes | all 463 sessions; all with the same sign |
| All sessions extracted | all sessions in `sessions.csv` | no | 463 of 463 |
| Latency longer at 0 % than at 100 % contrast | median comparison | no | 0.192 s vs 0.131 s |

The feedback and wheel-direction checks confirm that each trial's labels and wheel trace belong together: if they came from different trials, both would fall to about 50 %. The wheel direction is checked session by session in either sign because the release notes report that the wheel polarity of some sessions was corrected in 2025; the hesitation features do not depend on the sign.

## Exclusions

**Part A** (notebook 03), in order: no-go trials and trials without valid feedback; latency outside 0.05–2 s; trials without a block prior or with an undecidable stimulus side; trials whose response window has fewer than 5 wheel samples; sessions with fewer than 50 remaining trials. The latency window follows common practice for removing anticipatory and very slow responses (Ratcliff, 1993); its upper limit is varied in a sensitivity analysis (S3). The analysis set kept 213,361 of the 297,285 go trials: the latency window removed 83,908 (35,676 with movement before stimulus onset, 17,132 with latency below 0.05 s, 28,244 above 2 s and 2,856 without a first-movement time), missing wheel features 16 more, and no session fell below 50 trials.

**Parts B and C** (notebook 04): a trial enters as a pair with its predecessor when both are go trials with valid feedback, a block prior and a defined stimulus side, and are consecutive in the session; sessions with fewer than 50 pairs are dropped. Part C further requires that the previous trial has a hesitation score (latency 0.05–2 s, wheel features available). No latency limit applies to the current trial in Parts B and C. This gave 296,055 pairs (243,728 after wins, 52,327 after losses), of which 212,836 had a previous-trial hesitation score.

## Download

Notebook 01 loads the index of the release once (`one.load_cache(tag="Brainwidemap")`), so that looking up each session's files does not need a database request; the public server limits how many requests a client can make. Data files are then downloaded per session, with a short pause between sessions. Five sessions spread over the list are tried first; if all of them fail, the notebook stops, because that points to a setup problem rather than to single sessions. Instructions for access are in the release documentation (International Brain Laboratory, n.d.).

## References

Findling, C., Hubert, F., International Brain Laboratory, Acerbi, L., Benson, B., Benson, J., et al. (2025). Brain-wide representations of prior information in mouse decision-making. _Nature, 645_(8079), 192–200. https://doi.org/10.1038/s41586-025-09226-1

International Brain Laboratory. (n.d.). _Data release – Brain Wide Map_ [Documentation]. Retrieved December 13, 2026, from https://int-brain-lab.github.io/iblenv/notebooks_external/data_release_brainwidemap.html

International Brain Laboratory. (2023). _Data release – Brainwide map – Q4 2022_ [Technical paper, version 6]. figshare. https://figshare.com/articles/preprint/Data_release_-_Brainwide_map_-_Q4_2022/21400815

International Brain Laboratory, Aguillon-Rodriguez, V., Angelaki, D., Bayer, H., Bonacchi, N., Carandini, M., et al. (2021). Standardized and reproducible measurement of decision-making in mice. _eLife, 10_, e63711. https://doi.org/10.7554/eLife.63711

International Brain Laboratory, Angelaki, D., Benson, B., Benson, J., Birman, D., Bonacchi, N., et al. (2025). A brain-wide map of neural activity during complex behaviour. _Nature, 645_(8079), 177–191. https://doi.org/10.1038/s41586-025-09235-0

International Brain Laboratory, Bonacchi, N., Chapuis, G. A., Churchland, A. K., DeWitt, E. E. J., Faulkner, M., Harris, K. D., et al. (2023). A modular architecture for organizing, processing and sharing neurophysiology data. _Nature Methods, 20_(3), 403–407. https://doi.org/10.1038/s41592-022-01742-6

Ratcliff, R. (1993). Methods for dealing with reaction time outliers. _Psychological Bulletin, 114_(3), 510–532. https://doi.org/10.1037/0033-2909.114.3.510
