# Reproducibility

## Data source

| Dataset | What the study uses | Access |
|---|---|---|
| IBL public database (`openalyx.internationalbrainlab.org`) | `alf` trials and wheel objects of 221 sessions; subject records (sex) | public, through the ONE API with the public read-only account |
| Neuromatch IBL tutorial dataset (`sample_data/Neuromatch/data_stimOn.zip` on the IBL public S3 bucket) | the session list only (`sessions.pqt`), on the first run | public |

## Checksums

Notebook 01 writes `datasets/MANIFEST.sha256` with the SHA-256 of the trial table and of each per-session file. The files are written with fixed timestamps, so their hashes depend on content only. A rerun can be checked with:

```
sha256sum -c datasets/MANIFEST.sha256
```

The IBL database can release new revisions of a session's files; a checksum mismatch after a rerun means the downloaded data changed, and the run should not be compared with the earlier one without saying so.

## Software environment

`environment/requirements.txt` lists the packages and minimum versions. After the first full real run, the exact versions are frozen with `pip freeze > environment/requirements.lock.txt`, and notebook 01 records Python, NumPy, pandas and ONE versions in `results/data/environment.json`.

## How to reproduce

1. Install the requirements.
2. Run notebooks 03 and 04 in synthetic mode and check `synthetic_recovery.json` and `synthetic_recovery_04.json` in `results/analysis/synthetic/`.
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
| `results/` | outputs of the notebooks |
| `notes/osf/` | these pages |
| `datasets/` | checksum list only |
