# Results: Parts B and C, outcome history

Real run of 13 December 2026. The numbers are copied from `results/analysis/real/facts_04.json`, `part_bc_table.csv` and `parts_b_c_summary.md` (notebooks 04 and 05); where this page and those files differ, the files are correct. Odds ratios (OR) are per 1 SD of the predictor, or per unit of the 0/1 partner for interactions, with 95 % mouse-clustered intervals. "Reliable" means that the interval excludes 1 and the Holm-corrected p-value is below 0.05 ([Analysis](05_analysis.md)).

![Win-stay against lose-shift per mouse, and odds ratios of Parts B and C](../../../results/analysis/real/figures_05/F4_parts_b_c.png)

*Figure B1. Left: win-stay against lose-shift for each of the 139 mice; the dashed line is equality. Right: odds ratios of the Part B and C tests with 95 % mouse-clustered intervals.*

## Part B · Outcome history

**Analysis set.** 296,055 pairs of consecutive go trials from 463 sessions and 139 mice: 243,728 after wins and 52,327 after losses. No mouse × side group was dropped for lack of outcome variation in any Part B model.

**B1 (descriptive).** Across 139 mice, win-stay averaged 0.698 and lose-shift 0.424. WS exceeded LS: paired t(138) = 40.31, p < 0.001; Wilcoxon p < 0.001; d_z = 3.42. This matches the expected direction (Kalhan et al., 2026). WS − LS equals P(stay | win) + P(stay | loss) − 1, so it is positive whenever mice stay more often than not on average. The adjusted model compares staying after wins with staying after losses, holding the current stimulus, current prior and each mouse's side bias constant; it found no reliable difference: OR 0.947, 95 % CI 0.891–1.006, p = 0.079.

| Test | Term | OR | 95 % CI | Holm p | Expected ([Questions](02_questions_and_hypotheses.md)) | Result |
|---|---|---|---|---|---|---|
| B2 | previous contrast → staying after a win | 0.906 | 0.892–0.919 | < 0.001 | more WS (Kalhan) or less WS (Lak) | less WS: the direction of Lak et al. (2020) |
| B3 | previous contrast → shifting after a loss | 0.672 | 0.635–0.711 | < 0.001 | less LS after certain losses | as expected |
| B4 | reward history → staying after a win | 1.112 | 1.090–1.135 | < 0.001 | more WS | as expected |
| B4 | reward history → shifting after a loss | 1.231 | 1.186–1.277 | < 0.001 | less LS | opposite: more LS |
| B5 | block × previous contrast, after wins | 1.009 | 0.974–1.045 | 1.000 | stronger in biased blocks | not reliable |
| B5 | block × previous contrast, after losses | 1.153 | 0.988–1.345 | 0.280 | stronger in biased blocks | not reliable |
| B6 | block × reward history, after wins | 1.187 | 1.140–1.236 | < 0.001 | stronger in the unbiased block | opposite: stronger in biased blocks |
| B6 | block × reward history, after losses | 1.160 | 1.082–1.244 | < 0.001 | stronger in the unbiased block | opposite: stronger in biased blocks |
| B7 | sex × previous contrast, after wins (94 male, 45 female mice) | 1.001 | 0.966–1.037 | 1.000 | none given | not reliable |
| B7 | sex × reward history, after losses | 1.042 | 0.967–1.124 | 0.846 | none given | not reliable |

In the B4 models the previous-contrast effects were OR 0.907 (wins) and 0.687 (losses). Previous contrast and reward history were nearly uncorrelated (r = −0.03 after wins, −0.06 after losses). The unbiased block occurs only at the start of each session, so B5 and B6 compare early with later parts of the session as well as unbiased with biased blocks.

**Sensitivity.** Neither the previous-contrast effects nor the reward-history effects depend on these analysis choices.

| Model | Change | OR | 95 % CI |
|---|---|---|---|
| SB-a, B2 | previous contrast → staying after a win; mouse intercepts only, no current-trial controls | 0.933 | 0.923–0.943 |
| SB-a, B3 | previous contrast → shifting after a loss; same | 0.784 | 0.752–0.817 |
| SB-b, B4 | reward history → staying after a win, learning rate 0.1 | 1.103 | 1.076–1.131 |
| SB-b, B4 | reward history → shifting after a loss, learning rate 0.1 | 1.292 | 1.236–1.350 |
| SB-b, B4 | reward history → staying after a win, learning rate 0.5 | 1.101 | 1.081–1.121 |
| SB-b, B4 | reward history → shifting after a loss, learning rate 0.5 | 1.194 | 1.155–1.234 |

Without the current-trial controls the B2 and B3 effects keep their direction and are somewhat weaker (adjusted: 0.906 and 0.672). The reward-history effects keep their direction at both learning rates.

## Part C · Hesitation and the next choice

**Analysis set.** 212,836 pairs whose previous trial has a hesitation score: 181,678 after wins and 31,158 after losses. In the models after losses, 10 pairs in mouse × side groups without outcome variation were dropped (31,148 analysed); none were dropped after wins.

| Test | OR of previous hesitation | 95 % CI | Holm p | OR of previous contrast, same model | Signs opposite, as the confidence account predicts? |
|---|---|---|---|---|---|
| C1 after wins (staying) | 0.817 | 0.795–0.839 | < 0.001 | 0.853 (0.838–0.869) | no |
| C1 after losses (shifting) | 1.071 | 1.035–1.109 | < 0.001 | 0.596 (0.541–0.657) | yes |

After a loss, a hesitant previous trial was followed by more shifting, as a low-contrast previous trial is; this matches the prediction. After a win, a hesitant previous trial was followed by less staying, as a high-contrast previous trial is; this is opposite to the prediction.

**C-components.** The three component ranks of the previous trial entered together, in place of the score:

| Previous-trial component | After wins (staying): OR | 95 % CI | After losses (shifting): OR | 95 % CI |
|---|---|---|---|---|
| latency rank | 0.898 | 0.876–0.920 | 1.018 | 0.984–1.053 |
| reversal rank | 0.964 | 0.931–0.997 | 1.014 | 0.955–1.076 |
| excess-path rank | 0.871 | 0.841–0.901 | 1.065 | 1.001–1.134 |
| joint Wald test | χ²(3) = 270.7, p < 0.001 | | χ²(3) = 23.8, p < 0.001 | |

After wins, all three components point the same way as the score, with latency and excess path carrying most of it. After losses only excess path has an interval excluding 1, and only just.

Interpretation is in the [Discussion](08_discussion.md).

## References

Kalhan, S., Magnard, R., Zhang, Z., Cheng, Y., & Janak, P. H. (2026). Uncertainty and reward histories have distinct effects on decisions after wins and losses. _Scientific Reports, 16_, 6795. https://doi.org/10.1038/s41598-026-37554-3

Lak, A., Hueske, E., Hirokawa, J., Masset, P., Ott, T., Urai, A. E., Donner, T. H., Carandini, M., Tonegawa, S., Uchida, N., & Kepecs, A. (2020). Reinforcement biases subsequent perceptual decisions when confidence is low, a widespread behavioral phenomenon. _eLife, 9_, e49834. https://doi.org/10.7554/eLife.49834
