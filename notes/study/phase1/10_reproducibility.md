# Reproducibility

## Data source

| Dataset | What the study uses | Access |
|---|---|---|
| IBL Brain-Wide Map data release (ONE tag `Brainwidemap`) on the IBL public database (`openalyx.internationalbrainlab.org`) | the session list; `alf` trials and wheel objects of every session; subject records (sex) | public, through the ONE API (International Brain Laboratory et al., 2023); needs a free personal account ([sign up](https://openalyx.internationalbrainlab.org/signup), by email or ORCiD) |

## Checksums

Notebook 01 writes `datasets/MANIFEST.sha256` with the SHA-256 of the trial table and of each per-session file. The files are written with fixed timestamps, so their hashes depend on content only. A rerun can be checked with:

```
sha256sum -c datasets/MANIFEST.sha256
```

The IBL database can release new revisions of a session's files; a checksum mismatch after a rerun means the downloaded data changed, and the run should not be compared with the earlier one without saying so.

## Software environment

`environment/requirements.txt` lists the packages and minimum versions. ONE 3.6.2 or later is required on Python 3.14: Python 3.14 changed how filename wildcards are translated to regular expressions, and earlier ONE versions then find no datasets when loading an object (notebook 01 checks this and stops with the fix). The pipeline has been tested on Python 3.13 and 3.14 with pandas 3. The real run used Python 3.14.4, NumPy 2.3.5, pandas 3.1.2, ONE 3.6.2 and statsmodels 0.15.0 (`results/data/environment.json` and the facts files). The full environment of a run can be frozen with `pip freeze > environment/requirements.lock.txt`.

## How to reproduce

1. Install the requirements, and create a free account on the IBL public database. Set `IBL_USERNAME` (environment variable or the setting in notebook 01); on the first run ONE asks for the password, or for ORCiD accounts the API token from the database's `/me` page, and caches a login token.
2. Run notebooks 03 and 04 with `MODE = "synthetic"` and check `synthetic_recovery.json` and `synthetic_recovery_04.json` in `results/analysis/synthetic/`.
3. Run notebooks 01 and 02 (internet access needed for 01).
4. Set `MODE = "real"` in notebooks 03, 04 and 05 and run them in order.

## Repository layout

| Path | Contents |
|---|---|
| `notebooks/01_data.ipynb` | session list, sex, trial and wheel extraction, data checks |
| `notebooks/02_hesitation_features.ipynb` | trial-level hesitation features |
| `notebooks/03_hesitation_and_errors.ipynb` | Part A |
| `notebooks/04_outcome_history.ipynb` | Parts B and C |
| `notebooks/05_results.ipynb` | figures and reported numbers |
| `notebooks/phase2_lib.py`, `notebooks/06`–`09` | phase 2 ([Work plan](../phase2/07_work_plan.md)) |
| `results/` | outputs of the notebooks |
| `notes/study/00_home.md` | project home page |
| `notes/study/phase1/` | these pages |
| `notes/study/phase2/` | phase 2 registration pages |
| `notes/study/registration/` | answers for the OSF registration form |
| `notes/study/figures/` | schematic figures and the script that draws them |
| `datasets/` | checksum list only |
| `environment/` | package requirements |
| `dissemination/` | conference abstract and poster |
| `CITATION.cff`, `LICENSE` | how to cite the repository; code licence (MIT) |
| `.gitattributes` | language statistics on GitHub: notebooks count as Python, pages as documentation |

## The pages

The pages are Markdown files with figures linked by relative paths, so they render on GitHub as they are. The schematic figures are redrawn with `python notes/study/figures/make_figures.py`.

## References

International Brain Laboratory, Bonacchi, N., Chapuis, G. A., Churchland, A. K., DeWitt, E. E. J., Faulkner, M., Harris, K. D., et al. (2023). A modular architecture for organizing, processing and sharing neurophysiology data. _Nature Methods, 20_(3), 403–407. https://doi.org/10.1038/s41592-022-01742-6
