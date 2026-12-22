# Questions and hypotheses

All primary tests are one-sided: a decoding score above its null distribution. Each primary test is run in the six a priori regions (MOs, ACAd, PL, ORB, CP, MRN; [Background](01_background.md)) with Holm correction across the six, and in every other included region as an exploratory test ([Analysis](05_analysis.md)). A hypothesis is **supported in a region** when the Holm-adjusted p-value of that region is below 0.05 and the median null-corrected score across its sessions is above 0. The regions where a signal is expected most are named in each rationale, but the decision rule is the same for all six.

Variables and windows are defined in [Measures](04_measures.md).

## N1 · Hesitation before movement

**Question.** Does activity in the 100 ms before the first wheel movement predict how hesitant the coming movement will be, beyond the contrast, stimulus side, choice, outcome, block prior and latency of the trial and the outcome of the previous trial?

**H-N1.** In each a priori region, the wheel-hesitation rank (reversals and excess path of the coming movement), with the trial's stimulus, choice, outcome, prior and latency and the previous outcome regressed out, is decoded from pre-movement activity better than in imposter sessions.

*Rationale.* Motor-cortex activity before and during a choice reveals vacillation and indecision on single trials (Kaufman et al., 2015). Reversals and excess path predicted errors in phase 1. If they reflect an unresolved decision rather than motor noise, they should be foreshadowed before the wheel moves, most likely in MOs and MRN.

*Secondary.* N1-enc: the fraction of single neurons whose pre-movement firing depends on the wheel-hesitation rank, with the same covariates.

## N2 · Error-predictive signal before movement

**Question.** Before the movement, does activity carry information about whether the choice will be correct, in a form that does not depend on the stimulus side or on which choice is made?

**H-N2.** In each a priori region, after the stimulus (side and contrast) and the choice are removed from the activity, as multiplicative effects on the firing rate, a decoder of the outcome trained on stimulus-left trials predicts the outcome on held-out stimulus-right trials, and the reverse, better than in imposter sessions (cross-condition generalisation; Bernardi et al., 2020).

*Rationale.* Correctness is fixed by the stimulus side and the choice, both widely encoded (International Brain Laboratory et al., 2025): it is their interaction. Once their main effects are removed, a decoder can reach the outcome only through a signal that depends on whether the choice matches the side, and generalisation across sides requires that signal to be side-independent. Decision confidence is represented in orbitofrontal cortex (Kepecs et al., 2008; Masset et al., 2020) and combined with value in medial prefrontal cortex (Lak et al., 2020); the signal is expected most in ORB, PL and ACAd. Phase 1 found that hesitation predicts errors, so an error-predictive signal should also relate to hesitation (N2b).

*Secondary.*
- N2b: on each trial, the decoded probability of an error correlates positively with the trial's wheel-hesitation rank, beyond the N2 covariates; tested in the regions where N2 is supported.
- N2-enc: the fraction of neurons with a confidence signature: opposite dependence on contrast on correct and on error trials (Hangya et al., 2016; Kepecs et al., 2008).

## N3 · Outcome history before the next stimulus

**Question N3a.** Before the next stimulus, does activity carry a side-independent signal of whether the mouse will repeat its previous choice, after wins and after losses?

**H-N3a (after wins; after losses).** After the main effects of the previous and the upcoming choice and the side and strength of the choice history are removed from the activity, a decoder of stay versus shift trained on pairs whose previous choice was left predicts stay versus shift on held-out pairs whose previous choice was right, and the reverse, better than in imposter sessions.

*Rationale.* Before the stimulus, activity across the brain encodes the block prior (Findling et al., 2025) and may still carry the previous choice; a decoder that uses either predicts the *side* of the next choice, which does not generalise to repeating versus switching across sides. Staying is the interaction of the previous and the upcoming choice, so their main effects are removed first, as in N2. Phase 1 found that outcomes, their contrast and the reward rate change repeating ([Phase 1, Parts B and C](../phase1/07_results_parts_b_c.md)).

