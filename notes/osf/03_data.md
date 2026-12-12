# Data

## Source

All data come from the IBL public database (`openalyx.internationalbrainlab.org`), read with the ONE API. No other data are used.

| Object | Fields used |
|---|---|
| `alf/_ibl_trials.*` | `contrastLeft`, `contrastRight`, `probabilityLeft`, `choice`, `feedbackType`, `stimOn_times`, `goCue_times`, `firstMovement_times`, `response_times`, `feedback_times`, `rewardVolume`, `intervals` |
| `alf/_ibl_wheel.*` | `timestamps`, `position` |

## Sessions

The sample is the 221 sessions (95 mice) of the Neuromatch IBL tutorial dataset, which is drawn from the IBL Brain-Wide Map Neuropixels sessions. The tutorial's `sessions.pqt` has one row per probe insertion; notebook 01 keeps one row per session. The list is written once to `results/data/sessions.csv` and read from there in every later run.

These are recording sessions of trained mice, mostly in the biased-block phase of the task. Results apply to this population, not to mice in training.

## Trial table

Notebook 01 builds one row per trial from the `alf` objects of each session, so every field of a row, and the wheel trace used for it, belong to the same trial. Derived columns:

| Column | Definition |
|---|---|
| `stim_side` | +1 if only `contrastRight` is filled, −1 if only `contrastLeft` is filled (also on 0 % trials); 0 if undecidable |
| `contrast` | the contrast on the stimulus side |
| `RT` | `firstMovement_times − stimOn_times` |
| `wheel_net_sign` | sign of the wheel displacement between first movement and response (used for a check only) |

## Exclusions

Applied in notebook 03, in this order:

1. no-go trials (`choice` = 0) and trials without valid feedback;
2. latency outside 0.05–2 s;
3. trials without a block prior or with an undecidable stimulus side;
4. trials whose response window has fewer than 5 wheel samples;
5. sessions with fewer than 50 remaining trials.

The numbers excluded at each step are in `results/data/key_numbers.csv` and `results/analysis/real/facts_03.json` after the real run.
