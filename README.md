# Hesitation in mouse perceptual decisions

Behavioural and neural analysis of hesitation and uncertainty in the International Brain Laboratory (IBL) visual decision task. Code, derived data and study notes.

| Phase | Question | Data | Status |
| ----- | -------- | ---- | ------ |
| **1 · Behaviour** | How does uncertainty show up within a trial (hesitation, errors) and across trials (how outcomes shape the next choice)? | trials and wheel traces | real run done (December 2026); [results](notes/osf/10_results.md) |
| **2 · Neural** | How do these signals relate to neural activity? | Neuropixels recordings of the same sessions | planned |

Phase 2 uses the same sessions as phase 1: all of them are IBL Brain-Wide Map Neuropixels recordings.

## Phase 1: uncertainty within and across trials

In the IBL task, a head-fixed mouse reports which side a grating appeared on by turning a wheel. Contrast varies from trial to trial and the probability of each side varies between blocks, so sensory difficulty and the block prior can be separated. Phase 1 asks three connected questions.

| Part | Question | Tests | Notebook |
| ---- | -------- | ----- | -------- |
| **A · Hesitation and errors** | Does a movement-based hesitation score (late start, wheel reversals, excess path) predict errors beyond contrast and the block prior, also in mice the model has not seen? | A1 association, A2 mouse-held-out prediction; S1–S4 sensitivity | 03 |
| **B · Outcome history** | Do mice repeat rewarded choices more than they abandon unrewarded ones (win-stay vs lose-shift), and how do the previous trial's contrast, the recent reward rate, the block and sex change this? | B1–B7; SB-a, SB-b sensitivity | 04 |
| **C · The link** | Does a hesitant previous trial change win-stay and lose-shift the way a low-contrast previous trial does? | C1; component analysis | 04 |

Part A tests whether hesitation carries information about the current choice; Part B describes how uncertainty and reward shape the use of past outcomes; Part C asks whether hesitation behaves like uncertainty in that second role too. The hesitation score is a behavioural proxy throughout, not a measure of confidence.

### Results

463 sessions from 139 mice, 298,450 trials. Full results, with every test against its expected direction, are in [Results of phase 1](notes/osf/10_results.md).

- **Part A.** With contrast, the block prior and prior–stimulus incongruence held constant, 1 SD more hesitation raised the odds of an error (OR 1.28, 95 % CI 1.22–1.34; 213,361 trials). Adding the score improved error prediction in held-out mice (AUC 0.782 → 0.790, difference +0.008, 95 % CI +0.005 to +0.011). All sensitivity models agree; excess path carries most of the association.
- **Part B.** Win-stay (0.70) exceeded lose-shift (0.42). With the current trial controlled, a reward after a high-contrast trial led to less staying (OR 0.91), in the direction reported by Lak et al. (2020). A loss after a high-contrast trial led to less shifting (OR 0.67). A higher reward history led to more staying after wins and more shifting after losses. The reward-history effects were stronger in biased blocks. Block × contrast and sex effects were not reliable. The contrast and reward-history effects hold without the current-trial controls and at other learning rates.
- **Part C.** A hesitant previous trial was followed by more shifting after a loss (OR 1.07), as a low-contrast trial is, and by less staying after a win (OR 0.82), as a high-contrast trial is. After wins all three components contribute; after losses mainly excess path.

## Study notes

0. [Home](notes/osf/00_home.md)
1. [Background and rationale](notes/osf/01_background.md)
2. [Research questions and hypotheses](notes/osf/02_questions_and_hypotheses.md)
3. [Data](notes/osf/03_data.md)
4. [Measures](notes/osf/04_measures.md)
5. [Analysis plan](notes/osf/05_analysis_plan.md)
6. [Sensitivity and validation](notes/osf/06_sensitivity_and_validation.md)
7. [Contingencies, existing data and deviations](notes/osf/07_contingencies_and_deviations.md)
8. [Reproducibility](notes/osf/08_reproducibility.md)
9. [Glossary](notes/osf/09_glossary.md)
10. [Results of phase 1](notes/osf/10_results.md)

