# Background

## What phase 1 found

In 463 sessions from 139 mice, a hesitation score built from latency, wheel reversals and excess path predicted errors beyond contrast and the block prior, also in held-out mice; excess path carried most of the association. The previous trial's contrast and the recent reward rate changed how often mice repeated a choice after wins and losses. Hesitation on the previous trial changed the next choice too: after losses as low contrast does, after wins as high contrast does ([Phase 1 results](../phase1/00_overview.md)). These are behavioural findings. Phase 2 asks where in the brain the same information is present.

## The Brain-Wide Map

The same sessions were recorded with Neuropixels probes, covering 279 brain areas, with 75,708 well-isolated neurons after quality control (International Brain Laboratory et al., 2025a). In these data, the visual stimulus is decodable transiently in visual areas, the choice in the 100 ms before the first wheel movement in many regions, with the strongest effects in hindbrain, thalamic and midbrain regions, and wheel speed in a wealth of areas (International Brain Laboratory et al., 2025a). The block prior is decodable from activity before stimulus onset in 20–30% of regions, from sensory to high-level cortical areas (Findling et al., 2025). Recordings and single-unit metrics were reproducible across laboratories, although electrode targeting varied (International Brain Laboratory et al., 2025b).

## Movement is everywhere

Uninstructed and instructed movements dominate cortex-wide activity (Musall et al., 2019), spontaneous behaviours drive activity across the brain (Stringer et al., 2019), and choice- and action-related activity is distributed across the mouse brain (Steinmetz et al., 2019). Hesitation is defined by movement, so its neural correlates during the movement would mostly be movement correlates. Phase 2 therefore looks for hesitation-related activity *before* the wheel moves.

## Hesitation, vacillation and confidence in neural activity

In monkey premotor and motor cortex, single-trial decoding revealed moments of vacillation, changes of mind and indecision that matched hesitant behaviour (Kaufman et al., 2015). In rats, orbitofrontal neurons encode decision confidence (Kepecs et al., 2008), and do so irrespective of the sensory modality and in a way that predicts confidence-guided behaviour (Masset et al., 2020). A statistical definition of confidence implies characteristic patterns: for example, as evidence gets stronger, confidence rises on correct trials and falls on errors (Hangya et al., 2016). Medial prefrontal and dopaminergic activity in mice reflects a combination of sensory confidence and learned value that shapes learning from outcomes (Lak et al., 2020).

## History signals

Posterior parietal cortex represents the history of past stimuli and mediates its effect on behaviour (Akrami et al., 2018). In the IBL task, information about the block prior is present across the brain before stimulus onset (Findling et al., 2025). Whether activity before the next stimulus carries the previous trial's difficulty, or a signal of repeating versus switching independent of side, has not been tested in these data.

## Why these regions

| Region (Beryl acronym) | Reason |
|---|---|
| **MOs**, secondary motor cortex | preparation and selection of the wheel movement; motor-cortex activity reveals vacillation (Kaufman et al., 2015) and choice signals are widespread in motor areas (Steinmetz et al., 2019) |
| **ACAd**, dorsal anterior cingulate | the dorsal anterior cingulate represents the block prior (Findling et al., 2025); frontal areas such as the anterior cingulate represent task variables in an abstract, generalisable format (Bernardi et al., 2020) |
| **PL**, prelimbic (medial prefrontal) | medial prefrontal activity combines sensory confidence and value and shapes learning from outcomes (Lak et al., 2020) |
| **ORB**, orbitofrontal (ORBl, ORBm, ORBvl together) | orbitofrontal neurons encode decision confidence (Kepecs et al., 2008; Masset et al., 2020); the ventrolateral orbitofrontal cortex represents the prior (Findling et al., 2025) |
| **CP**, caudoputamen | the dorsal striatum receives dopaminergic teaching signals that are scaled by confidence (Lak et al., 2020) |
| **MRN**, midbrain reticular nucleus | among the regions with the strongest choice signal before the first wheel movement (International Brain Laboratory et al., 2025a) |

## References

Akrami, A., Kopec, C. D., Diamond, M. E., & Brody, C. D. (2018). Posterior parietal cortex represents sensory history and mediates its effects on behaviour. _Nature, 554_(7692), 368–372. https://doi.org/10.1038/nature25510

Bernardi, S., Benna, M. K., Rigotti, M., Munuera, J., Fusi, S., & Salzman, C. D. (2020). The geometry of abstraction in the hippocampus and prefrontal cortex. _Cell, 183_(4), 954–967.e21. https://doi.org/10.1016/j.cell.2020.09.031

Findling, C., Hubert, F., International Brain Laboratory, Acerbi, L., Benson, B., Benson, J., et al. (2025). Brain-wide representations of prior information in mouse decision-making. _Nature, 645_(8079), 192–200. https://doi.org/10.1038/s41586-025-09226-1

Hangya, B., Sanders, J. I., & Kepecs, A. (2016). A mathematical framework for statistical decision confidence. _Neural Computation, 28_(9), 1840–1858. https://doi.org/10.1162/NECO_a_00864

International Brain Laboratory, Angelaki, D., Benson, B., Benson, J., Birman, D., Bonacchi, N., et al. (2025a). A brain-wide map of neural activity during complex behaviour. _Nature, 645_(8079), 177–191. https://doi.org/10.1038/s41586-025-09235-0

International Brain Laboratory, Banga, K., Benson, J., Bhagat, J., Biderman, D., Birman, D., et al. (2025b). Reproducibility of in vivo electrophysiological measurements in mice. _eLife, 13_, RP100840. https://doi.org/10.7554/eLife.100840

Kaufman, M. T., Churchland, M. M., Ryu, S. I., & Shenoy, K. V. (2015). Vacillation, indecision and hesitation in moment-by-moment decoding of monkey motor cortex. _eLife, 4_, e04677. https://doi.org/10.7554/eLife.04677

Kepecs, A., Uchida, N., Zariwala, H. A., & Mainen, Z. F. (2008). Neural correlates, computation and behavioural impact of decision confidence. _Nature, 455_(7210), 227–231. https://doi.org/10.1038/nature07200

Lak, A., Okun, M., Moss, M. M., Gurnani, H., Farrell, K., Wells, M. J., Reddy, C. B., Kepecs, A., Harris, K. D., & Carandini, M. (2020). Dopaminergic and prefrontal basis of learning from sensory confidence and reward value. _Neuron, 105_(4), 700–711.e6. https://doi.org/10.1016/j.neuron.2019.11.018

Masset, P., Ott, T., Lak, A., Hirokawa, J., & Kepecs, A. (2020). Behavior- and modality-general representation of confidence in orbitofrontal cortex. _Cell, 182_(1), 112–126.e18. https://doi.org/10.1016/j.cell.2020.05.022

Musall, S., Kaufman, M. T., Juavinett, A. L., Gluf, S., & Churchland, A. K. (2019). Single-trial neural dynamics are dominated by richly varied movements. _Nature Neuroscience, 22_(10), 1677–1686. https://doi.org/10.1038/s41593-019-0502-4

Steinmetz, N. A., Zatka-Haas, P., Carandini, M., & Harris, K. D. (2019). Distributed coding of choice, action and engagement across the mouse brain. _Nature, 576_(7786), 266–273. https://doi.org/10.1038/s41586-019-1787-x

Stringer, C., Pachitariu, M., Steinmetz, N., Reddy, C. B., Carandini, M., & Harris, K. D. (2019). Spontaneous behaviors drive multidimensional, brainwide activity. _Science, 364_(6437), eaav7893. https://doi.org/10.1126/science.aav7893
