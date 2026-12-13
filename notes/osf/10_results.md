# Results of phase 1

Real run of 13 December 2026. The numbers below are copied from the files the notebooks write: `results/data/` (notebook 01), `results/features/` (notebook 02), and `facts_03.json`, `facts_04.json`, `forest_table.csv`, `part_bc_table.csv`, `abstract_numbers.md` and `parts_b_c_summary.md` in `results/analysis/real/` (notebooks 03–05). Where this page and those files differ, the files are correct. Changes made to the code after real data were seen are listed under *Contingencies, existing data and deviations*.

Odds ratios (OR) are per 1 SD of the predictor and come with 95 % mouse-clustered intervals. "Reliable" means that the interval excludes 1 and, for B2–B7 and C1, that the Holm-corrected p-value is below 0.05.

## Sample and checks

| | |
|---|---|
| Sessions in the release index | 480 (143 mice) |
| Sessions extracted | 463 (139 mice: 94 male, 45 female); the 17 missing sessions were not served by the public database |
| Trials | 298,450, of which 297,285 go trials and 1,165 no-go trials |
| Error rate, go trials | 17.77 % |

Every critical data check passed. There were no duplicate trials and the stimulus side was defined on every trial. Feedback agreed with choice and stimulus side on 100 % of go trials. In all 463 sessions the wheel turned the way the choice says, with the same sign everywhere. Median latency was 0.192 s at 0 % contrast and 0.131 s at 100 %.

## Hesitation features (notebook 02)

Of the go trials, 71.8 % had a latency of 0.05–2 s (the primary window). The rest had movement before stimulus onset (12.0 %), latency below 0.05 s (5.8 %), latency above 2 s (9.5 %), or no first-movement time (1.0 %). In the primary window the median latency was 0.16 s. Most trials had no wheel reversal and no excess path (both medians 0). All three features rose as contrast fell (Spearman correlation with contrast: latency −0.20, reversals −0.17, excess path −0.17). The share of trials with at least one reversal fell from 39 % at 0 % contrast to 18 % at 100 %; the share with any excess path fell from 33 % to 13 %.

## Part A · Hesitation and errors

**Analysis set.** 213,361 trials from 463 sessions and 139 mice; error rate 14.67 %. The latency window removed 83,908 go trials, and missing wheel features 16 more. No session fell below 50 trials. The mean hesitation score (a within-session rank, 0–1) was 0.488 on correct trials and 0.576 on error trials.

**A1 (supported).** With contrast strength, prior strength and prior–stimulus incongruence held constant and within mice, 1 SD more hesitation was associated with higher odds of an error: OR 1.276, 95 % CI 1.219–1.337, p < 0.001.

**A2 (supported).** In mice held out from fitting, the task variables alone gave an AUC of 0.782. Adding the score raised it to 0.790. The difference was +0.0079, with a 95 % CI of +0.0046 to +0.0111 from resampling mice.

**Sensitivity.** Every variant kept the interval above 1:

| Model | OR | 95 % CI |
|---|---|---|
| Primary | 1.276 | 1.219–1.337 |
| S1 contrast as categories, incongruence by contrast | 1.245 | 1.194–1.298 |
| S2a latency rank alone | 1.123 | 1.078–1.170 |
| S2b reversal rank alone | 1.270 | 1.229–1.313 |
| S2c excess-path rank alone | 1.285 | 1.243–1.327 |
| S3 no upper latency limit (241,598 trials) | 1.487 | 1.421–1.556 |
| S4 unadjusted (mouse intercepts only) | 1.564 | 1.484–1.649 |

With the three component ranks in one model (S2d), excess path carried most of the association (OR 1.251), latency less (1.093) and reversals little (1.022). The joint Wald test gave χ²(3) = 240.2, p < 0.001. With contrast coded as categories in the prediction (S1), the AUC rose from 0.798 to 0.806 (difference +0.0082, 95 % CI +0.0064 to +0.0100).

## Part B · Outcome history

**Analysis set.** 296,055 pairs of consecutive go trials from 463 sessions and 139 mice: 243,728 after wins and 52,327 after losses. No mouse × side group was dropped for lack of outcome variation in any B1–B7 model.

**B1 (descriptive).** Across 139 mice, win-stay averaged 0.698 and lose-shift 0.424. WS exceeded LS: paired t(138) = 40.31, p < 0.001; Wilcoxon p < 0.001; d_z = 3.42. This matches the expected direction. WS − LS equals P(stay | win) + P(stay | loss) − 1, so it is positive whenever mice stay more often than not on average. The adjusted model compares staying after wins with staying after losses, holding the current stimulus, current prior and each mouse's side bias constant. It found no reliable difference: OR 0.947, 95 % CI 0.891–1.006, p = 0.079.

