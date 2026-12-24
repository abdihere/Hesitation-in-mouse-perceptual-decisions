# Measures

## Neural activity

For each included unit and trial, the number of spikes in a fixed window aligned to a trial event. The windows follow the Brain-Wide Map and its companion paper where possible (International Brain Laboratory et al., 2025; Findling et al., 2025).

| Window | Alignment | Used for |
|---|---|---|
| **Pre-movement** | [−100, 0] ms before the first wheel movement (`firstMovement_times`) | N1, N2, control P2 |
| **ITI** | [−600, −100] ms before stimulus onset (`stimOn_times`) of trial *t* | N3 (activity between trial *t − 1* and trial *t*) |
| **Stimulus** | [0, 100] ms after stimulus onset | control P1 |

![Spike-count windows and the cross-condition decoding design](../figures/P2_windows_and_design.png)

*Figure P1. (a) The windows on a trial timeline (not to scale). (b, c) Cross-condition decoding, explained under [Analysis](05_analysis.md).*

In the pre-movement window the wheel has not yet moved by definition, but on trials with a latency under 100 ms the window starts before stimulus onset. A pair enters N3 only if its ITI window starts after the previous trial's stimulus was turned off (`stimOff_times` of trial *t − 1*), so that the previous stimulus is not on the screen during the window; the number of pairs left out by this rule is reported. Before the stimulus appears, the mouse has to hold the wheel still for a quiescence period (International Brain Laboratory et al., 2025); wheel movement within the ITI window is measured from the wheel trace and reported per session.

**Preprocessing.** Units with no spike in the window on more than 95 % of the trials of a test are dropped from that test. Then, within the session and per unit, the spike counts are regressed on the covariates of the test (below) by a Poisson regression (log link, with a very small ridge penalty for numerical stability), and the Pearson residuals are the decoder input. Removing the covariates from the activity keeps the decoder from reaching the target through them; removing them as multiplicative effects on the firing rate, which is how neurons usually combine them, also removes the products of covariates (such as stimulus × choice) that a linear removal on any other scale would leave behind. Every decoding test also removes slow changes over the session: cosine functions of trial order, with periods from twice the number of trials down to 50 trials, are added to its covariates, for the activity and for the targets. Engagement and satiety drift over a session, and so does the firing of many units; such drifts are not trial-by-trial coding, and the imposter null matches them poorly, because a session's own trials run to its end while an imposter's are the first trials of a longer session ([Analysis](05_analysis.md)). In the cross-condition tests (N2, N3a) the regression is fitted on the training folds only ([Analysis](05_analysis.md)). The encoding models use square-root-transformed, z-scored counts.

## Behavioural variables

All behavioural variables are those of phase 1 ([Phase 1 measures](../phase1/04_measures.md)), recomputed on the trial set of each test.

| Variable | Definition |
|---|---|
| **Wheel-hesitation rank** | mean of the within-session percentile ranks of wheel reversals and excess path (stimulus onset → response) |
| **Latency rank** | within-session percentile rank of first movement − stimulus onset |
| **Stimulus** | stimulus side × contrast level (10 categories); a covariate of N2, so that any coding of the stimulus is removed |
| **Latency decile** | the latency rank in ten steps (categorical), used as a covariate so that any shape of latency coding is removed |
| **History consistency** | how many of trials *t − 2* to *t − 6* had the same choice as trial *t − 1* (0–5, categorical), and how many of trials *t − 7* to *t − 16* (0–10, numeric) |
| **Choice history** | mean of the choices (left −1, right +1, none 0) over trials *t − 1* to *t − 10* and over *t − 11* to *t − 20* (numeric) |
| **Log latency** | natural log of the latency; with the latency decile, a covariate of N1 and N2 |
| **Previous outcome** | outcome of trial *t − 1*: rewarded, not rewarded, or none (no go trial with feedback before *t*); categorical |
| **Outcome** | error (1) or correct (0) |
| **Stay / shift** | the choice on trial *t* equals / differs from the choice on *t − 1* |
| **Previous contrast** | contrast level of trial *t − 1*, coded 0–4 (0, 6.25, 12.5, 25, 100 %) |
| **Contrast level, block prior** | categorical (5 and 3 levels) |

## Targets and covariates of each test

| Test | Trials | Target | Covariates removed from activity (and from continuous targets) | Condition for cross-condition decoding |
|---|---|---|---|---|
| **N1** | Part A trial set | wheel-hesitation rank | stimulus (side × contrast), choice, outcome, block prior, latency decile, log latency, previous outcome | — |
| **N2** | Part A trial set | outcome | stimulus (side × contrast), block prior, latency decile, log latency, previous outcome, choice (fitted on the training folds) | stimulus side |
| **N3a** | Part B pairs, after wins / after losses | stay | block prior on *t*, previous contrast, history consistency, choice history, choice on *t*, previous choice (fitted on the training folds) | previous choice |
| **N3b** | Part B pairs, after wins / after losses | previous contrast (0–4) | block prior on *t*, previous choice, previous stimulus side, stay, previous wheel-hesitation rank (the median rank, with an indicator, where the previous trial has none) | — |
| **N3c** (secondary) | Part C pairs | previous wheel-hesitation rank | previous contrast level, previous stimulus side, previous choice, previous outcome, block prior on *t*, stay | — |
| **P1** (control) | Part A trial set | stimulus side | contrast level, block prior | — |
| **P2** (control) | Part A trial set | choice | contrast level, block prior | — |

The outcome is the interaction of the stimulus side and the choice, and stay is the interaction of the previous choice and the choice. N2 and N3a therefore remove the two main effects, fitted on the training folds, and then require the decoder to generalise across the condition ([Analysis](05_analysis.md)). The history consistency and the choice history are covariates of N3a because a strong history makes staying more likely whatever its side, so activity that carries the prior (its side and, through non-linear coding, its strength) would otherwise predict staying in both conditions. The outcome is a covariate of N1, and the previous hesitation of N3b (as the previous contrast is of N3c), so that each test is about its own target: in the run of the pipeline on simulated session files with the real behaviour, a planted error signal was otherwise detected as N1 and a planted previous-hesitation signal as N3b, because errors and hesitation, and contrast and hesitation, go together in behaviour. Stay is a covariate of N3b and N3c because the decision to repeat depends on the previous contrast and hesitation (phase 1, Parts B and C): activity that carries the coming repeat decision would otherwise be read as a memory of the previous contrast. The previous outcome is a covariate of N1 and N2 because activity that carries the previous outcome would otherwise predict errors and hesitation through their dependence on the previous trial, which is not the signal asked about.

**Movement covariates (sensitivity analysis).** In sessions where the IBL video quality control passes, the whisker-pad motion energy and the paw speed in the same window are added to the covariates of N1 and N2.

## References

Findling, C., Hubert, F., International Brain Laboratory, Acerbi, L., Benson, B., Benson, J., et al. (2025). Brain-wide representations of prior information in mouse decision-making. _Nature, 645_(8079), 192–200. https://doi.org/10.1038/s41586-025-09226-1

International Brain Laboratory, Angelaki, D., Benson, B., Benson, J., Birman, D., Bonacchi, N., et al. (2025). A brain-wide map of neural activity during complex behaviour. _Nature, 645_(8079), 177–191. https://doi.org/10.1038/s41586-025-09235-0
