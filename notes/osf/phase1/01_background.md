# Background

## Uncertainty and confidence in animals

Animals cannot report confidence in words, so studies of decision uncertainty in non-human animals rely on behaviour that should scale with it (Kepecs & Mainen, 2012). *Confidence* is best kept for the probability that a choice is correct given the evidence, and *certainty* for the precision of other beliefs, such as about the stimulus (Pouget et al., 2016). In rats, the time an animal is willing to wait for an uncertain reward tracks the difficulty and the outcome of its choice (Kepecs et al., 2008), and this confidence-based waiting depends on the orbitofrontal cortex (Lak et al., 2014). In humans, certainty depends not only on the evidence but also on how long the decision took (Kiani et al., 2014).

## Hesitation in movement

Movements made while a choice is being formed can reveal its course. Rats at a choice point sometimes pause and look back and forth before going on, a behaviour named vicarious trial and error and linked to deliberation (Redish, 2016). In humans, reaching and mouse-cursor trajectories curve towards the option not chosen when the decision is hard (Freeman & Ambady, 2010; Song & Nakayama, 2009), and a movement already under way can reverse in a change of mind (Resulaj et al., 2009).

In the IBL task the response itself is a movement: the mouse turns a wheel to move the stimulus to the centre of the screen (International Brain Laboratory et al., 2021). A late start, reversals of direction and a winding path all look like hesitation, and they need no extra task structure to be measured. But such movements also depend on motor control, on engagement and on the difficulty of the trial; mice move between engaged and disengaged strategy states within a session (Ashwood et al., 2022). A hesitation score is useful as an uncertainty proxy only if it carries information that the task variables do not already carry. Part A tests this.

## Uncertainty across trials: win-stay and lose-shift

How an animal uses the outcome of one choice on the next is a second window on uncertainty. In perceptual tasks the correct choice is set by the stimulus alone, yet choices depend on previous choices and outcomes in mice (Busse et al., 2011; Roy et al., 2021), rats (Akrami et al., 2018) and humans (Urai et al., 2019). Lak et al. (2020a) showed, across species and tasks, that past rewards bias future choices mainly when the rewarded choice was difficult, so that confidence was low, and explained this with reinforcement learning whose teaching signal uses decision confidence. In mice, the same combination of sensory confidence and learned value shapes choices and is reflected in prefrontal and dopaminergic activity (Lak et al., 2020b).

In rats performing a probabilistic reversal-learning task, Kalhan et al. (2026) found that wins were weighted more than losses, and that this asymmetry depended on two separate histories: an uncertainty history (a running average of unsigned reward prediction errors) and a reward history (a running average of rewards), each interacting with how predictable the block was, and with sex.

The two accounts make different predictions for the IBL task. If certainty supports win-staying, as in the rats' reversal task, a high-contrast win should be followed by more staying. If the confidence-weighted learning of Lak et al. (2020a) applies, a *low*-contrast win should be. Part B tests these questions with contrast as the uncertainty measure, which in this task is set by the stimulus rather than inferred from a model.

## Why combine them

If the hesitation score reflects uncertainty, it should do two things: predict errors on the current trial (Part A), and change how the outcome of that trial is used on the next one in the same way as low contrast does (Part C). The second test does not depend on errors, so it is a separate check of the same interpretation.

## Why the IBL task and data

In the IBL task, contrast varies from trial to trial (0, 6.25, 12.5, 25 and 100 %), and after an initial unbiased block the probability that the stimulus appears on the left alternates between 0.2 and 0.8 in blocks (International Brain Laboratory et al., 2021). Sensory difficulty and the block prior can therefore enter the models as separate covariates; mice use the block prior to improve their choices (Findling et al., 2025). The task was run with the same hardware, training and software in every laboratory (International Brain Laboratory et al., 2021), and the Brain-Wide Map sessions add Neuropixels recordings from the same trials (International Brain Laboratory et al., 2025), which phase 2 will use.

## References

Akrami, A., Kopec, C. D., Diamond, M. E., & Brody, C. D. (2018). Posterior parietal cortex represents sensory history and mediates its effects on behaviour. _Nature, 554_(7692), 368–372. https://doi.org/10.1038/nature25510

Ashwood, Z. C., Roy, N. A., Stone, I. R., International Brain Laboratory, Urai, A. E., Churchland, A. K., Pouget, A., & Pillow, J. W. (2022). Mice alternate between discrete strategies during perceptual decision-making. _Nature Neuroscience, 25_(2), 201–212. https://doi.org/10.1038/s41593-021-01007-z

Busse, L., Ayaz, A., Dhruv, N. T., Katzner, S., Saleem, A. B., Schölvinck, M. L., Zaharia, A. D., & Carandini, M. (2011). The detection of visual contrast in the behaving mouse. _Journal of Neuroscience, 31_(31), 11351–11361. https://doi.org/10.1523/JNEUROSCI.6689-10.2011

