# Background and rationale

## Uncertainty within a trial: hesitation

Animals cannot report confidence in words, so studies of decision uncertainty in rodents rely on behaviour that should scale with it. In rats, the time an animal is willing to wait for an uncertain reward tracks the difficulty and the outcome of its choice (Kepecs et al., 2008), and this confidence-based waiting depends on the orbitofrontal cortex (Lak et al., 2014). In humans, the trajectory of a reaching movement can reveal a change of mind after the movement has started (Resulaj et al., 2009).

Movements made *before* the choice is registered need no extra task structure: a late start, reversals of direction and a winding path all look like hesitation. But such movements also depend on motor control, on engagement and on the difficulty of the trial. A hesitation score is useful as an uncertainty proxy only if it carries information that the task variables do not already carry (Part A).

## Uncertainty across trials: win-stay and lose-shift

How an animal uses the outcome of one choice on the next is a second window on uncertainty. In rats performing a probabilistic reversal-learning task, Kalhan et al. (2026) found that animals weighted wins more than losses, and that this asymmetry depended on two separate histories: an *uncertainty history* (a running average of unsigned reward prediction errors) and a *reward history* (a running average of rewards), each interacting with how predictable the block was.

In perceptual tasks, where the correct choice is set by the stimulus alone, rewards should not bias the next choice, yet they do; Lak et al. (2020) showed that past rewards bias future choices mainly when the rewarded choice was difficult, so that confidence was low, and explained this with reinforcement learning that uses decision confidence in its teaching signal.

The two accounts make different predictions for the IBL task. If certainty supports win-staying as in the rats' reversal task, a high-contrast win should be followed by more staying; if the confidence-weighted learning of Lak et al. (2020) applies, a *low*-contrast win should be. Part B tests these questions with contrast as the uncertainty measure, which in this task is given by the stimulus instead of inferred from a model.

## Why combine them

If the hesitation score reflects uncertainty, it should do two things: predict errors on the current trial (Part A), and change how the outcome of that trial is used on the next one, in the same way as low contrast does (Part C). The second test does not depend on errors at all, so it is a separate check of the same interpretation.

## Why the IBL task

In the IBL visual decision task (International Brain Laboratory et al., 2021), contrast varies from trial to trial (0, 6.25, 12.5, 25 and 100 %), and after an initial unbiased block the probability that the stimulus appears on the left alternates between 0.2 and 0.8 in blocks. Sensory difficulty and the block prior can be entered as separate covariates. Mice also move between engaged and disengaged strategy states within a session (Ashwood et al., 2022), which is one of the alternative explanations for any link between movement, outcome and choice.

## References

Ashwood, Z. C., Roy, N. A., Stone, I. R., International Brain Laboratory, Urai, A. E., Churchland, A. K., Pouget, A., & Pillow, J. W. (2022). Mice alternate between discrete strategies during perceptual decision-making. _Nature Neuroscience, 25_, 201–212. https://doi.org/10.1038/s41593-021-01007-z

International Brain Laboratory, Aguillon-Rodriguez, V., Angelaki, D., Bayer, H., Bonacchi, N., Carandini, M., et al. (2021). Standardized and reproducible measurement of decision-making in mice. _eLife, 10_, e63711. https://doi.org/10.7554/eLife.63711

Kalhan, S., Magnard, R., Cheng, Y., & Janak, P. H. (2026). Uncertainty and reward histories have distinct effects on decisions after wins and losses. _Scientific Reports_. Preprint: https://doi.org/10.1101/2025.08.14.670176

Kepecs, A., Uchida, N., Zariwala, H. A., & Mainen, Z. F. (2008). Neural correlates, computation and behavioural impact of decision confidence. _Nature, 455_, 227–231. https://doi.org/10.1038/nature07200

Lak, A., Costa, G. M., Romberg, E., Koulakov, A. A., Mainen, Z. F., & Kepecs, A. (2014). Orbitofrontal cortex is required for optimal waiting based on decision confidence. _Neuron, 84_(1), 190–201. https://doi.org/10.1016/j.neuron.2014.08.039

Lak, A., Hueske, E., Hirokawa, J., Masset, P., Ott, T., Urai, A. E., Donner, T. H., Carandini, M., Tonegawa, S., Uchida, N., & Kepecs, A. (2020). Reinforcement biases subsequent perceptual decisions when confidence is low, a widespread behavioral phenomenon. _eLife, 9_, e49834. https://doi.org/10.7554/eLife.49834

Resulaj, A., Kiani, R., Wolpert, D. M., & Shadlen, M. N. (2009). Changes of mind in decision-making. _Nature, 461_, 263–266. https://doi.org/10.1038/nature08275
