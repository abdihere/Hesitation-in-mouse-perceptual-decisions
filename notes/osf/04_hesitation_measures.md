# Hesitation measures

Three features are computed for every go trial (notebook 02).

| Feature | Definition | Window |
|---|---|---|
| **Latency** | first movement time − stimulus onset (s) | — |
| **Wheel reversals** | number of sign changes between consecutive steps of the smoothed wheel trace, counting only steps larger than 0.2 × the trial's 75th-percentile absolute step (minimum threshold 10⁻⁴) | stimulus onset → response |
| **Excess path** | log(1 + max(path / (net displacement + 0.01) − 1, 0)), where path is the summed absolute step of the smoothed trace | stimulus onset → response |

The wheel trace is smoothed with a Gaussian kernel (σ = 2 samples) before reversals and path are measured. A trial with fewer than 5 samples in the window has no wheel features.

## The composite score

Within each session, each feature is turned into a percentile rank (0–1). Then:

- wheel-hesitation rank = mean of the reversal rank and the excess-path rank;
- **hesitation score** = mean of the latency rank and the wheel-hesitation rank.

Latency therefore carries half the weight and each wheel feature a quarter. Ranking within sessions removes differences in overall speed and wheel use between sessions and mice. Because the ranks are uniform within each session, the score averages about 0.5 by construction; differences between correct and error trials are the quantity of interest, not the level.

The ranks are computed on each analysis set separately (primary, and S3 without the latency cap), after exclusions.
