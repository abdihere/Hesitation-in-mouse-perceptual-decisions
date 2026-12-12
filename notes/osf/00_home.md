# Hesitation in mouse perceptual decisions

**Status:** Phase 1 (behaviour) — analysis pipeline ready, real run pending

## The project

In the International Brain Laboratory (IBL) task, a head-fixed mouse reports which side a visual grating appeared on by turning a wheel. Before committing, a mouse may start late, reverse the wheel or take a longer path than needed. The project studies this hesitation in two phases: first in behaviour, then in the neural recordings of the same sessions.

| Phase | Question | Status |
|---|---|---|
| **1 · Behaviour** | Does a movement-based hesitation score predict incorrect choices beyond the task variables, in the fitted mice and in held-out mice? | pipeline ready |
| **2 · Neural** | How does hesitation relate to neural activity in the same sessions? | planned |

## Phase 1 questions

|        | Question                                                                                                              | Role        |
| ------ | --------------------------------------------------------------------------------------------------------------------- | ----------- |
| **H1** | Is the hesitation score associated with the odds of an error after adjusting for contrast, prior strength and prior–stimulus incongruence? | primary     |
| **H2** | Does the score improve mouse-held-out error prediction over the task variables alone?                                   | primary     |
| **S1–S4** | Does the answer change with categorical contrast, with single components, without the latency cap, or without adjustment? | sensitivity |

The score is a behavioural proxy; phase 1 does not treat it as a measure of confidence.

## Data

- **Sessions:** 221 sessions from 95 mice: the sessions of the Neuromatch IBL tutorial dataset, a subset of the IBL Brain-Wide Map Neuropixels recordings.
- **Phase 1:** `alf` trials and wheel objects from the IBL public database (ONE API).
- **Sharing:** no IBL data are redistributed; the repository keeps checksums of the derived files.

## Pages

1. Background and rationale
2. Research questions and hypotheses
3. Data
4. Hesitation measures
5. Analysis plan
6. Sensitivity and validation
7. Contingencies, existing data and deviations
8. Reproducibility
9. Glossary
