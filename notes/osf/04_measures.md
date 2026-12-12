# Measures

## Hesitation (notebooks 02–04)

Three features are computed for every go trial (notebook 02).

| Feature | Definition | Window |
|---|---|---|
| **Latency** | first movement time − stimulus onset (s) | — |
| **Wheel reversals** | number of sign changes between consecutive steps of the smoothed wheel trace, counting only steps larger than 0.2 × the trial's 75th-percentile absolute step (minimum threshold 10⁻⁴) | stimulus onset → response |
| **Excess path** | log(1 + max(path / (net displacement + 0.01) − 1, 0)), where path is the summed absolute step of the smoothed trace | stimulus onset → response |

The wheel trace is smoothed with a Gaussian kernel (σ = 2 samples) before reversals and path are measured. A trial with fewer than 5 samples in the window has no wheel features.

**The composite score.** Within each session, each feature is turned into a percentile rank (0–1). The wheel-hesitation rank is the mean of the reversal and excess-path ranks, and the **hesitation score** is the mean of the latency rank and the wheel-hesitation rank: latency carries half the weight, each wheel feature a quarter. Ranking within sessions removes differences in overall speed and wheel use between sessions and mice. Because the ranks are uniform within each session, the score averages about 0.5 by construction; differences between conditions are the quantity of interest.

In Part A the ranks are computed on each analysis set after exclusions; in Part C over all go trials of the session with valid feedback, latency 0.05–2 s and wheel features.

## Outcome history (notebook 04)

| Measure | Definition |
|---|---|
| **Stay / shift** | choice on trial *t* equals / differs from the choice on *t − 1* |
| **Win-stay (WS)** | P(stay \| *t − 1* rewarded), per mouse for B1 |
| **Lose-shift (LS)** | P(shift \| *t − 1* not rewarded), per mouse for B1 |
| **Previous contrast** | contrast on *t − 1*; the uncertainty measure of Part B (higher = more certain) |
| **Reward history** | exponentially weighted average of rewards with learning rate 0.3, starting at 0.5 in each session, no-go trials counting as unrewarded, taken **before** the outcome of *t − 1*, so that it describes the background reward rate and not the outcome being responded to |
| **Previous block** | whether *t − 1* was in a biased block (P(left) = 0.2 or 0.8) |

## Current-trial controls (Parts B and C)

Most repetitions in this task happen because the stimulus on trial *t* is on the same side again. Every Part B and C model therefore includes:

| Control | Definition |
|---|---|
| `evidence_rep` | signed contrast on *t* towards the side chosen on *t − 1* (9 categories) |
| `prior_rep` | block prior on *t* towards the side chosen on *t − 1* (3 categories) |
| mouse × previous side | one intercept per mouse and previous side, absorbing each mouse's side bias |
