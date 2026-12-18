# Questions and hypotheses

The questions, expected directions and decision rules below were written before the real data were analysed. All tests are two-sided. Where the literature predicts a direction, it is given, and the result is described as matching it or not. The answers are in [Results: Part A](06_results_part_a.md) and [Results: Parts B and C](07_results_parts_b_c.md).

## Part A · Hesitation and errors (notebook 03)

**A1 — Association.** On trials with the same contrast strength, prior strength and prior–stimulus incongruence, and within mice, is a higher hesitation score associated with higher odds of an error?
*Reported as* the odds ratio per 1 SD of the score with its 95 % mouse-clustered interval. *Supported if* the interval lies above 1. An interval including 1 is reported as no detectable association, with the range of odds ratios the interval excludes.

**A2 — Prediction in new mice.** Does adding the score to the task variables improve the discrimination of errors from correct choices in mice held out from fitting?
*Reported as* the pooled out-of-fold AUC of both classifiers, their difference and a 95 % interval from resampling mice. *Supported if* the interval of the difference lies above 0.

## Part B · Outcome history (notebook 04)

Win-stay (WS) is the probability of repeating a choice after a reward; lose-shift (LS) the probability of changing it after no reward. Except for B1, every test controls for the stimulus and block prior of the current trial and for each mouse's side bias ([Analysis](05_analysis.md)).

| Test | Question | Expected direction |
|---|---|---|
| **B1** | Is WS higher than LS across mice? | WS > LS (Kalhan et al., 2026) |
| **B2** | Does a higher contrast on the previous trial change win-staying? | more WS if certainty supports staying (Kalhan et al., 2026); less WS if rewards teach most after difficult choices (Lak et al., 2020) |
| **B3** | Does a higher contrast on the previous trial change lose-shifting? | less LS after certain losses (Kalhan et al., 2026) |
| **B4** | Does reward history before the previous trial predict WS and LS beyond previous contrast? | more WS and less LS when reward history is high (Kalhan et al., 2026) |
| **B5** | Does the previous contrast effect differ between biased and unbiased blocks? | stronger in biased (more predictable) blocks |
| **B6** | Does the reward-history effect differ between biased and unbiased blocks? | stronger in the unbiased (less predictable) block |
| **B7** | Does sex change the contrast effect on WS or the reward-history effect on LS? | none given |

B2–B7 form one family for multiple-comparison correction (Holm). B1 is descriptive.

## Part C · The link (notebook 04)

**C1 — Hesitation and the next choice.** With previous contrast and reward history held constant, does the hesitation score of the previous trial change win-staying and lose-shifting?
*If hesitation reflects uncertainty*, its effect should have the opposite sign to the previous-contrast effect in the same model: a hesitant trial should act like a low-contrast one. C1 after wins and after losses form one Holm family.

## What phase 1 does not claim

A link between hesitation and errors or between hesitation and the use of outcomes would show that hesitation carries uncertainty-related information in behaviour; it would not show that mice compute or represent confidence. The absence of such links would show that this score is not a usable proxy here, not that mice lack confidence-related computations.

## References

Kalhan, S., Magnard, R., Zhang, Z., Cheng, Y., & Janak, P. H. (2026). Uncertainty and reward histories have distinct effects on decisions after wins and losses. _Scientific Reports, 16_, 6795. https://doi.org/10.1038/s41598-026-37554-3

Lak, A., Hueske, E., Hirokawa, J., Masset, P., Ott, T., Urai, A. E., Donner, T. H., Carandini, M., Tonegawa, S., Uchida, N., & Kepecs, A. (2020). Reinforcement biases subsequent perceptual decisions when confidence is low, a widespread behavioral phenomenon. _eLife, 9_, e49834. https://doi.org/10.7554/eLife.49834
