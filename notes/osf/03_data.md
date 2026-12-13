# Data

## Source

All data come from the IBL public database (`openalyx.internationalbrainlab.org`), read with the ONE API.

| Object | Fields used |
|---|---|
| `alf/_ibl_trials.*` | `contrastLeft`, `contrastRight`, `probabilityLeft`, `choice`, `feedbackType`, `stimOn_times`, `goCue_times`, `firstMovement_times`, `response_times`, `feedback_times`, `rewardVolume`, `intervals` |
| `alf/_ibl_wheel.*` | `timestamps`, `position` |
| Alyx `subjects` | `sex` of each mouse |

## Sessions

The sample is every session in the index of the IBL Brain-Wide Map data release, identified by its ONE tag `Brainwidemap`. The release page describes 459 Neuropixels sessions from 139 mice in 12 laboratories (699 probe insertions); the index listed 480 sessions from 143 mice when the list was built in December 2026. Notebook 01 takes every session in the index, one row per session; sessions whose trial or wheel data cannot be found are left out and listed with the reason in `extraction_failures.csv`. In the first extraction (12 December 2026), 17 of the 480 sessions were not served by the public database ('No Session matches the given query'), leaving 463 sessions from 139 mice (94 male, 45 female by the subject records) and 298,450 trials, of which 297,285 were go trials. The real run of 13 December 2026 extracted all 463. The list is written once to `results/data/sessions.csv` and read from there in every later run, so later changes to the release cannot change the sample unnoticed.

These are recording sessions of trained mice, mostly in the biased-block phase of the task. Results apply to this population, not to mice in training.

## Trial table

Notebook 01 builds one row per trial from the `alf` objects of each session. The trials and wheel objects are usually in the `alf` collection and in some sessions in a task collection (`alf/task_00`, …); the notebook finds which collection holds them, prefers `alf`, and records the choice per session in `sessions.csv`. Every field of a row and the wheel trace used for it belong to the same trial, and rows keep their order within the session. Derived columns:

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

The numbers excluded are in `results/data/key_numbers.csv`, `results/features/latency_window.csv` and the `facts_03.json` / `facts_04.json` files. In the real run, the Part A analysis set kept 213,361 of the 297,285 go trials: the latency window removed 83,908, missing wheel features 16, and no session fell below 50 trials. Parts B and C had 296,055 pairs (243,728 after wins, 52,327 after losses), of which 212,836 had a previous-trial hesitation score.

## Download

Notebook 01 loads the index of the release once (`one.load_cache(tag="Brainwidemap")`), so that looking up each session's files does not need a database request; the public server limits how many requests a client can make. A session missing from the index is looked up in the database instead. Data files are then downloaded per session, with a short pause between sessions. Five sessions spread over the list (different mice) are tried first; if all of them fail, the notebook stops and prints their errors, because that points to a setup problem rather than to single sessions.


## Wheel polarity

The release notes report that the wheel polarity of some sessions was corrected in 2025. The hesitation features do not depend on the sign of the wheel, and the wheel-direction check in notebook 01 is made session by session in either sign; sessions whose sign is opposite to the majority are counted in `key_numbers.csv` and listed in `wheel_check.csv`.
