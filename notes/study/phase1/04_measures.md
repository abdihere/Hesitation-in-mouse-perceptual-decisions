# Measures

## Hesitation features (notebook 02)

Three features are computed for every go trial.

| Feature | Definition | Window |
|---|---|---|
| **Latency** | first movement time − stimulus onset (s) | — |
| **Wheel reversals** | number of sign changes between consecutive steps of the smoothed wheel trace, counting only steps larger than 0.2 × the trial's 75th-percentile absolute step (minimum threshold 10⁻⁴) | stimulus onset → response |
| **Excess path** | log(1 + max(path / (net displacement + 0.01) − 1, 0)), where path is the summed absolute step of the smoothed trace | stimulus onset → response |

![Trial events and hesitation features](../figures/M1_trial_and_features.png)

*Figure M1. (a) Trial events from the IBL trial table and the windows of the three features. (b, c) A direct and a hesitant trial. The traces are simulated for illustration; the feature values are computed with the notebook's function (`notes/study/figures/make_figures.py`).*

The wheel trace is smoothed with a Gaussian kernel (σ = 2 samples; Virtanen et al., 2020) before reversals and path are measured, so that encoder noise is not counted as a change of direction. A trial with fewer than 5 samples in the window has no wheel features.

The features follow measures used elsewhere. Latency is the decision-time measure of the task (International Brain Laboratory et al., 2021) and informs certainty in humans (Kiani et al., 2014). Reversals count changes of direction of the kind that mark changes of mind in reaching (Resulaj et al., 2009) and back-and-forth orienting in rodents (Redish, 2016). Excess path is, apart from the small offset, the logarithm of the inverse of the straightness index: the straightness index, net displacement divided by path length, measures how directly a path reaches its goal (Benhamou, 2004), and the same idea underlies curvature measures of mouse-cursor trajectories (Freeman & Ambady, 2010). Here the path is one-dimensional, so excess path rises only when the wheel moves back and forth.

**The composite score.** Within each session, each feature is turned into a percentile rank (0–1). The wheel-hesitation rank is the mean of the reversal and excess-path ranks, and the **hesitation score** is the mean of the latency rank and the wheel-hesitation rank: latency carries half the weight, each wheel feature a quarter. Ranking within sessions removes differences in overall speed and wheel use between sessions and mice. Because the ranks are uniform within each session, the score averages about 0.5 by construction; differences between conditions are the quantity of interest. The weights were set by design, not fitted; the components are also tested one by one (S2).

In Part A the ranks are computed on each analysis set after exclusions; in Part C over all go trials of the session with valid feedback, latency 0.05–2 s and wheel features.

### Description

On go trials with latency 0.05–2 s (213,361 trials), median latency was 0.16 s. Most trials had no wheel reversal and no excess path (both medians 0). All three features rose as contrast fell (Spearman correlation with contrast: latency −0.20, reversals −0.17, excess path −0.17): the share of trials with at least one reversal fell from 39 % at 0 % contrast to 18 % at 100 %, and the share with any excess path from 33 % to 13 %.

![Hesitation features against contrast](../../../results/features/figures/A_features_by_contrast.png)

*Figure M2. Median latency and mean number of reversals and excess path against contrast; go trials with latency 0.05–2 s. The wheel features are shown as means because their medians are 0 at every contrast.*

The two wheel features are strongly related (Spearman ρ = 0.88); each is only weakly related to latency (ρ = 0.15 for reversals, 0.10 for excess path). In models that enter them together, their separate effects are therefore hard to separate.

![Correlations between the features](../../../results/features/figures/B_feature_correlations.png)

*Figure M3. Spearman correlations between the three features.*

## Outcome history (notebook 04)

