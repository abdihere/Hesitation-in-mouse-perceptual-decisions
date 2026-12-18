![Poster](./Poster.png)

**Abstract ID:** 690

**subject:** Cognition: Executive Function (Decision Making, Reasoning, Problem Solving)

**Presentation Type:** Poster

## Can Wheel-Movement Hesitation Predict Errors in Mouse Perceptual Decisions? A Cross-Validated IBL Reanalysis

**Submission Author:** Muhammad Abdi

Muhammad Abdi¹, Rosita Jamalzadeh², Pedram Hamidi Rad³, Zahra Ghazi⁴, Ali Aslefathi⁵

1. Department of Psychology, Faculty of Humanities, Tarbiat Modares University, Tehran, Iran
2. Department of Computer Sciences, Faculty of Mathematics and Computer Sciences, Amirkabir University of Technology, Tehran, Iran
3. Department of Chemistry, Faculty of Chemistry, Sharif University of Technology, Tehran, Iran
4. Department of Sciences, Faculty of Chemistry, University of Tehran, Tehran, Iran
5. Department of Cognitive Neuroscience, Faculty of Education and Psychology, University of Tabriz, Tabriz, Iran

**Background and Aim :** Before choosing, a mouse may pause, reverse its wheel movement, or take a longer-than-necessary path. These behaviors look like hesitation, but it is unclear whether they signal decision uncertainty or reflect movement control and fluctuations in engagement. In the International Brain Laboratory (IBL) visual decision-making task, contrast varies across trials and stimulus-side probabilities vary across blocks, allowing sensory difficulty and block priors to be considered separately. We asked whether a movement-based hesitation score improves prediction of incorrect choices once these task variables are accounted for. We evaluated a behavioral proxy rather than treating it as a direct measure of confidence.

**Methods :** We reanalyzed publicly available IBL behavioral recordings accessed through the ONE API. We used every session of the IBL Brain-Wide Map data release served by the public database: 298,450 trials from 463 sessions involving 139 mice. Head-fixed mice reported the side of a variable-contrast visual grating by turning a wheel while the probability of left/right stimulus presentation changed between blocks. Trial labels and wheel traces were read from the same session files, and checks confirmed in every session that feedback and wheel direction agreed with the recorded choice. After excluding invalid choices or feedback, movement latencies outside 50–2,000 ms, and trials lacking usable wheel traces, 213,361 trials remained; no session had fewer than 50 eligible trials. We constructed a within-session percentile-rank composite of stimulus-to-first-movement latency, wheel-direction reversals, and movement path exceeding net displacement. A binomial generalized linear model assessed error associations while controlling for absolute contrast, block-prior strength, and prior–stimulus incongruence, with mouse fixed effects and mouse-clustered standard errors. To assess generalization, we used five-fold cross-validation with mice held out, comparing logistic classifiers trained on task variables alone or with the hesitation score; mouse identifiers were excluded from both classifiers, and the AUC difference was given a 95% interval by resampling mice.

**Results :** The error rate among retained trials was 14.67%. After adjustment, a one-standard-deviation increase in hesitation was associated with higher odds of an error (odds ratio = 1.276, 95% confidence interval 1.219–1.337; mouse-clustered p < 0.001). The association held with contrast coded categorically, without the upper latency limit, and for each component alone (odds ratios 1.12–1.49); entered jointly, excess path carried most of it. The task-variable baseline achieved a mouse-held-out area under the receiver operating characteristic curve (AUC) of 0.782; including hesitation yielded an AUC of 0.790 (difference +0.0079, 95% CI +0.0046 to +0.0111).

**Conclusion :** Delayed and irregular movements carried information about errors beyond sensory difficulty and block priors, and this information generalized to mice not used for fitting, although the gain in discrimination was small. Hesitation thus behaves as expected of a behavioral correlate of decision uncertainty, but it is not a validated measure of confidence: movement control, changing engagement and trial history may shape the same movements. Separating these will require independently validated behavioral measures or computational models of uncertainty.

**Keywords :** Perceptual decision-making; Decision uncertainty; Wheel kinematics; Predictive validity; International Brain Laboratory; Mouse behavior
