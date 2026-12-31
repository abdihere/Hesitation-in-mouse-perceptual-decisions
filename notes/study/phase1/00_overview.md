# Phase 1 · Behaviour: overview and main results

Phase 1 asks whether movements that look like hesitation carry information about decision uncertainty in the IBL visual decision task (International Brain Laboratory et al., 2021). It uses the trial records and wheel traces of every session of the IBL Brain-Wide Map data release that the public database served: 463 sessions from 139 mice, 298,450 trials (International Brain Laboratory et al., 2025).

![Design of phase 1](../figures/D1_design.png)

*Figure O1. Design of phase 1 (see [Questions and hypotheses](02_questions_and_hypotheses.md)).*

## Three parts

| Part | Question | Main result |
|---|---|---|
| **A · Hesitation and errors** | Does a hesitation score built from latency, wheel reversals and excess path predict errors beyond contrast and the block prior, also in mice the model has not seen? | Yes. 1 SD more hesitation: OR 1.28 (95% CI 1.22–1.34) for an error. Prediction in held-out mice improved slightly: AUC 0.782 → 0.790 (difference +0.008, 95% CI +0.005 to +0.011). |
| **B · Outcome history** | How do the previous trial's outcome and contrast, the recent reward rate, the block and sex shape repeating (win-stay) and changing (lose-shift) the choice? | Mice stayed after wins (0.70) more often than they shifted after losses (0.42), but not once the current trial and each mouse's side bias were held constant (OR 0.95, 95% CI 0.89–1.01). A reward after a high-contrast trial was followed by less staying, the direction reported by Lak et al. (2020). A loss after a high-contrast trial was followed by less shifting. A high reward rate raised both staying after wins and shifting after losses. |
| **C · The link** | Does hesitation on the previous trial act on the next choice as low contrast does? | After losses, yes: more shifting. After wins, no: less staying, as after a high-contrast trial. |

![Hesitation score by outcome and error rate by score quintile](../../../results/analysis/real/figures_05/F1_score_by_outcome.png)

*Figure O2. Left: the hesitation score (a within-session rank) on correct and error trials. Right: error rate in within-session quintiles of the score, mean over mice with 95% intervals. Details in [Results: Part A](06_results_part_a.md).*

![Win-stay against lose-shift per mouse, and odds ratios of Parts B and C](../../../results/analysis/real/figures_05/F4_parts_b_c.png)

*Figure O3. Left: win-stay against lose-shift for each mouse. Right: odds ratios of the Part B and C tests with 95% mouse-clustered intervals. Details in [Results: Parts B and C](07_results_parts_b_c.md).*

## How the study was run

The analysis plan, the code and checks on simulated data were written before the real data were analysed; the plan was not formally registered. All numbers on these pages come from files written by the notebooks (`results/`); changes made after real data were seen are listed under [Existing data, deviations and limits](09_deviations_and_limits.md).

## References

International Brain Laboratory, Aguillon-Rodriguez, V., Angelaki, D., Bayer, H., Bonacchi, N., Carandini, M., et al. (2021). Standardized and reproducible measurement of decision-making in mice. _eLife, 10_, e63711. https://doi.org/10.7554/eLife.63711

International Brain Laboratory, Angelaki, D., Benson, B., Benson, J., Birman, D., Bonacchi, N., et al. (2025). A brain-wide map of neural activity during complex behaviour. _Nature, 645_(8079), 177–191. https://doi.org/10.1038/s41586-025-09235-0

Lak, A., Hueske, E., Hirokawa, J., Masset, P., Ott, T., Urai, A. E., Donner, T. H., Carandini, M., Tonegawa, S., Uchida, N., & Kepecs, A. (2020). Reinforcement biases subsequent perceptual decisions when confidence is low, a widespread behavioral phenomenon. _eLife, 9_, e49834. https://doi.org/10.7554/eLife.49834