**Question N3b.** Before the next stimulus, does activity encode how difficult the previous trial was, after wins and after losses?

**H-N3b (after wins; after losses).** The contrast of the previous trial, with the block prior, the previous choice, side and hesitation and whether the mouse repeats its choice regressed out, is decoded from activity before the next stimulus better than in imposter sessions.

*Rationale.* In phase 1, the previous contrast changed staying after wins and shifting after losses. For it to act on the next choice, it has to be carried over the inter-trial interval. Learning that weights outcomes by confidence involves medial prefrontal cortex and dopaminergic targets (Lak et al., 2020), so PL and CP are the most likely regions.

*Secondary.*
- N3c: the previous trial's wheel-hesitation rank, beyond its contrast, side, choice and outcome, is decoded from activity before the next stimulus (the neural side of Part C).
- N3-enc: the fraction of neurons whose firing before the next stimulus depends on the interaction of previous outcome and previous contrast.

## Positive controls

These repeat known results and check the pipeline; they are not hypotheses.

- **P1.** Stimulus side is decoded from VISp in the 100 ms after stimulus onset (International Brain Laboratory et al., 2025).
- **P2.** Choice is decoded from GRN in the 100 ms before the first movement (International Brain Laboratory et al., 2025); from MRN if GRN does not meet the inclusion criteria.

## What phase 2 does not claim

A decodable signal shows that the information is present in a region's activity, not that the region computes or uses it. Signals before the wheel moves can still reflect other movements, such as of the paws, face or body; a sensitivity analysis controls for video-measured movement where the video passes quality control.

## References

Bernardi, S., Benna, M. K., Rigotti, M., Munuera, J., Fusi, S., & Salzman, C. D. (2020). The geometry of abstraction in the hippocampus and prefrontal cortex. _Cell, 183_(4), 954–967.e21. https://doi.org/10.1016/j.cell.2020.09.031

Findling, C., Hubert, F., International Brain Laboratory, Acerbi, L., Benson, B., Benson, J., et al. (2025). Brain-wide representations of prior information in mouse decision-making. _Nature, 645_(8079), 192–200. https://doi.org/10.1038/s41586-025-09226-1

Hangya, B., Sanders, J. I., & Kepecs, A. (2016). A mathematical framework for statistical decision confidence. _Neural Computation, 28_(9), 1840–1858. https://doi.org/10.1162/NECO_a_00864

International Brain Laboratory, Angelaki, D., Benson, B., Benson, J., Birman, D., Bonacchi, N., et al. (2025). A brain-wide map of neural activity during complex behaviour. _Nature, 645_(8079), 177–191. https://doi.org/10.1038/s41586-025-09235-0

Kaufman, M. T., Churchland, M. M., Ryu, S. I., & Shenoy, K. V. (2015). Vacillation, indecision and hesitation in moment-by-moment decoding of monkey motor cortex. _eLife, 4_, e04677. https://doi.org/10.7554/eLife.04677

Kepecs, A., Uchida, N., Zariwala, H. A., & Mainen, Z. F. (2008). Neural correlates, computation and behavioural impact of decision confidence. _Nature, 455_(7210), 227–231. https://doi.org/10.1038/nature07200

Lak, A., Okun, M., Moss, M. M., Gurnani, H., Farrell, K., Wells, M. J., Reddy, C. B., Kepecs, A., Harris, K. D., & Carandini, M. (2020). Dopaminergic and prefrontal basis of learning from sensory confidence and reward value. _Neuron, 105_(4), 700–711.e6. https://doi.org/10.1016/j.neuron.2019.11.018

Masset, P., Ott, T., Lak, A., Hirokawa, J., & Kepecs, A. (2020). Behavior- and modality-general representation of confidence in orbitofrontal cortex. _Cell, 182_(1), 112–126.e18. https://doi.org/10.1016/j.cell.2020.05.022
