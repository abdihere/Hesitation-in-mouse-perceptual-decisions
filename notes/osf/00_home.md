# Hesitation in mouse perceptual decisions

**Status (December 2026):** phase 1 (behaviour) complete; phase 2 (neural) in preparation.

## The project

In the International Brain Laboratory (IBL) visual decision task, a head-fixed mouse reports on which side a grating appeared by turning a wheel (International Brain Laboratory et al., 2021). Before the choice is registered, the mouse may start late, turn back, or take a longer path than it needs. The project asks whether this hesitation carries information about decision uncertainty. Phase 1 uses behaviour alone. Phase 2 will ask how the same signals relate to neural activity, using the Neuropixels recordings made in the same sessions (International Brain Laboratory et al., 2025).

| Phase | Question | Data | Status |
|---|---|---|---|
| **1 · Behaviour** | Does hesitation predict errors, and does it shape the use of the previous outcome as uncertainty does? | trials and wheel traces of 463 sessions, 139 mice | complete; [overview and results](phase1/00_overview.md) |
| **2 · Neural** | How do these signals relate to neural activity in the same sessions? | Brain-Wide Map Neuropixels recordings | registration in preparation |

![Design of phase 1](figures/D1_design.png)

*Design of phase 1. Part A relates hesitation on a trial to the error on that trial. Part B relates the contrast and outcome of the previous trial, and the reward history before it, to repeating or changing the choice. Part C asks whether hesitation on the previous trial acts on the next choice as low contrast does.*

## Pages

**Phase 1 · Behaviour**

0. [Overview and main results](phase1/00_overview.md)
1. [Background](phase1/01_background.md)
2. [Questions and hypotheses](phase1/02_questions_and_hypotheses.md)
3. [Data](phase1/03_data.md)
4. [Measures](phase1/04_measures.md)
5. [Analysis](phase1/05_analysis.md)
6. [Results: Part A, hesitation and errors](phase1/06_results_part_a.md)
7. [Results: Parts B and C, outcome history](phase1/07_results_parts_b_c.md)
8. [Discussion](phase1/08_discussion.md)
9. [Existing data, deviations and limits](phase1/09_deviations_and_limits.md)
10. [Reproducibility](phase1/10_reproducibility.md)
11. [Glossary](phase1/11_glossary.md)

**Phase 2 · Neural**: pages will be added with the registration.

## Code and data

Code, derived results and these pages are in the GitHub repository. No IBL data are redistributed; the notebooks download them from the IBL public database and keep checksums of the derived files.

## References

International Brain Laboratory, Aguillon-Rodriguez, V., Angelaki, D., Bayer, H., Bonacchi, N., Carandini, M., et al. (2021). Standardized and reproducible measurement of decision-making in mice. _eLife, 10_, e63711. https://doi.org/10.7554/eLife.63711

International Brain Laboratory, Angelaki, D., Benson, B., Benson, J., Birman, D., Bonacchi, N., et al. (2025). A brain-wide map of neural activity during complex behaviour. _Nature, 645_(8079), 177–191. https://doi.org/10.1038/s41586-025-09235-0
