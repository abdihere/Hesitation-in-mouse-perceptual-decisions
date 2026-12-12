# Hesitation in mouse perceptual decisions

Behavioural and neural analysis of hesitation in the International Brain Laboratory (IBL) visual decision task. Code, derived data and study notes.

| Phase | Question | Data | Status |
| ----- | -------- | ---- | ------ |
| **1 · Behaviour** | Does wheel-movement hesitation predict errors beyond the task variables? | trials and wheel traces | analysis pipeline ready; real run pending |
| **2 · Neural** | How does hesitation relate to neural activity? | Neuropixels recordings of the same sessions | planned |

Phase 2 uses the same sessions as phase 1: all of them come from the IBL Brain-Wide Map Neuropixels recordings.

## Phase 1: can wheel-movement hesitation predict errors?

Before choosing, a mouse may pause, reverse the wheel, or take a longer path than it needs. These movements look like hesitation, but they could reflect decision uncertainty or simply movement control and changing engagement. In the IBL task, stimulus contrast varies from trial to trial and the probability of each stimulus side varies between blocks, so sensory difficulty and the block prior can be accounted for separately.

Phase 1 asks whether a movement-based hesitation score improves the prediction of incorrect choices once those task variables are accounted for. The score is treated as a behavioural proxy, not as a direct measure of confidence.

|        | Question                                                                                                                                                       | Role        |
| ------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------- |
| **H1** | Is a 1-SD increase in the hesitation score associated with the odds of an error, adjusting for contrast, block-prior strength and prior–stimulus incongruence?   | primary     |
| **H2** | Does adding the score improve error prediction in mice the model has not seen (mouse-held-out AUC)?                                                               | primary     |
| **S1–S4** | Categorical contrast with contrast × incongruence; each component alone and jointly; no upper latency limit; unadjusted association                          | sensitivity |

## Study notes

0. [Home](notes/osf/00_home.md)
1. [Background and rationale](notes/osf/01_background.md)
2. [Research questions and hypotheses](notes/osf/02_questions_and_hypotheses.md)
3. [Data](notes/osf/03_data.md)
4. [Hesitation measures](notes/osf/04_hesitation_measures.md)
5. [Analysis plan](notes/osf/05_analysis_plan.md)
6. [Sensitivity and validation](notes/osf/06_sensitivity_and_validation.md)
7. [Contingencies, existing data and deviations](notes/osf/07_contingencies_and_deviations.md)
8. [Reproducibility](notes/osf/08_reproducibility.md)
9. [Glossary](notes/osf/09_glossary.md)

## Data

- **Sessions:** the 221 sessions (95 mice) of the Neuromatch IBL tutorial dataset, a subset of the IBL Brain-Wide Map Neuropixels sessions. The list is fixed in `results/data/sessions.csv` after the first run.
- **Trials and wheel:** the `alf/_ibl_trials.*` and `alf/_ibl_wheel.*` objects of each session, from the IBL public database through the ONE API.

No IBL data are redistributed here. Notebook 01 downloads them and writes a checksum list ([`datasets/MANIFEST.sha256`](datasets/MANIFEST.sha256)) of the derived files, so a rerun can be checked against the original one.

## Repository layout

Phase 1 uses notebooks 01–04; phase 2 notebooks will continue the numbering.

| Path                                     | Contents                                                                                     |
| ---------------------------------------- | -------------------------------------------------------------------------------------------- |
| `notebooks/01_data.ipynb`                | session list, extraction of trials and wheel from `alf`, alignment checks, behaviour overview |
| `notebooks/02_hesitation_features.ipynb` | latency, wheel reversals and excess path for every go trial                                   |
| `notebooks/03_analysis.ipynb`            | primary model, mouse-held-out prediction, sensitivity analyses; synthetic mode first, then real |
| `notebooks/04_results.ipynb`             | result figures and the reported numbers, generated from `facts_03.json`                       |
| `results/data/`                          | outputs of notebook 01                                                                        |
| `results/features/`                      | outputs of notebook 02                                                                        |
| `results/analysis/synthetic/`            | synthetic run of notebooks 03 and 04                                                          |
| `results/analysis/real/`                 | real run of notebooks 03 and 04                                                               |
| `notes/osf/`                             | study notes                                                                                   |
| `environment/`                           | package requirements                                                                          |
| `datasets/`                              | checksum list only; the data files are not tracked                                            |

## Reproducing

1. Create a Python 3.11+ environment:
    ```
    pip install -r environment/requirements.txt
    ```
2. Run the notebooks in order from the `notebooks/` folder. Notebook 01 needs internet access to the IBL public database and stops if a critical check fails.
3. Run notebook 03 once in synthetic mode (the default) and confirm the recovery check passes; then set `MODE = "real"` in notebooks 03 and 04 and run both.
4. To confirm a rerun used the same data:
    ```
    sha256sum -c datasets/MANIFEST.sha256
    ```

## References

International Brain Laboratory, Aguillon-Rodriguez, V., Angelaki, D., Bayer, H., Bonacchi, N., Carandini, M., et al. (2021). Standardized and reproducible measurement of decision-making in mice. _eLife, 10_, e63711. https://doi.org/10.7554/eLife.63711
