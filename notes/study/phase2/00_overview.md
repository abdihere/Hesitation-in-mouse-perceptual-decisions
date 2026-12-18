# Phase 2 · Neural: overview of the registration

**Status:** registration draft (December 2026). No spike, cluster, channel, histology or video data of these sessions have been downloaded or viewed ([Data](03_data.md)). The plan is registered after the analysis code has passed its checks on simulated data and before the first neural data are loaded ([Work plan](07_work_plan.md)).

Phase 1 found that movements that look like hesitation predict errors beyond the task variables, and that the previous trial's contrast, outcome and hesitation shape the next choice ([Phase 1 overview](../phase1/00_overview.md)). Phase 2 asks whether the same signals are present in neural activity, using the Neuropixels recordings made in the same 463 sessions of the IBL Brain-Wide Map (International Brain Laboratory et al., 2025).

## Questions

| | Question | Window | Primary test |
|---|---|---|---|
| **N1 · Hesitation before movement** | Does activity in the 100 ms before the first wheel movement predict how hesitant that movement will be, beyond contrast, stimulus side, choice, block prior and latency? | [−100, 0] ms from first movement | decoding of the wheel-hesitation rank |
| **N2 · Error-predictive signal** | Before the movement, does activity carry information about whether the choice will be correct, in a form that does not depend on the stimulus side or on which choice is made? | [−100, 0] ms from first movement | cross-condition decoding of the outcome |
| **N3 · Outcome history** | Before the next stimulus, does activity carry a side-independent signal of whether the mouse will repeat its choice, and the contrast of the previous trial, after wins and after losses? | [−600, −100] ms from the next stimulus onset | cross-condition decoding of stay/shift; decoding of previous contrast |

Every question is tested in six a priori regions (MOs, ACAd, PL, ORB, CP, MRN) as confirmatory tests, and in every other Brain-Wide Map region as exploratory tests. Population decoding is primary; single-neuron encoding models are secondary.

![Spike-count windows and the cross-condition decoding design](../figures/P2_windows_and_design.png)

*Figure P1. (a) The spike-count windows. (b, c) Cross-condition decoding: a decoder of the outcome trained on stimulus-left trials is tested on stimulus-right trials. A signal that marks errors whatever the side generalises (b). A decoder that only reads out the choice scores below chance on the other side, because there the same choice is correct where it was an error before (c).*

## Why the designs look like this

Three confounds shape every test:

- **Movement.** Movement is encoded across the whole brain (Musall et al., 2019; Stringer et al., 2019; International Brain Laboratory et al., 2025), and hesitation is defined by movement. N1 and N2 therefore use the 100 ms before the wheel starts to move, and video-derived movement is controlled in a sensitivity analysis.
- **Stimulus and choice.** Whether a choice is correct is fixed by the stimulus side and the choice, both of which are encoded in many regions (International Brain Laboratory et al., 2025). N2 and N3a use cross-condition generalisation (Bernardi et al., 2020), so that a decoder can succeed only with information that does not depend on side or choice.
- **Slow drifts.** Neural activity and behaviour both drift within a session, which produces spurious correlations (Harris, 2020). Every test is compared with a null distribution from imposter sessions: the behavioural sequences of other sessions decoded from the same neural data, as the Brain-Wide Map did for wheel movements.

## Pages

1. [Background](01_background.md)
2. [Questions and hypotheses](02_questions_and_hypotheses.md)
3. [Data and prior knowledge](03_data.md)
4. [Measures](04_measures.md)
5. [Analysis](05_analysis.md)
6. [Contingencies and deviations](06_contingencies.md)
7. [Work plan](07_work_plan.md)

The text for the OSF Secondary Data Preregistration form (submitted through OSF Registries; no OSF project is needed) is in `notes/study/registration/phase2_osf_form.md`.

## References

Bernardi, S., Benna, M. K., Rigotti, M., Munuera, J., Fusi, S., & Salzman, C. D. (2020). The geometry of abstraction in the hippocampus and prefrontal cortex. _Cell, 183_(4), 954–967.e21. https://doi.org/10.1016/j.cell.2020.09.031

Harris, K. D. (2020). _Nonsense correlations in neuroscience_ [Preprint]. bioRxiv. https://doi.org/10.1101/2020.11.29.402719

International Brain Laboratory, Angelaki, D., Benson, B., Benson, J., Birman, D., Bonacchi, N., et al. (2025). A brain-wide map of neural activity during complex behaviour. _Nature, 645_(8079), 177–191. https://doi.org/10.1038/s41586-025-09235-0

Musall, S., Kaufman, M. T., Juavinett, A. L., Gluf, S., & Churchland, A. K. (2019). Single-trial neural dynamics are dominated by richly varied movements. _Nature Neuroscience, 22_(10), 1677–1686. https://doi.org/10.1038/s41593-019-0502-4

Stringer, C., Pachitariu, M., Steinmetz, N., Reddy, C. B., Carandini, M., & Harris, K. D. (2019). Spontaneous behaviors drive multidimensional, brainwide activity. _Science, 364_(6437), eaav7893. https://doi.org/10.1126/science.aav7893