## Data

- **Sessions:** every session in the index of the IBL Brain-Wide Map data release (ONE tag `Brainwidemap`): 480 sessions from 143 mice in December 2026 (the release page describes 459 sessions from 139 mice). 17 sessions were not served by the public database, leaving 463 sessions from 139 mice (94 male, 45 female) and 298,450 trials. The list is fixed in `results/data/sessions.csv`.
- **Trials and wheel:** the `alf/_ibl_trials.*` and `alf/_ibl_wheel.*` objects of each session, from the IBL public database through the ONE API.
- **Sex of each mouse:** the IBL subject records.

No IBL data are redistributed here. Notebook 01 downloads them and writes a checksum list ([`datasets/MANIFEST.sha256`](datasets/MANIFEST.sha256)) of the derived files, so a rerun can be checked against the original one.

## Repository layout

Phase 1 uses notebooks 01–05; phase 2 notebooks will continue the numbering.

| Path                                       | Contents                                                                                       |
| ------------------------------------------ | ---------------------------------------------------------------------------------------------- |
| `notebooks/01_data.ipynb`                  | session list, sex, extraction of trials and wheel from `alf`, alignment checks, behaviour overview |
| `notebooks/02_hesitation_features.ipynb`   | latency, wheel reversals and excess path for every go trial                                     |
| `notebooks/03_hesitation_and_errors.ipynb` | Part A; synthetic mode first, then real                                                         |
| `notebooks/04_outcome_history.ipynb`       | Parts B and C; synthetic mode first, then real                                                  |
| `notebooks/05_results.ipynb`               | figures and reported numbers for Parts A–C, generated from `facts_03.json` and `facts_04.json`  |
| `results/data/`                            | outputs of notebook 01                                                                          |
| `results/features/`                        | outputs of notebook 02                                                                          |
| `results/analysis/synthetic/`              | synthetic runs of notebooks 03–05                                                               |
| `results/analysis/real/`                   | real runs of notebooks 03–05                                                                    |
| `notes/osf/`                               | study notes                                                                                     |
| `environment/`                             | package requirements                                                                            |
| `datasets/`                                | checksum list only; the data files are not tracked                                              |

## Reproducing

1. Create a Python 3.11+ environment:
    ```
    pip install -r environment/requirements.txt
    ```
2. Run notebooks 03 and 04 with `MODE = "synthetic"` and confirm both recovery checks pass.
3. Run notebooks 01 and 02 from the `notebooks/` folder. Notebook 01 needs internet access and a free account on the IBL public database ([sign up](https://openalyx.internationalbrainlab.org/signup)); set `IBL_USERNAME`, and ONE asks for the password once and then caches a login token. The notebook stops if a critical check fails.
4. Set `MODE = "real"` in notebooks 03, 04 and 05 and run them in order.
5. To confirm a rerun used the same data:
    ```
    sha256sum -c datasets/MANIFEST.sha256
    ```

## References

International Brain Laboratory, Aguillon-Rodriguez, V., Angelaki, D., Bayer, H., Bonacchi, N., Carandini, M., et al. (2021). Standardized and reproducible measurement of decision-making in mice. _eLife, 10_, e63711. https://doi.org/10.7554/eLife.63711

Kalhan, S., Magnard, R., Cheng, Y., & Janak, P. H. (2026). Uncertainty and reward histories have distinct effects on decisions after wins and losses. _Scientific Reports_. Preprint: https://doi.org/10.1101/2025.08.14.670176

Lak, A., Hueske, E., Hirokawa, J., Masset, P., Ott, T., Urai, A. E., Donner, T. H., Carandini, M., Tonegawa, S., Uchida, N., & Kepecs, A. (2020). Reinforcement biases subsequent perceptual decisions when confidence is low, a widespread behavioral phenomenon. _eLife, 9_, e49834. https://doi.org/10.7554/eLife.49834
