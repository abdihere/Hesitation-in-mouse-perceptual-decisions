# Reproducibility

## Data source

| Dataset | What the study uses | Access |
|---|---|---|
| IBL public database (`openalyx.internationalbrainlab.org`) | `alf` trials and wheel objects of 221 sessions | public, through the ONE API with the public read-only account |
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
2. Run notebook 03 in synthetic mode and check `results/analysis/synthetic/synthetic_recovery.json`.
3. Run notebooks 01 and 02 (internet access needed for 01).
4. Set `MODE = "real"` in notebooks 03 and 04 and run them.

## Repository layout

| Path | Contents |
|---|---|
| `notebooks/01_data.ipynb` | session list, trial and wheel extraction, data checks |
| `notebooks/02_hesitation_features.ipynb` | trial-level hesitation features |
| `notebooks/03_analysis.ipynb` | primary model, mouse-held-out prediction, sensitivity analyses |
| `notebooks/04_results.ipynb` | figures and the abstract's numbers |
| `results/` | outputs of the notebooks |
| `notes/osf/` | these pages |
| `datasets/` | checksum list only |