| Test | Term | OR | 95 % CI | Holm p | Expected (*Research questions*) | Result |
|---|---|---|---|---|---|---|
| B2 | previous contrast → staying after a win | 0.906 | 0.892–0.919 | < 0.001 | more WS (Kalhan) or less WS (Lak) | less WS: Lak et al. (2020) direction |
| B3 | previous contrast → shifting after a loss | 0.672 | 0.635–0.711 | < 0.001 | less LS after certain losses | as expected |
| B4 | reward history → staying after a win | 1.112 | 1.090–1.135 | < 0.001 | more WS | as expected |
| B4 | reward history → shifting after a loss | 1.231 | 1.186–1.277 | < 0.001 | less LS | opposite: more LS |
| B5 | block × previous contrast, after wins | 1.009 | 0.974–1.045 | 1.000 | stronger in biased blocks | not reliable |
| B5 | block × previous contrast, after losses | 1.153 | 0.988–1.345 | 0.280 | stronger in biased blocks | not reliable |
| B6 | block × reward history, after wins | 1.187 | 1.140–1.236 | < 0.001 | stronger in the unbiased block | opposite: stronger in biased blocks |
| B6 | block × reward history, after losses | 1.160 | 1.082–1.245 | < 0.001 | stronger in the unbiased block | opposite: stronger in biased blocks |
| B7 | sex × previous contrast, after wins | 1.001 | 0.966–1.037 | 1.000 | none given | not reliable |
| B7 | sex × reward history, after losses | 1.042 | 0.967–1.124 | 0.846 | none given | not reliable |

In the B4 models the previous-contrast effects were OR 0.907 (wins) and 0.687 (losses). Previous contrast and reward history were nearly uncorrelated (r = −0.03 after wins, −0.06 after losses). The unbiased block occurs only at the start of each session, so B5 and B6 compare early with later parts of the session as well as unbiased with biased blocks (*Known limits*).

**Sensitivity.** Neither the previous-contrast effects nor the reward-history effects depend on these choices:

| Model | Change | OR | 95 % CI |
|---|---|---|---|
| SB-a, B2 | previous contrast → staying after a win; mouse intercepts only, no current-trial controls | 0.933 | 0.923–0.943 |
| SB-a, B3 | previous contrast → shifting after a loss; same | 0.784 | 0.752–0.817 |
| SB-b, B4 | reward history → staying after a win, learning rate 0.1 | 1.103 | 1.076–1.131 |
| SB-b, B4 | reward history → shifting after a loss, learning rate 0.1 | 1.292 | 1.236–1.350 |
| SB-b, B4 | reward history → staying after a win, learning rate 0.5 | 1.101 | 1.081–1.121 |
| SB-b, B4 | reward history → shifting after a loss, learning rate 0.5 | 1.194 | 1.155–1.234 |

Without the current-trial controls the B2 and B3 effects keep their direction and are somewhat weaker (adjusted: 0.906 and 0.672). The reward-history effects keep their direction at both learning rates.

## Part C · The link

**Analysis set.** 212,836 pairs whose previous trial has a hesitation score: 181,678 after wins and 31,158 after losses. In the models after losses, 10 pairs in mouse × side groups without outcome variation were dropped (31,148 analysed); none were dropped after wins.

| Test | OR of previous hesitation | 95 % CI | Holm p | OR of previous contrast, same model | Signs opposite, as the confidence account predicts? |
|---|---|---|---|---|---|
| C1 after wins (staying) | 0.817 | 0.795–0.839 | < 0.001 | 0.853 (0.838–0.869) | no |
| C1 after losses (shifting) | 1.071 | 1.035–1.109 | < 0.001 | 0.596 (0.541–0.657) | yes |

After a loss, a hesitant previous trial was followed by more shifting, as a low-contrast previous trial is. This matches the prediction. After a win, a hesitant previous trial was followed by less staying, as a high-contrast previous trial is. This is opposite to the prediction.

**C-components.** The three component ranks of the previous trial entered together, in place of the score:

| Previous-trial component | After wins (staying): OR | 95 % CI | After losses (shifting): OR | 95 % CI |
|---|---|---|---|---|
| latency rank | 0.898 | 0.876–0.920 | 1.018 | 0.984–1.053 |
| reversal rank | 0.964 | 0.931–0.997 | 1.014 | 0.955–1.076 |
| excess-path rank | 0.871 | 0.841–0.901 | 1.065 | 1.001–1.134 |
| joint Wald test | χ²(3) = 270.7, p < 0.001 | | χ²(3) = 23.8, p < 0.001 | |

After wins, all three components point the same way as the score, with latency and excess path carrying most of it. After losses only excess path has an interval excluding 1, and only just.
