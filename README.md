# Hesitation in mouse perceptual decisions

Behavioural and neural analysis of hesitation and uncertainty in the International Brain Laboratory (IBL) visual decision task. Code, derived data and study notes.

| Phase | Question | Data | Status |
| ----- | -------- | ---- | ------ |
| **1 · Behaviour** | How does uncertainty show up within a trial (hesitation, errors) and across trials (how outcomes shape the next choice)? | trials and wheel traces | complete (December 2026); [overview and results](notes/study/phase1/00_overview.md) |
| **2 · Neural** | How do these signals relate to neural activity? | Neuropixels recordings of the same sessions | registration drafted; [overview](notes/study/phase2/00_overview.md) |

Phase 2 uses the same sessions as phase 1: all of them are IBL Brain-Wide Map Neuropixels recordings.

## Authors

- [**Muhammad Abdi**](https://www.linkedin.com/in/abdihere/)<sup>1</sup>
- [**Rosita Jamalzadeh**](https://www.linkedin.com/in/rosita-jamalzade-b00a4b437/)<sup>2</sup>
- [**Pedram Hamidi Rad**](https://www.linkedin.com/in/pedirad/)<sup>3</sup>
- [**Zahra Ghazi**](https://www.linkedin.com/in/zahra-ghazi-62658721b/)<sup>4</sup>

<sup>1</sup> Department of Psychology, Faculty of Humanities, Tarbiat Modares University, Tehran, Iran  
<sup>2</sup> Department of Computer Sciences, Faculty of Mathematics and Computer Sciences, Amirkabir University of Technology, Tehran, Iran  
<sup>3</sup> Department of Chemistry, Faculty of Chemistry, Sharif University of Technology, Tehran, Iran  
<sup>4</sup> Department of Sciences, Faculty of Chemistry, University of Tehran, Tehran, Iran  

Correspondence: abdisayshi@gmail.com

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

- **Part A.** With contrast, the block prior and prior–stimulus incongruence held constant, 1 SD more hesitation raised the odds of an error (OR 1.28, 95 % CI 1.22–1.34; 213,361 trials). Adding the score improved error prediction in held-out mice (AUC 0.782 → 0.790, difference +0.008, 95 % CI +0.005 to +0.011). All sensitivity models agree; excess path carries most of the association.
- **Part B.** Win-stay (0.70) exceeded lose-shift (0.42), as in rats (Kalhan et al., 2026). With the current trial controlled, a reward after a high-contrast trial led to less staying (OR 0.91), in the direction reported by Lak et al. (2020). A loss after a high-contrast trial led to less shifting (OR 0.67). A higher reward history led to more staying after wins and more shifting after losses. The reward-history effects were stronger in biased blocks. Block × contrast and sex effects were not reliable. The contrast and reward-history effects hold without the current-trial controls and at other learning rates.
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

**Phase 2 · Neural** (registration; answers for the OSF form in [`notes/study/registration/phase2_osf_form.md`](notes/study/registration/phase2_osf_form.md))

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

Phase 1 uses notebooks 01–05; phase 2 will use notebooks 06–09 ([Work plan](notes/study/phase2/07_work_plan.md)).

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
| `notes/study/`                               | study pages: `00_home.md`, `phase1/`, `phase2/`, `figures/`, `registration/` |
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
6. To redraw the schematic figures of the pages: `python notes/study/figures/make_figures.py`.

## Dissemination

Poster presentation: M. Abdi, R. Jamalzadeh, P. Hamidi Rad, Z. Ghazi, A. Aslefathi. *Can wheel-movement hesitation predict errors in mouse perceptual decisions? A cross-validated IBL reanalysis.* 15th Basic and Clinical Neuroscience Congress (BCNC2026), Tehran, Iran, December 2026 (article booklet, #690). The abstract and poster are in [`dissemination/BCNC2026/`](dissemination/BCNC2026/): [abstract (Markdown)](dissemination/BCNC2026/Abstract.md), [abstract (Word)](dissemination/BCNC2026/Abstract.docx), [poster (PNG)](dissemination/BCNC2026/Poster.png), [poster (PowerPoint)](dissemination/BCNC2026/Poster.pptx). The poster reports an earlier behavioural analysis that phase 1 replaced, so the numbers in the notes above are the current ones.

![Poster](dissemination/BCNC2026/Poster.png)

## Registration and archiving

The project is hosted on GitHub; no OSF project is used (OSF closed the creation of new projects on 16 November 2026). Two GitHub releases mark the stages: `v1.0-phase1` (phase 1, complete) and `phase2-registration`, which freezes the phase 2 plan before any neural data are loaded. The phase 2 preregistration is submitted through OSF Registries, which does not require an OSF project ([form answers](notes/study/registration/phase2_osf_form.md)), and cites the tag together with its full commit hash.

Phase 2 registration: *to be added after submission.*

## Citation and licence

See [`CITATION.cff`](CITATION.cff). Code is under the MIT licence ([`LICENSE`](LICENSE)). The text and figures in `notes/study/` the derived results in `results/` and the conference material in `dissemination/` are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). IBL data are not redistributed and keep their own terms.

## References

International Brain Laboratory, Aguillon-Rodriguez, V., Angelaki, D., Bayer, H., Bonacchi, N., Carandini, M., et al. (2021). Standardized and reproducible measurement of decision-making in mice. _eLife, 10_, e63711. https://doi.org/10.7554/eLife.63711

International Brain Laboratory, Angelaki, D., Benson, B., Benson, J., Birman, D., Bonacchi, N., et al. (2025). A brain-wide map of neural activity during complex behaviour. _Nature, 645_(8079), 177–191. https://doi.org/10.1038/s41586-025-09235-0

Kalhan, S., Magnard, R., Zhang, Z., Cheng, Y., & Janak, P. H. (2026). Uncertainty and reward histories have distinct effects on decisions after wins and losses. _Scientific Reports, 16_, 6795. https://doi.org/10.1038/s41598-026-37554-3

Lak, A., Hueske, E., Hirokawa, J., Masset, P., Ott, T., Urai, A. E., Donner, T. H., Carandini, M., Tonegawa, S., Uchida, N., & Kepecs, A. (2020). Reinforcement biases subsequent perceptual decisions when confidence is low, a widespread behavioral phenomenon. _eLife, 9_, e49834. https://doi.org/10.7554/eLife.49834
