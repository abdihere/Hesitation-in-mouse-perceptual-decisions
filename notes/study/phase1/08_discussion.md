# Discussion

## Summary

In 463 sessions from 139 trained mice, movements that look like hesitation (a late start, reversals of the wheel and a path longer than needed) were associated with errors beyond contrast and the block prior, and this held in mice not used for fitting. How the previous outcome shaped the next choice depended on the previous contrast and on the recent reward rate. Hesitation on the previous trial changed the next choice too, but only after losses in the way low contrast does.

## Hesitation and errors

The association between hesitation and errors (Part A) fits the view that the time and the course of a decision carry information about how well it is supported: decision time informs certainty in humans (Kiani et al., 2014), and hand movements reveal competition between options and changes of mind (Resulaj et al., 2009; Song & Nakayama, 2009). It held for each component alone, under categorical coding of contrast, and without the upper latency limit.

Three points limit its interpretation. First, the effect was modest: per SD of the score the odds of an error rose by about a quarter, and prediction in held-out mice improved by less than one AUC point. Hesitation adds information to the task variables but is a weak trial-by-trial signal. Second, the relation was not monotonic: the least hesitant fifth of trials had more errors than the second fifth. Fast errors are a known feature of choice reaction times (Ratcliff & McKoon, 2008), and in this task 12% of go trials started before stimulus onset and were excluded; the fastest retained trials may still include responses made before the stimulus was processed. Third, the strongest association came from the wheel features, mostly excess path, but reversals and excess path are so correlated that their separate contributions are not well determined.

Removing the upper latency limit strengthened the association. Very slow responses may reflect lapses of engagement: mice alternate within a session between an engaged state and states in which their choices depend less on the stimulus (Ashwood et al., 2022). Part of the link between hesitation and errors may therefore reflect engagement rather than uncertainty about the stimulus; the score cannot separate the two.

## Outcome history

Mice stayed after wins more often than they shifted after losses, as in rats (Kalhan et al., 2026). With the current stimulus, the block prior and each mouse's side bias held constant, however, a win did not make repeating more likely than a loss. The raw asymmetry therefore reflects mostly the structure of the task, in which the stimulus often appears on the same side again, especially in biased blocks, and the mice's side preferences, rather than a direct effect of reward on the next choice.

The previous contrast mattered. After a reward, mice stayed less when the rewarded trial had been easy, so rewards after difficult choices biased the next choice more. This is the direction found by Lak et al. (2020a) across tasks and species, and predicted by learning that weights reward prediction errors by decision confidence (Lak et al., 2020a, 2020b). It is opposite to what a certainty-supports-staying account predicts. Kalhan et al. (2026) estimated uncertainty from a model in a reversal task where reward contingencies change, whereas here contrast sets the uncertainty directly in a task where the stimulus alone decides the correct side, so the two results need not conflict. After a loss, mice shifted less when the lost trial had been easy. Errors at high contrast are rare and may often be lapses, which Ashwood et al. (2022) attribute largely to periods in which mice rely less on the stimulus, so a high-contrast loss may not be a confident error.

A high recent reward rate raised staying after wins, as expected, but also raised shifting after losses. One reading is that the reward rate marks engagement: in engaged periods mice use the outcome of the previous trial more in both directions, whereas in less engaged periods their choices follow a side bias more than the stimulus (Ashwood et al., 2022). This reading is not tested here. The reward-history effects were stronger in biased blocks, but in this task the unbiased block occurs only at the start of the session, so block and time in the session cannot be separated. There was no evidence that sex changed the contrast or reward-history effects, unlike the sex-specific effects in rats (Kalhan et al., 2026).

## Does hesitation act like uncertainty?

After a loss, a hesitant previous trial was followed by more shifting, as a low-contrast one is, which fits hesitation as a sign of uncertainty. After a win, a hesitant previous trial was followed by less staying, as an *easy* trial is. So hesitation did not act uniformly like low contrast.

The test after wins is the larger one (181,678 pairs against 31,148), and all three components pointed the same way. One possibility is that hesitant rewarded trials often contain a movement towards the side not finally chosen, and that this movement, rather than uncertainty, carries over to the next trial; this could be tested by splitting trials by the direction of the first movement. Another is that hesitation after a win marks a transition into a disengaged state. Neither is tested here.

## Limitations