Findling, C., Hubert, F., International Brain Laboratory, Acerbi, L., Benson, B., Benson, J., et al. (2025). Brain-wide representations of prior information in mouse decision-making. _Nature, 645_(8079), 192–200. https://doi.org/10.1038/s41586-025-09226-1

Freeman, J. B., & Ambady, N. (2010). MouseTracker: Software for studying real-time mental processing using a computer mouse-tracking method. _Behavior Research Methods, 42_(1), 226–241. https://doi.org/10.3758/BRM.42.1.226

International Brain Laboratory, Aguillon-Rodriguez, V., Angelaki, D., Bayer, H., Bonacchi, N., Carandini, M., et al. (2021). Standardized and reproducible measurement of decision-making in mice. _eLife, 10_, e63711. https://doi.org/10.7554/eLife.63711

International Brain Laboratory, Angelaki, D., Benson, B., Benson, J., Birman, D., Bonacchi, N., et al. (2025). A brain-wide map of neural activity during complex behaviour. _Nature, 645_(8079), 177–191. https://doi.org/10.1038/s41586-025-09235-0

Kalhan, S., Magnard, R., Zhang, Z., Cheng, Y., & Janak, P. H. (2026). Uncertainty and reward histories have distinct effects on decisions after wins and losses. _Scientific Reports, 16_, 6795. https://doi.org/10.1038/s41598-026-37554-3

Kepecs, A., & Mainen, Z. F. (2012). A computational framework for the study of confidence in humans and animals. _Philosophical Transactions of the Royal Society B, 367_(1594), 1322–1337. https://doi.org/10.1098/rstb.2012.0037

Kepecs, A., Uchida, N., Zariwala, H. A., & Mainen, Z. F. (2008). Neural correlates, computation and behavioural impact of decision confidence. _Nature, 455_(7210), 227–231. https://doi.org/10.1038/nature07200

Kiani, R., Corthell, L., & Shadlen, M. N. (2014). Choice certainty is informed by both evidence and decision time. _Neuron, 84_(6), 1329–1342. https://doi.org/10.1016/j.neuron.2014.12.015

Lak, A., Costa, G. M., Romberg, E., Koulakov, A. A., Mainen, Z. F., & Kepecs, A. (2014). Orbitofrontal cortex is required for optimal waiting based on decision confidence. _Neuron, 84_(1), 190–201. https://doi.org/10.1016/j.neuron.2014.08.039

Lak, A., Hueske, E., Hirokawa, J., Masset, P., Ott, T., Urai, A. E., Donner, T. H., Carandini, M., Tonegawa, S., Uchida, N., & Kepecs, A. (2020a). Reinforcement biases subsequent perceptual decisions when confidence is low, a widespread behavioral phenomenon. _eLife, 9_, e49834. https://doi.org/10.7554/eLife.49834

Lak, A., Okun, M., Moss, M. M., Gurnani, H., Farrell, K., Wells, M. J., Reddy, C. B., Kepecs, A., Harris, K. D., & Carandini, M. (2020b). Dopaminergic and prefrontal basis of learning from sensory confidence and reward value. _Neuron, 105_(4), 700–711.e6. https://doi.org/10.1016/j.neuron.2019.11.018

Pouget, A., Drugowitsch, J., & Kepecs, A. (2016). Confidence and certainty: Distinct probabilistic quantities for different goals. _Nature Neuroscience, 19_(3), 366–374. https://doi.org/10.1038/nn.4240

Redish, A. D. (2016). Vicarious trial and error. _Nature Reviews Neuroscience, 17_(3), 147–159. https://doi.org/10.1038/nrn.2015.30

Resulaj, A., Kiani, R., Wolpert, D. M., & Shadlen, M. N. (2009). Changes of mind in decision-making. _Nature, 461_(7261), 263–266. https://doi.org/10.1038/nature08275

Roy, N. A., Bak, J. H., International Brain Laboratory, Akrami, A., Brody, C. D., & Pillow, J. W. (2021). Extracting the dynamics of behavior in sensory decision-making experiments. _Neuron, 109_(4), 597–610.e6. https://doi.org/10.1016/j.neuron.2020.12.004

Song, J.-H., & Nakayama, K. (2009). Hidden cognitive states revealed in choice reaching tasks. _Trends in Cognitive Sciences, 13_(8), 360–366. https://doi.org/10.1016/j.tics.2009.04.009

Urai, A. E., de Gee, J. W., Tsetsos, K., & Donner, T. H. (2019). Choice history biases subsequent evidence accumulation. _eLife, 8_, e46331. https://doi.org/10.7554/eLife.46331
