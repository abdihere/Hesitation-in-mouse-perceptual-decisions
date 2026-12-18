# Work plan

The order matters: the plan is registered after the code works on simulated data and before any neural data of these sessions are loaded.

| Step | What | Output | Neural data touched? |
|---|---|---|---|
| 1 | Write notebooks 06–09 (below), each with a synthetic mode | code | no |
| 2 | Run notebooks 07 and 08 in synthetic mode: false-positive, cross-condition and recovery checks, power curves ([Analysis](05_analysis.md)) | `results/analysis/synthetic/phase2/` | no |
| 3 | Freeze: commit, tag `phase2-registration`, publish a GitHub release, note the full commit hash, submit the OSF Secondary Data Preregistration through OSF Registries (`notes/study/registration/phase2_osf_form.md`) with links to the tag and the hash | registration | no |
| 4 | Notebook 06 in real mode: load cluster tables, unit quality and locations; spike counts in the windows; data checks; numbers of sessions and units per region | `results/neural/` | yes, first access |
| 5 | Positive controls P1, P2 (notebook 07) | facts file | yes |
| 6 | Primary, secondary and sensitivity tests, once (notebooks 07, 08) | facts files | yes |
| 7 | Figures, reported numbers and result pages (notebook 09); deviations recorded | `notes/study/phase2/` results and discussion pages | — |

## Notebooks

| Notebook | Contents |
|---|---|
| `06_neural_data.ipynb` | probe insertions of the 463 sessions; units passing quality control with their Beryl regions; region-session and region inclusion; spike counts per unit, trial and window, saved per session; data checks: spikes within the recording, trial events within the recording, unit counts per region, firing aligned to feedback as an alignment check, wheel movement in the ITI window |
| `07_decoding.ipynb` | positive controls; N1, N2, N3a, N3b, N2b, N3c; imposter nulls; Fisher combination; Holm and Benjamini–Hochberg; sensitivity analyses; synthetic mode with recovery checks |
| `08_encoding.ipynb` | N1-enc, N2-enc, N3-enc; synthetic mode |
| `09_neural_results.ipynb` | brain maps, region summaries, figures and the reported numbers, written from the facts files |

## Data volume and computing

Spike times are needed only to count spikes in the windows. Notebook 06 loads one insertion at a time, writes the counts (a few megabytes per session) to `datasets/derived/neural/`, records checksums in `datasets/MANIFEST.sha256`, and can delete the downloaded spike files afterwards.

The imposter nulls dominate the computing time: each region-session needs M + 1 decoding runs. With ridge and logistic decoders on up to a few hundred trials, the a priori tests are expected to take hours on a laptop and the brain-wide tests about a day; notebook 07 runs regions in parallel and saves progress per region so that it can be resumed. The estimate is checked on the simulated data in step 2.

## Registration

- Template: OSF Secondary Data Preregistration (based on van den Akker et al., 2021). The answers are in `notes/study/registration/phase2_osf_form.md`; they point to these pages at the tag `phase2-registration`.
- Where: the registration is created directly in OSF Registries (no OSF project is needed). The pages stay in this repository; the tag `phase2-registration` and its full commit hash are cited in the registration. The tag is never moved and the history is never force-pushed after the registration.

## References

van den Akker, O. R., Weston, S., Campbell, L., Chopik, B., Damian, R., Davis-Kean, P., Hall, A., Kosie, J., Kruse, E., Olsen, J., Ritchie, S., Valentine, K. D., van 't Veer, A., & Bakker, M. (2021). Preregistration of secondary data analysis: A template and tutorial. _Meta-Psychology, 5_, 2625. https://doi.org/10.15626/MP.2020.2625