- The score is a behavioural proxy, not a measure of confidence (Kepecs & Mainen, 2012; Pouget et al., 2016). The analysis shows which information hesitation carries; it does not show that mice compute confidence.
- The wheel features are measured from stimulus onset to the response, so they include the movement that makes the choice. The score separates errors from correct choices by that movement; it does not forecast an error before the choice is made.
- Engagement states were not modelled. Disengagement can produce slow and irregular movements, errors and history effects together (Ashwood et al., 2022).
- The composite weights and the reward-history learning rate were set by design. The components were also tested separately, and the learning rate was varied.
- The analysis plan was written before the real data were analysed but was not registered; changes after real data were seen are listed under [Existing data, deviations and limits](09_deviations_and_limits.md).
- The sample is trained mice in recording sessions with implanted probes (International Brain Laboratory et al., 2025); training sessions were not used.
- Latency depends on the IBL's detection of the first movement; 28% of go trials fell outside the 0.05–2 s window of Part A, and the Part A results apply to the remaining trials.

## Next: phase 2

The same sessions contain Neuropixels recordings across the brain (International Brain Laboratory et al., 2025), and the block prior is represented widely in them (Findling et al., 2025). Phase 2 will ask how the behavioural signals of phase 1 relate to neural activity. Its questions and analyses will be registered before the neural data are accessed ([Phase 2 overview](../phase2/00_overview.md)).

## References

Ashwood, Z. C., Roy, N. A., Stone, I. R., International Brain Laboratory, Urai, A. E., Churchland, A. K., Pouget, A., & Pillow, J. W. (2022). Mice alternate between discrete strategies during perceptual decision-making. _Nature Neuroscience, 25_(2), 201–212. https://doi.org/10.1038/s41593-021-01007-z

Findling, C., Hubert, F., International Brain Laboratory, Acerbi, L., Benson, B., Benson, J., et al. (2025). Brain-wide representations of prior information in mouse decision-making. _Nature, 645_(8079), 192–200. https://doi.org/10.1038/s41586-025-09226-1

International Brain Laboratory, Angelaki, D., Benson, B., Benson, J., Birman, D., Bonacchi, N., et al. (2025). A brain-wide map of neural activity during complex behaviour. _Nature, 645_(8079), 177–191. https://doi.org/10.1038/s41586-025-09235-0

Kalhan, S., Magnard, R., Zhang, Z., Cheng, Y., & Janak, P. H. (2026). Uncertainty and reward histories have distinct effects on decisions after wins and losses. _Scientific Reports, 16_, 6795. https://doi.org/10.1038/s41598-026-37554-3

Kepecs, A., & Mainen, Z. F. (2012). A computational framework for the study of confidence in humans and animals. _Philosophical Transactions of the Royal Society B, 367_(1594), 1322–1337. https://doi.org/10.1098/rstb.2012.0037

Kiani, R., Corthell, L., & Shadlen, M. N. (2014). Choice certainty is informed by both evidence and decision time. _Neuron, 84_(6), 1329–1342. https://doi.org/10.1016/j.neuron.2014.12.015

Lak, A., Hueske, E., Hirokawa, J., Masset, P., Ott, T., Urai, A. E., Donner, T. H., Carandini, M., Tonegawa, S., Uchida, N., & Kepecs, A. (2020a). Reinforcement biases subsequent perceptual decisions when confidence is low, a widespread behavioral phenomenon. _eLife, 9_, e49834. https://doi.org/10.7554/eLife.49834

Lak, A., Okun, M., Moss, M. M., Gurnani, H., Farrell, K., Wells, M. J., Reddy, C. B., Kepecs, A., Harris, K. D., & Carandini, M. (2020b). Dopaminergic and prefrontal basis of learning from sensory confidence and reward value. _Neuron, 105_(4), 700–711.e6. https://doi.org/10.1016/j.neuron.2019.11.018

Pouget, A., Drugowitsch, J., & Kepecs, A. (2016). Confidence and certainty: Distinct probabilistic quantities for different goals. _Nature Neuroscience, 19_(3), 366–374. https://doi.org/10.1038/nn.4240

Ratcliff, R., & McKoon, G. (2008). The diffusion decision model: Theory and data for two-choice decision tasks. _Neural Computation, 20_(4), 873–922. https://doi.org/10.1162/neco.2008.12-06-420

Resulaj, A., Kiani, R., Wolpert, D. M., & Shadlen, M. N. (2009). Changes of mind in decision-making. _Nature, 461_(7261), 263–266. https://doi.org/10.1038/nature08275

Song, J.-H., & Nakayama, K. (2009). Hidden cognitive states revealed in choice reaching tasks. _Trends in Cognitive Sciences, 13_(8), 360–366. https://doi.org/10.1016/j.tics.2009.04.009
