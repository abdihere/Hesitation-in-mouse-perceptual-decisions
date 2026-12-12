# Data

## Source

All data come from the IBL public database (`openalyx.internationalbrainlab.org`), read with the ONE API.

| Object | Fields used |
|---|---|
| `alf/_ibl_trials.*` | `contrastLeft`, `contrastRight`, `probabilityLeft`, `choice`, `feedbackType`, `stimOn_times`, `goCue_times`, `firstMovement_times`, `response_times`, `feedback_times`, `rewardVolume`, `intervals` |
| `alf/_ibl_wheel.*` | `timestamps`, `position` |
| Alyx `subjects` | `sex` of each mouse |

## Sessions

The sample is the 221 sessions (95 mice) of the Neuromatch IBL tutorial dataset, which is drawn from the IBL Brain-Wide Map Neuropixels sessions. The tutorial's `sessions.pqt` has one row per probe insertion; notebook 01 keeps one row per session. The list is written once to `results/data/sessions.csv` and read from there in every later run.

These are recording sessions of trained mice, mostly in the biased-block phase of the task. Results apply to this population, not to mice in training.

## Trial table

Notebook 01 builds one row per trial from the `alf` objects of each session, so every field of a row and the wheel trace used for it belong to the same trial, and rows keep their order within the session. Derived columns:

| Column | Definition |
|---|---|
| `stim_side` | +1 if only `contrastRight` is filled, −1 if only `contrastLeft` is filled (also on 0 % trials); 0 if undecidable |
| `contrast` | the contrast on the stimulus side |
| `RT` | `firstMovement_times − stimOn_times` |
| `sex` | M, F, or U (unknown) |
| `wheel_net_sign` | sign of the wheel displacement between first movement and response (used for a check only) |

## Exclusions

**Part A** (notebook 03), in order: no-go trials and trials without valid feedback; latency outside 0.05–2 s; trials without a block prior or with an undecidable stimulus side; trials whose response window has fewer than 5 wheel samples; sessions with fewer than 50 remaining trials.

**Parts B and C** (notebook 04): a trial enters as a pair with its predecessor when both are go trials with valid feedback, a block prior and a defined stimulus side, and are consecutive in the session; sessions with fewer than 50 pairs are dropped. Part C further requires that the previous trial has a hesitation score (latency 0.05–2 s, wheel features available). No latency limit applies to the current trial in Parts B and C.

The numbers excluded are in `results/data/key_numbers.csv` and the `facts_03.json` / `facts_04.json` files after the real run.
