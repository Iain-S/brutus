# Recent-Root Hint Ablation Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Measure whether the explicit last-root hint makes the model repeat the previous candidate on a frozen, audited Tarraco state.

**Architecture:** Add an opt-in flag to the local successor harness that skips only `bind_recent_history`. Preserve the current default and teach the independent audit to reconstruct either request from recorded run metadata.

**Tech Stack:** Python, existing PydanticAI successor harness, native Julius Gym DLL, local model.

**Spec:** `docs/superpowers/specs/2026-12-02-recent-root-hint-ablation-design.md`

## Global Constraints

- Keep all 57 legal roots and their full lossless forecast values.
- Keep temperature 0.7, 256 output tokens, indexed candidate JSON schema, and the existing model.
- Use exactly one model call in the no-hint arm; do not retry or salvage.
- Preserve native legality, exact 800-tick delivery, independent replay, and successor audit gates.
- Historical run metadata without a hint flag must audit as hint enabled.

## Review Focus

- Default mode remains byte-equivalent to the prior history-bound request.
- Ablation mode changes only the system-message suffix; user prompt and candidate order remain identical.
- Independent audit rejects a run whose recorded flag disagrees with the reconstructed request.
- The opt-out is explicit in run metadata and cannot silently become the new default.
- A model choice is not treated as progress until native replay and audit pass.

### Task 1: Pin the request toggle with a failing test

**Files:**
- Modify: `runs/native_order_successor.py`
- Create: `runs/test_recent_root_hint.py`

- [x] Test that omitted configuration retains the audited root hint.
- [x] Test that `include_recent_history=False` returns the same request except for the exact system suffix.
- [x] Run the focused test and confirm it fails because the option is unsupported.

### Task 2: Add opt-in history omission and audit binding

**Files:**
- Modify: `runs/native_order_successor.py`
- Modify: `runs/audit_native_successor.py`

- [x] Add `include_recent_history=True` to the binding helper and a `--omit-recent-history` CLI flag.
- [x] Record the setting in run configuration; default old runs to enabled during audit.
- [x] Make the auditor reconstruct the request using the recorded setting and assert its run configuration schema.
- [x] Run the focused test and existing indexed-choice checks.

### Task 3: Run the controlled no-hint fork

**Files:**
- Use: audited decision-71 source and verified decision-72 prepared case.
- Update: `docs/PLANNER_RESULTS.md`

- [x] Run one no-hint indexed successor from the exact decision-72 base.
- [x] Inspect the selected root and deliver only its 800 native ticks.
- [x] Independently replay and audit the resulting archive.
- [x] Compare against the already audited hinted decision-72 result; record limits and whether the alternate branch merits continuation. Decision 73 continued the no-hint fork; theater was selected again, with no additional objective progress. Further work should improve grounded objective comparisons rather than repeat this call unchanged.
