# Work plan

The order matters: the plan is registered after the code works on simulated data and before any neural data of these sessions are loaded.

| Step | What | Output | Neural data touched? |
|---|---|---|---|
| 1 | Write notebooks 06–09 (below) and `phase2_lib.py`, each notebook with a synthetic mode | code | no |
| 2 | Run notebooks 06, 07, 08 and 09 in synthetic mode, in that order, with the phase 1 tables on disk: simulated session files; false-positive, cross-condition and recovery checks, power curves ([Analysis](05_analysis.md)); the pipeline on the simulated files; figures. Commit the results | `results/analysis/synthetic/phase2/` | no |
| 3 | Freeze: commit, tag `phase2-registration`, publish a GitHub release, note the full commit hash, submit the OSF Secondary Data Preregistration through OSF Registries (`notes/study/registration/phase2_osf_form.md`) with links to the tag and the hash | registration | no |
| 4 | Notebook 06 in real mode: load cluster tables, unit quality and locations; spike counts in the windows; data checks; numbers of sessions and units per region | `results/neural/` | yes, first access |
| 5 | Positive controls P1, P2 (notebook 07) | facts file | yes |
| 6 | Primary, secondary and sensitivity tests, once (notebooks 07, 08) | facts files | yes |
| 7 | Figures, reported numbers and result pages (notebook 09); deviations recorded | `notes/study/phase2/` results and discussion pages | — |

## Notebooks

| Notebook | Contents |
|---|---|
| `phase2_lib.py` | the code shared by notebooks 06–09: trial sets, tests, preprocessing, decoders, imposter nulls, corrections, encoding models, simulation |
| `06_neural_data.ipynb` | synthetic mode: simulated session files on the real behaviour, with planted signals in known regions. Real mode (stops unless the registration link is set): probe insertions of the 463 sessions; units passing quality control with their Beryl regions; spike counts per unit and trial in 50 ms bins around the first movement and stimulus onset, saved per session with `stimOff_times` and the video features of SN-b; region-session and region inclusion; data checks: one row per trial, stimulus onsets agree with phase 1, unit counts per region, activity change after stimulus onset, wheel movement in the ITI window |
| `07_decoding.ipynb` | decoders checked against scikit-learn; synthetic mode: false-positive, cross-condition and recovery checks and power curves; positive controls; N1, N2, N3a, N3b, N2b, N3c; imposter nulls; Fisher combination; Holm and Benjamini–Hochberg; sensitivity analyses; time-resolved decoding; in synthetic mode, a comparison of the results with the planted signals |
| `08_encoding.ipynb` | N1-enc, N2-enc, N3-enc; synthetic mode with false-positive and recovery checks |
| `09_neural_results.ipynb` | validation and power figures; positive controls; a priori and brain-wide results, Swanson flatmaps, time courses, sensitivity and encoding tables; `phase2_summary.md`, all written from the facts files |

## Data volume and computing

Spike times are needed only to count spikes in the windows. Notebook 06 loads one insertion at a time, writes the binned counts (a few megabytes per session) to `datasets/derived/neural/`, records checksums in `datasets/MANIFEST_neural.sha256`, and deletes the downloaded spike files afterwards.

The imposter nulls dominate the computing time: each region-session needs M + 1 decoding runs. The decoders fit the real target and all imposter targets at once, which makes this affordable: on two CPU cores, a cross-condition test of one region-session with 20 units and M = 200 takes a few seconds, a ridge test a fraction of a second. Notebook 07 runs sessions in parallel and, in real mode, keeps each finished run in `results/analysis/real/phase2/partial/`, so that it can be resumed. The synthetic run of step 2 (notebooks 06–09 with the default sizes) takes three to four hours on two cores and about an hour on eight.

## Registration

- Template: OSF Secondary Data Preregistration (based on van den Akker et al., 2021). The answers are in `notes/study/registration/phase2_osf_form.md`; they point to these pages at the tag `phase2-registration`.
- Where: the registration is created in OSF Registries, without an OSF project. The pages stay in this repository; the tag `phase2-registration` and its full commit hash are cited in the registration. The tag is never moved and the history is never force-pushed after the registration.

## References

van den Akker, O. R., Weston, S., Campbell, L., Chopik, B., Damian, R., Davis-Kean, P., Hall, A., Kosie, J., Kruse, E., Olsen, J., Ritchie, S., Valentine, K. D., van 't Veer, A., & Bakker, M. (2021). Preregistration of secondary data analysis: A template and tutorial. _Meta-Psychology, 5_, 2625. https://doi.org/10.15626/MP.2020.2625
