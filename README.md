# Hesitation in mouse perceptual decisions

[**Muhammad Abdi**](https://www.linkedin.com/in/abdihere/)<sup>1</sup>, [**Rosita Jamalzadeh**](https://www.linkedin.com/in/rosita-jamalzade-b00a4b437/)<sup>2</sup>, [**Pedram Hamidi Rad**](https://www.linkedin.com/in/pedirad/)<sup>3</sup>, [**Zahra Ghazi**](https://www.linkedin.com/in/zahra-ghazi-62658721b/)<sup>4</sup>  
<sup>1</sup>Tarbiat Modares University · <sup>2</sup>Amirkabir University of Technology · <sup>3</sup>Sharif University of Technology · <sup>4</sup>University of Tehran (Tehran, Iran)

Behavioural and neural analysis of hesitation and uncertainty in the International Brain Laboratory (IBL) visual decision task. Code, derived data and study notes.

| Phase | Question | Data | Status |
| ----- | -------- | ---- | ------ |
| **1 · Behaviour** | How does uncertainty show up within a trial (hesitation, errors) and across trials (how outcomes shape the next choice)? | trials and wheel traces | complete (December 2026; presented at BCNC2026); [overview and results](notes/study/phase1/00_overview.md) |
| **2 · Neural** | How do these signals relate to neural activity? | Neuropixels recordings of the same sessions | analysis plan drafted for preregistration; [overview](notes/study/phase2/00_overview.md) |

Phase 2 uses the same sessions as phase 1: all of them are IBL Brain-Wide Map Neuropixels recordings.

## Phase 1: uncertainty within and across trials

In the IBL task (International Brain Laboratory et al., 2021), a head-fixed mouse reports which side a grating appeared on by turning a wheel. Contrast varies from trial to trial and the probability of each side varies between blocks, so sensory difficulty and the block prior can be separated. Phase 1 asks three connected questions.

| Part | Question | Tests | Notebook |
| ---- | -------- | ----- | -------- |
| **A · Hesitation and errors** | Does a movement-based hesitation score (late start, wheel reversals, excess path) predict errors beyond contrast and the block prior, also in mice the model has not seen? | A1 association, A2 mouse-held-out prediction; S1–S4 sensitivity | 03 |
| **B · Outcome history** | Do mice repeat rewarded choices more than they abandon unrewarded ones (win-stay vs lose-shift), and how do the previous trial's contrast, the recent reward rate, the block and sex change this? | B1–B7; SB-a, SB-b sensitivity | 04 |
| **C · The link** | Does a hesitant previous trial change win-stay and lose-shift the way a low-contrast previous trial does? | C1; component analysis | 04 |

Part A tests whether hesitation carries information about the current choice; Part B describes how uncertainty and reward shape the use of past outcomes; Part C asks whether hesitation behaves like uncertainty in that second role too. The hesitation score is a behavioural proxy throughout, not a measure of confidence.

![Design of phase 1](notes/study/figures/D1_design.png)

### Results

463 sessions from 139 mice, 298,450 trials. Every test with its expected direction is in [Results: Part A](notes/study/phase1/06_results_part_a.md) and [Results: Parts B and C](notes/study/phase1/07_results_parts_b_c.md); the interpretation is in the [Discussion](notes/study/phase1/08_discussion.md).

- **Part A.** With contrast, the block prior and prior–stimulus incongruence held constant, 1 SD more hesitation raised the odds of an error (OR 1.28, 95% CI 1.22–1.34; 213,361 trials). Adding the score improved error prediction in held-out mice (AUC 0.782 → 0.790, difference +0.008, 95% CI +0.005 to +0.011). All sensitivity models agree; excess path carries most of the association.
- **Part B.** Win-stay (0.70) exceeded lose-shift (0.42), as in rats (Kalhan et al., 2026). With the current trial and each mouse's side bias held constant, however, a win did not make repeating more likely than a loss (OR 0.95, 95% CI 0.89–1.01), so this difference mostly reflects the structure of the task and the mice's side preferences. In the same models, a reward after a high-contrast trial led to less staying (OR 0.91), in the direction reported by Lak et al. (2020). A loss after a high-contrast trial led to less shifting (OR 0.67). A higher reward history led to more staying after wins and more shifting after losses. The reward-history effects were stronger in biased blocks. Block × contrast and sex effects were not reliable. The contrast and reward-history effects hold without the current-trial controls and at other learning rates.
- **Part C.** A hesitant previous trial was followed by more shifting after a loss (OR 1.07), as a low-contrast trial is, and by less staying after a win (OR 0.82), as a high-contrast trial is. After wins all three components contribute; after losses mainly excess path.

![Hesitation score by outcome and error rate by score quintile](results/analysis/real/figures_05/F1_score_by_outcome.png)

## Study notes

The study pages are Markdown files in this repository ([Home](notes/study/00_home.md)). Each page lists its references.

**Phase 1 · Behaviour**

0. [Overview and main results](notes/study/phase1/00_overview.md)
1. [Background](notes/study/phase1/01_background.md)
2. [Questions and hypotheses](notes/study/phase1/02_questions_and_hypotheses.md)
3. [Data](notes/study/phase1/03_data.md)
4. [Measures](notes/study/phase1/04_measures.md)
5. [Analysis](notes/study/phase1/05_analysis.md)
6. [Results: Part A, hesitation and errors](notes/study/phase1/06_results_part_a.md)
7. [Results: Parts B and C, outcome history](notes/study/phase1/07_results_parts_b_c.md)
8. [Discussion](notes/study/phase1/08_discussion.md)
9. [Existing data, deviations and limits](notes/study/phase1/09_deviations_and_limits.md)
10. [Reproducibility](notes/study/phase1/10_reproducibility.md)
11. [Glossary](notes/study/phase1/11_glossary.md)

**Phase 2 · Neural** (preregistration; answers for the OSF form in [`notes/study/registration/phase2_osf_form.md`](notes/study/registration/phase2_osf_form.md))

0. [Overview of the registration](notes/study/phase2/00_overview.md)
1. [Background](notes/study/phase2/01_background.md)
2. [Questions and hypotheses](notes/study/phase2/02_questions_and_hypotheses.md)
3. [Data and prior knowledge](notes/study/phase2/03_data.md)
4. [Measures](notes/study/phase2/04_measures.md)
5. [Analysis](notes/study/phase2/05_analysis.md)
6. [Contingencies and deviations](notes/study/phase2/06_contingencies.md)
7. [Work plan](notes/study/phase2/07_work_plan.md)

## Data

- **Sessions:** every session in the index of the IBL Brain-Wide Map data release (International Brain Laboratory et al., 2025; ONE tag `Brainwidemap`): 480 sessions from 143 mice in December 2026 (the release page describes 459 sessions from 139 mice). 17 sessions were not served by the public database, leaving 463 sessions from 139 mice (94 male, 45 female) and 298,450 trials. The list is fixed in `results/data/sessions.csv`.
- **Trials and wheel:** the `alf/_ibl_trials.*` and `alf/_ibl_wheel.*` objects of each session, from the IBL public database through the ONE API.
- **Sex of each mouse:** the IBL subject records.

No IBL data are redistributed here. Notebook 01 downloads them and writes a checksum list ([`datasets/MANIFEST.sha256`](datasets/MANIFEST.sha256)) of the derived files, so a rerun can be checked against the original one.

## Repository layout

Phase 1 uses notebooks 01–05; phase 2 uses notebooks 06–09 and the shared code in `notebooks/phase2_lib.py` ([Work plan](notes/study/phase2/07_work_plan.md)).

| Path                                       | Contents                                                                                       |
| ------------------------------------------ | ---------------------------------------------------------------------------------------------- |
| `notebooks/01_data.ipynb`                  | session list, sex, extraction of trials and wheel from `alf`, alignment checks, behaviour overview |
| `notebooks/02_hesitation_features.ipynb`   | latency, wheel reversals and excess path for every go trial                                     |
| `notebooks/03_hesitation_and_errors.ipynb` | Part A; synthetic mode first, then real                                                         |
| `notebooks/04_outcome_history.ipynb`       | Parts B and C; synthetic mode first, then real                                                  |
| `notebooks/05_results.ipynb`               | figures and reported numbers for Parts A–C, generated from `facts_03.json` and `facts_04.json`  |
| `notebooks/phase2_lib.py`                  | phase 2 code: trial sets, tests, decoders, imposter nulls, corrections, encoding, simulation      |
| `notebooks/06_neural_data.ipynb`           | phase 2 neural data (real mode only after registration); simulated session files                 |
| `notebooks/07_decoding.ipynb`              | validation and power; positive controls; N1–N3 decoding; sensitivity analyses                    |
| `notebooks/08_encoding.ipynb`              | single-neuron encoding tests                                                                     |
| `notebooks/09_neural_results.ipynb`        | phase 2 figures and reported numbers                                                             |
| `results/data/`                            | outputs of notebook 01                                                                          |
| `results/features/`                        | outputs of notebook 02                                                                          |
| `results/analysis/synthetic/`              | synthetic runs of notebooks 03–05; `phase2/` (written by the validation run before registration): validation, power curves and synthetic runs of 06–09 |
| `results/analysis/real/`                   | real runs of notebooks 03–05                                                                    |
| `notes/study/`                             | study pages: `00_home.md`, `phase1/`, `phase2/`, `figures/`, `registration/`                    |
| `dissemination/`                           | conference abstract and poster (BCNC2026)                                                       |
| `environment/`                             | package requirements                                                                            |
| `datasets/`                                | checksum list only; the data files are not tracked                                              |

## Reproducing

1. Create a Python 3.13 or later environment (tested on 3.13 and 3.14; the reported run used 3.14):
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
6. To redraw the schematic figures of the pages: `python notes/study/figures/make_figures.py`.
7. Phase 2, before registration: with the phase 1 tables on disk (steps 3–4), run notebooks 06, 07, 08 and 09 with `MODE = "synthetic"` and check `results/analysis/synthetic/phase2/validation.json`. Real mode of notebook 06 downloads the neural data and runs only once the registration link is set in it.

## Dissemination and preregistration

Phase 1 is archived as the release `v1.0-phase1` and was presented as a poster at the 15th Basic and Clinical Neuroscience Congress (BCNC2026): [abstract](dissemination/BCNC2026/Abstract.md) and [poster](dissemination/BCNC2026/Poster.png), with editable versions in [Word](dissemination/BCNC2026/Abstract.docx) and [PowerPoint](dissemination/BCNC2026/Poster.pptx). The phase 2 analysis plan will be preregistered on OSF Registries before any neural data are analysed. At that point the plan is frozen at the tag and release `phase2-registration`, which the registration cites with its full commit hash; the form answers are in [`notes/study/registration/phase2_osf_form.md`](notes/study/registration/phase2_osf_form.md).

Abdi, M., Jamalzadeh, R., Hamidi Rad, P., Ghazi, Z., & Aslefathi, A. (2026, December). *Can wheel-movement hesitation predict errors in mouse perceptual decisions? A cross-validated IBL reanalysis* [Poster presentation, article booklet #690]. 15th Basic and Clinical Neuroscience Congress, Tehran, Iran.

## Citation and licence

See [`CITATION.cff`](CITATION.cff). Code is under the MIT licence ([`LICENSE`](LICENSE)). The text and figures in `notes/study/`, the derived results in `results/`, and the conference material in `dissemination/` are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), except the congress header and logos of the poster template, which belong to BCNC2026. IBL data are not redistributed and keep their own terms.

## References

International Brain Laboratory, Aguillon-Rodriguez, V., Angelaki, D., Bayer, H., Bonacchi, N., Carandini, M., et al. (2021). Standardized and reproducible measurement of decision-making in mice. _eLife, 10_, e63711. https://doi.org/10.7554/eLife.63711

International Brain Laboratory, Angelaki, D., Benson, B., Benson, J., Birman, D., Bonacchi, N., et al. (2025). A brain-wide map of neural activity during complex behaviour. _Nature, 645_(8079), 177–191. https://doi.org/10.1038/s41586-025-09235-0

Kalhan, S., Magnard, R., Zhang, Z., Cheng, Y., & Janak, P. H. (2026). Uncertainty and reward histories have distinct effects on decisions after wins and losses. _Scientific Reports, 16_, 6795. https://doi.org/10.1038/s41598-026-37554-3

Lak, A., Hueske, E., Hirokawa, J., Masset, P., Ott, T., Urai, A. E., Donner, T. H., Carandini, M., Tonegawa, S., Uchida, N., & Kepecs, A. (2020). Reinforcement biases subsequent perceptual decisions when confidence is low, a widespread behavioral phenomenon. _eLife, 9_, e49834. https://doi.org/10.7554/eLife.49834
