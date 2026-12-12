# Ultimatum Game

![Maturity: draft](https://img.shields.io/badge/Maturity-draft-64748b?style=flat-square&labelColor=111827)

| Field | Value |
|---|---|
| Name | Ultimatum Game |
| Version | v0.3.1-dev |
| URL / Repository | https://github.com/TaskBeacon/T000023-ultimatum-game |
| Short Description | Responder-side accept/reject decisions for fairness-manipulated preset point allocations. |
| Created By | TaskBeacon |
| Date Updated | 2026-12-12 |
| PsyFlow Version | 0.1.9 |
| PsychoPy Version | 2025.1.1 |
| Modality | Behavior |
| Language | Chinese |
| Voice Name | zh-CN-YunyangNeural (disabled) |

## 1. Task Overview

This task implements a responder-side Ultimatum Game with three fairness levels (`fair`, `unfair`, `very_unfair`). On each trial, participants observe a proposer/responder split and choose whether to accept or reject the offer.

Accepting yields the displayed responder share. Rejecting or timing out yields zero earnings for that trial. The task records condition, response key, response time, accepted/rejected status, per-trial earnings, and cumulative earnings.

No partner is connected. Participants are told that offers are preset. For each block, acceptance is the number of accepted offers divided by accepted plus rejected offers. An em dash indicates zero valid decisions. Both parties earn zero after rejection or omission. The responder and proposer point totals for a given trial are earned and proposer_earned. The responder running sum is total_earned. Use run_mode and subject_id to identify the session type and participant. Schedule IDs are local to a block, so join by trial_id within a session.

## 2. Task Flow

![Task Flow](task_flow.png)

### Block-Level Flow

| Step | Description |
|---|---|
| 1. Schedule trials | `Controller.prepare_block(...)` creates balanced `fair/unfair/very_unfair` offer sequences and shuffles order within each block. |
| 2. Execute trials | `BlockUnit(...).run_trial(...)` runs trial-level offer/decision logic. |
| 3. Block summary | Acceptance rate and block earnings are displayed. |
| 4. Final summary | Cumulative earnings and final metrics are displayed. |

### Trial-Level Flow

| Step | Description |
|---|---|
| Offer cue | Neutral pre-offer prompt is shown (`offer_cue`). |
| Pre-decision fixation | Central fixation before decision screen. |
| Offer decision | Offer panel displays proposer/responder shares; participant chooses accept (`F`) or reject (`J`) within a fixed response window. |
| Decision confirmation | Selected action (`accept`, `reject`, or `timeout`) is shown. |
| Payoff feedback | Trial payoff and cumulative total are shown. |
| Inter-trial interval | Fixation before next trial. |

### Controller Logic

| Component | Description |
|---|---|
| Offer balancing | Conditions are balanced and randomized per block. |
| Outcome calculation | Maps accept/reject/timeout to trial payoff (`responder_share` or `0`). |
| Aggregation | Tracks acceptance rate and cumulative earnings. |

### Other Logic

| Logic | Description |
|---|---|
| Timeout policy | Timeouts earn zero. Both accepted and rejected are false. Exclude timeouts from the acceptance denominator and from RT analyses. |
| Trigger policy | Condition-specific onset triggers for offer-cue/pre-decision-fixation/offer-decision plus global block/experiment markers. |
| Runtime context phases | `offer_cue`, `pre_decision_fixation`, `offer_decision`, `decision_confirmation`, `payoff_feedback`, `inter_trial_interval`. |

## 3. Configuration Summary

### a. Subject Info

| Field | Meaning |
|---|---|
| `subject_id` | Participant identifier. |
| `subname` | Participant name token. |
| `age` | Participant age. |
| `gender` | Participant gender. |

### b. Window Settings

| Parameter | Value |
|---|---|
| `size` | `[1280, 720]` |
| `units` | `pix` |
| `screen` | `0` |
| `bg_color` | `gray` |
| `fullscreen` | `false` |
| `monitor_width_cm` | `35.5` |
| `monitor_distance_cm` | `60` |

### c. Stimuli

| Name | Type | Description |
|---|---|---|
| `instruction_text` | text | Task instructions and key mapping in Chinese (`font: SimHei`). |
| `offer_cue` | text | Neutral pre-offer cue. |
| `offer_panel` | text | Offer split display (`proposer_share`, `responder_share`). |
| `decision_accept/reject/timeout` | text | Decision confirmation messages. |
| `payoff_feedback` | text | Trial and cumulative earnings summary. |
| `fixation` | text | Center fixation marker for pre-decision and ITI phases. |
| `block_break`, `good_bye` | text | Between-block and final summary screens. |

### d. Timing

| Phase | Duration |
|---|---|
| offer_cue | 0.5 s |
| pre_decision_fixation | 0.6 s |
| offer_decision | 2.0 s |
| decision_confirmation | 0.6 s |
| payoff_feedback | 1.0 s |
| iti | 0.8 s |

### e. Triggers

| Trigger Group | Codes |
|---|---|
| Experiment | `exp_onset=1`, `exp_end=2` |
| Block | `block_onset=10`, `block_end=11` |
| Condition offer cue | `fair=20`, `unfair=21`, `very_unfair=22` |
| Condition pre-decision fixation | `fair=23`, `unfair=24`, `very_unfair=25` |
| Condition offer decision onset | `fair=30`, `unfair=31`, `very_unfair=32` |
| Decision events | `decision_response=50`, `decision_timeout=51`, `decision_confirmation_onset=52` |
| Outcome/pacing | `payoff_feedback_onset=53`, `iti_onset=60` |

### f. Adaptive/Controller

| Item | Value |
|---|---|
| Task seed (task.overall_seed) | `23023` |
| Offer profiles | `fair: 5/5`, `unfair: 7/3`, `very_unfair: 9/1` |
| Block scheduler | Balanced condition counts, randomized trial order |
| Running state | Cumulative earnings and per-condition trial history |

## 4. Methods (for academic publication)

Participants completed a responder-side Ultimatum Game in which each trial presented a preset ten-point split between proposer and responder. Fairness was manipulated across three offer classes, and participants made binary accept/reject decisions under fixed deadlines.

Behavioral outcomes were quantified using acceptance rate, response latency, and earnings trajectories across fairness conditions. Accept decisions yielded the offered responder share, while reject or timeout decisions yielded zero payoff.

The supplied configuration uses mock triggers. Hardware synchronization and real incentives are outside this behavioral setup.
