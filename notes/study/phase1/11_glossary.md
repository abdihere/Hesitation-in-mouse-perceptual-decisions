# Glossary

**alf.** The IBL's file convention for processed data; `alf/_ibl_trials.*` holds one value per trial, `alf/_ibl_wheel.*` the wheel trace of a session.

**AUC.** Area under the receiver operating characteristic curve: the probability that a randomly chosen error trial gets a higher predicted error probability than a randomly chosen correct trial. 0.5 is chance.

**Block prior.** `probabilityLeft`, the probability that the stimulus appears on the left in the current block: 0.5 in the first, unbiased block, then 0.2 or 0.8.

**Clustered standard errors.** Standard errors that allow trials of the same mouse to be correlated; computed from the model's score contributions summed within each mouse.

**Choice.** −1 is a counter-clockwise wheel turn, which moves a right-hand stimulus to the centre; +1 is clockwise; 0 is no response (no-go).

**Contrast strength.** Contrast of the grating on the stimulus side: 0, 0.0625, 0.125, 0.25 or 1.

**eid.** The IBL's unique identifier of a session.

**Evidence towards repeating.** The signed contrast on the current trial, positive when the stimulus is on the side chosen on the previous trial.

**Excess path.** How much longer the wheel path is than the net displacement between stimulus onset and response, on a log scale.

**Go trial.** A trial with a choice of −1 or +1.

**Hesitation score.** Mean of the within-session latency rank and the mean of the two wheel-feature ranks (`doubt_score` in the code; `score_z` in the model formulas is `doubt_score_z`).

**Holm correction.** A step-down adjustment of p-values that controls the family-wise error rate over a set of tests.

**Incongruent trial.** A trial in a biased block where the stimulus appears on the less likely side.

**Latency.** Time from stimulus onset to the first wheel movement (`RT` in the code).

**Lose-shift (LS).** Changing the choice after an unrewarded trial; as a rate, P(shift | loss).

**Mouse-held-out.** Evaluated only on mice whose trials were not used to fit the model.

**Odds ratio (OR).** The factor by which the odds of an outcome (an error, staying, shifting) change per 1 SD of a predictor; 1 means no change.

**ONE.** Open Neurophysiology Environment, the IBL's interface for searching and loading its data.

**Prior strength.** \|P(left) − 0.5\| × 2: 0 in the unbiased block, 0.6 in biased blocks.

**Probe insertion.** One Neuropixels probe in one session; a session can have more than one.

**Reliable.** Used on these pages for an effect whose 95% interval excludes the null value and, within a Holm family, whose corrected p-value is below 0.05.

**Reward history.** A running, exponentially weighted average of past rewards in the session; here taken before the outcome of the previous trial.

**Straightness index.** Net displacement divided by path length; 1 for a direct path. Excess path is, apart from a small offset, the logarithm of its inverse.

**Wheel reversal.** A change of direction in the smoothed wheel trace, counting only steps above a trial-specific size threshold.

**Win-stay (WS).** Repeating the choice after a rewarded trial; as a rate, P(stay | win).
