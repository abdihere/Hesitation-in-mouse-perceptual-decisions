# Data and prior knowledge

## Dataset

The IBL Brain-Wide Map data release (ONE tag `Brainwidemap`; International Brain Laboratory, 2023; International Brain Laboratory et al., 2025), read from the IBL public database with the ONE API (International Brain Laboratory et al., 2023). The data are public; a free account is needed.

| Data | Objects | Used for |
|---|---|---|
| Trials and wheel | `alf/_ibl_trials.*`, `alf/_ibl_wheel.*` | all behavioural variables, as in phase 1 |
| Spike sorting | `spikes.times`, `spikes.clusters`, `clusters.metrics` of each probe insertion | spike counts per unit and window; unit quality |
| Unit locations | channel locations after histology alignment, mapped to the Allen Common Coordinate Framework | brain region of each unit |
| Video (sensitivity analysis only) | video-derived motion energy and paw tracking | movement control before the first wheel movement |

## Sample

**Sessions.** The 463 sessions of phase 1 ([Phase 1 data](../phase1/03_data.md)): every session of the release index that the public database served, from 139 mice. All probe insertions of these sessions in the release are used.

**Units.** Units that pass the IBL single-unit quality control used by the Brain-Wide Map (metric `label` = 1: amplitude above 50 μV, noise cut-off below 20, and the refractory-period test; Findling et al., 2025; International Brain Laboratory et al., 2025). Spike sorting is taken as released; the revision used is recorded per insertion.

**Regions.** Each unit is assigned to a region of the Beryl parcellation, the 308-region grouping of the Allen atlas defined for the Brain-Wide Map (International Brain Laboratory, n.d.). ORB is the union of ORBl, ORBm and ORBvl; every other a priori region is one Beryl region. Units in both hemispheres are pooled within a region.

**Inclusion of a region in a session:** at least 5 units in that session. **Inclusion of a region:** at least 2 included sessions and at least 20 units in total. These are the Brain-Wide Map's criteria (International Brain Laboratory et al., 2025). Probes in the same session recording from the same region are pooled.

**Trials.** As in phase 1. N1 and N2 use the Part A trial set: go trials with valid feedback, latency 0.05–2 s, a defined block prior and stimulus side, and wheel features. N3 uses the Part B pairs of consecutive go trials. Additional minimums per test are listed under [Analysis](05_analysis.md).

**Expected size.** Up to 463 sessions and their insertions. The Brain-Wide Map reports 75,708 units passing quality control across 459 sessions and 201 regions meeting its criteria (International Brain Laboratory et al., 2025). The exact numbers of sessions and units per region are known only once the cluster tables are loaded ([Work plan](07_work_plan.md), step 4) and are reported before any test is run.

## Prior access and knowledge

**What has been accessed.** For phase 1, the trials and wheel objects of these 463 sessions, the subject records (sex) and the release's index tables (lists of datasets and sessions) were downloaded and analysed ([Phase 1 results](../phase1/00_overview.md)). The behavioural results, including the relation of hesitation to errors and to the next choice, are known.

**What has not been accessed.** No spike times, spike-sorting output, cluster metrics, channel locations, histology or video data of any session had been downloaded or viewed when this plan was written, and none will be before it is registered.

**Published results from the same data.** The Brain-Wide Map paper reports where stimulus, choice, feedback and wheel movement are encoded (International Brain Laboratory et al., 2025), and a companion paper where the block prior is encoded (Findling et al., 2025). Their results were known when this plan was written. Neither analyses hesitation, cross-condition outcome signals, stay/shift signals or the previous trial's contrast. These published results inform the choice of regions, windows and positive controls.

## References

Findling, C., Hubert, F., International Brain Laboratory, Acerbi, L., Benson, B., Benson, J., et al. (2025). Brain-wide representations of prior information in mouse decision-making. _Nature, 645_(8079), 192–200. https://doi.org/10.1038/s41586-025-09226-1

International Brain Laboratory. (n.d.). _iblatlas.regions: Brain region mappings_ [Software documentation]. Retrieved December 13, 2026, from https://int-brain-lab.github.io/iblenv/_autosummary/ibllib.atlas.regions.html

International Brain Laboratory. (2023). _Data release – Brainwide map – Q4 2022_ [Technical paper, version 6]. figshare. https://figshare.com/articles/preprint/Data_release_-_Brainwide_map_-_Q4_2022/21400815

International Brain Laboratory, Angelaki, D., Benson, B., Benson, J., Birman, D., Bonacchi, N., et al. (2025). A brain-wide map of neural activity during complex behaviour. _Nature, 645_(8079), 177–191. https://doi.org/10.1038/s41586-025-09235-0

International Brain Laboratory, Bonacchi, N., Chapuis, G. A., Churchland, A. K., DeWitt, E. E. J., Faulkner, M., Harris, K. D., et al. (2023). A modular architecture for organizing, processing and sharing neurophysiology data. _Nature Methods, 20_(3), 403–407. https://doi.org/10.1038/s41592-022-01742-6
