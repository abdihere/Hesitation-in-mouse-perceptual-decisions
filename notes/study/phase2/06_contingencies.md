# Contingencies and deviations

## Rules for problems during the run

| Situation | Rule |
|---|---|
| A session's spike sorting or histology alignment cannot be loaded | the session is left out of phase 2 and listed with the reason |
| An a priori region does not meet the inclusion criteria ([Data](03_data.md)), or a test in it has fewer than 2 sessions meeting the test's minimum ([Analysis](05_analysis.md)) | the test is not run in that region; the Holm correction is applied over the regions that are tested; the region is reported as not tested |
| Fewer than M imposter sessions are eligible for a session | all eligible imposters are used if there are at least 50; otherwise the session is left out of that test |
| A positive control fails (P1 in VISp or P2, Fisher p ≥ 0.05) | no hypothesis test is run; the loading and alignment are checked; the cause and the fix are recorded below before the analysis continues |
| A decoder does not converge | the iteration limit is raised tenfold; if it still does not converge, the session is left out of that test and counted |
| The released spike sorting changes during the analysis | the revision used for each insertion is recorded; the analysis is not rerun on a newer revision unless an error in the used one is published, which would be recorded below |
| A data check of phase 1 fails when rerun | phase 1 rules apply ([Phase 1 contingencies](../phase1/09_deviations_and_limits.md)) |
| Video quality control fails in a session | the session is left out of sensitivity analysis SN-b only |
| `stimOff_times` is missing for a session | the session is left out of N3 and listed |
| GRN does not meet the inclusion criteria | positive control P2 is run in MRN |

## Deviations from the registered plan

| Date | Change | Reason |
|---|---|---|
| — | none so far | — |

Every change after registration is added here with its date and reason, and whether it was made before or after the corresponding results were seen.

## Known limits

- Decoding shows that information is present, not that a region uses it.
- Activity before the wheel moves can still reflect other movements; SN-b controls video-measured movement only where the video passes quality control.
- Units are assigned to regions through histology alignment; targeting and alignment errors move some units to neighbouring regions (International Brain Laboratory et al., 2025).
- Probe coverage differs between regions, so the power to find a signal differs too; a region without a significant result is not evidence of absence.
- Fisher's method treats sessions as independent, but several sessions come from the same mouse.

## References

International Brain Laboratory, Banga, K., Benson, J., Bhagat, J., Biderman, D., Birman, D., et al. (2025). Reproducibility of in vivo electrophysiological measurements in mice. _eLife, 13_, RP100840. https://doi.org/10.7554/eLife.100840