| Measure | Definition |
|---|---|
| **Stay / shift** | choice on trial *t* equals / differs from the choice on *t − 1* |
| **Win-stay (WS)** | P(stay \| *t − 1* rewarded), per mouse for B1 |
| **Lose-shift (LS)** | P(shift \| *t − 1* not rewarded), per mouse for B1 |
| **Previous contrast** | contrast on *t − 1*; the uncertainty measure of Part B (higher = more certain) |
| **Reward history** | exponentially weighted average of rewards with learning rate 0.3, starting at 0.5 in each session, no-go trials counting as unrewarded, taken **before** the outcome of *t − 1*, so that it describes the background reward rate and not the outcome being responded to |
| **Previous block** | whether *t − 1* was in a biased block (P(left) = 0.2 or 0.8) |

The reward history is the delta-rule estimate of the reward rate, *v* ← *v* + α (*r* − *v*), as in Rescorla and Wagner (1972) and Sutton and Barto (2018); exponentially decaying weights on past rewards also describe the influence of reward history on choice (Lau & Glimcher, 2005). Kalhan et al. (2026) modelled a reward history in the same role, separately from an uncertainty history. The learning rate was set by design and varied in a sensitivity analysis (SB-b).

## Current-trial controls (Parts B and C)

Most repetitions in this task happen because the stimulus on trial *t* is on the same side again, or because the block favours that side. Every Part B and C model therefore includes:

| Control | Definition |
|---|---|
| `evidence_rep` | signed contrast on *t* towards the side chosen on *t − 1* (9 categories) |
| `prior_rep` | block prior on *t* towards the side chosen on *t − 1* (3 categories) |
| mouse × previous side | one intercept per mouse and previous side, absorbing each mouse's side bias |

## References

Benhamou, S. (2004). How to reliably estimate the tortuosity of an animal's path: Straightness, sinuosity, or fractal dimension? _Journal of Theoretical Biology, 229_(2), 209–220. https://doi.org/10.1016/j.jtbi.2004.03.016

Freeman, J. B., & Ambady, N. (2010). MouseTracker: Software for studying real-time mental processing using a computer mouse-tracking method. _Behavior Research Methods, 42_(1), 226–241. https://doi.org/10.3758/BRM.42.1.226

International Brain Laboratory, Aguillon-Rodriguez, V., Angelaki, D., Bayer, H., Bonacchi, N., Carandini, M., et al. (2021). Standardized and reproducible measurement of decision-making in mice. _eLife, 10_, e63711. https://doi.org/10.7554/eLife.63711

Kalhan, S., Magnard, R., Zhang, Z., Cheng, Y., & Janak, P. H. (2026). Uncertainty and reward histories have distinct effects on decisions after wins and losses. _Scientific Reports, 16_, 6795. https://doi.org/10.1038/s41598-026-37554-3

Kiani, R., Corthell, L., & Shadlen, M. N. (2014). Choice certainty is informed by both evidence and decision time. _Neuron, 84_(6), 1329–1342. https://doi.org/10.1016/j.neuron.2014.12.015

Lau, B., & Glimcher, P. W. (2005). Dynamic response-by-response models of matching behavior in rhesus monkeys. _Journal of the Experimental Analysis of Behavior, 84_(3), 555–579. https://doi.org/10.1901/jeab.2005.110-04

Redish, A. D. (2016). Vicarious trial and error. _Nature Reviews Neuroscience, 17_(3), 147–159. https://doi.org/10.1038/nrn.2015.30

Rescorla, R. A., & Wagner, A. R. (1972). A theory of Pavlovian conditioning: Variations in the effectiveness of reinforcement and nonreinforcement. In A. H. Black & W. F. Prokasy (Eds.), _Classical conditioning II: Current research and theory_ (pp. 64–99). Appleton-Century-Crofts.

Resulaj, A., Kiani, R., Wolpert, D. M., & Shadlen, M. N. (2009). Changes of mind in decision-making. _Nature, 461_(7261), 263–266. https://doi.org/10.1038/nature08275

Sutton, R. S., & Barto, A. G. (2018). _Reinforcement learning: An introduction_ (2nd ed.). MIT Press.

Virtanen, P., Gommers, R., Oliphant, T. E., Haberland, M., Reddy, T., Cournapeau, D., et al. (2020). SciPy 1.0: Fundamental algorithms for scientific computing in Python. _Nature Methods, 17_(3), 261–272. https://doi.org/10.1038/s41592-019-0686-2
