# Native Terminal Forecasts Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Keep all legal roots in the native menu when one reaches a verified native win or defeat before tick 4,800.

**Architecture:** Root preparation records only real actions and real checkpoints, plus a terminal endpoint for a native win/loss. Independent replay reproduces those actions and verifies that endpoint. The lossless indexed menu carries terminal tick/status while holding terminal metrics at later comparison horizons.

**Tech Stack:** Python, Gymnasium `ctypes` wrapper, native Julius DLL, JSON run archives, compact indexed menu.

**Spec:** `docs/superpowers/specs/2026-12-04-native-terminal-forecasts-design.md`

## Global Constraints

- Preserve every legal root and the 800, 1,600, and 4,800 comparison horizons.
- Accept early completion only for `terminated=true`, `truncated=false`, status `won` or `lost`.
- Keep the native DLL, game rules, 800-tick delivery, indexed response schema, and 7,808-token cap unchanged.
- Preserve unrelated staged and unstaged work.

## Review Focus

- A loss exactly on an 800-tick checkpoint: that checkpoint must carry the terminal status and no later checkpoint may exist.
- A terminal event between checkpoints: the exact action row and endpoint must be retained without fabricated padding.
- An early stop without native termination, a truncation, or a failed action: the branch must still fail validation.
- A terminal wait branch: the comparison baseline must carry its own terminal tick/status and endpoint metrics.
- A nonterminal 4,800-tick branch: existing artifacts and comparison values remain unchanged.

---

### Task 1: Define terminal branch rules and focused checks

**Files:**
- Create: `runs/native_terminal_forecasts.py`
- Create: `python/test_native_terminal_forecasts.py`
- Modify: `runs/compact_menu_pilot.py`

**Interfaces:**
- Add a small pure helper that classifies branch rows from `(status, ticks, terminated, truncated, horizon)` and returns whether the branch is a complete horizon or valid native terminal.
- The helper rejects every other short branch.

- [x] Write focused checks for full-horizon completion, terminal win/loss at exact and non-grid ticks, truncation, and nonterminal early stop.
- [x] Run the checks red before adding the helper, then implement the pure helper with the exact accepted statuses.
- [x] Run focused classification, checkpoint, and indexed-codec checks (12 passed).

### Task 2: Capture terminal endpoints during root preparation

**Files:**
- Modify: `runs/compact_menu_pilot.py`
- Modify: `runs/audit_native_order.py` inventory expectations

**Interfaces:**
- `prepare_case(...)` records branch `status`, `ticks`, reached regular checkpoints, and `terminal_endpoint` for valid early win/loss branches.
- `forecast_inventory(case)` includes only checkpoint files that exist and includes a terminal endpoint file when the branch is terminal.

- [x] Add checks rejecting nonterminal short forecasts, truncation, and invalid terminal statuses.
- [x] Update preparation to stop at the native terminal row, save its endpoint, then verify rollback.
- [x] Keep complete 4,800-tick branches in their existing action and checkpoint layout.
- [x] Inspect D166: 34 roots retained; two market branches end in defeat at tick 4,533 with five checkpoints each.

### Task 3: Independently replay terminal branches

**Files:**
- Modify: `runs/replay_order_forecasts.py`
- Modify: `runs/audit_native_order.py`

**Interfaces:**
- Replay expects exactly the recorded branch length, verifies every action/reward/message/terminal flag, checks every reached 800-tick checkpoint, and verifies the terminal endpoint and native victory state.
- Receipt records terminal tick/status and pins the terminal endpoint artifact.

- [x] Add replay-shape validation for exact terminal endings and invalid early endings.
- [x] Implement variable-length replay only for valid terminal branches; retain strict 4,800-step checks for nonterminal branches.
- [x] Update receipt verification to derive expected checkpoint and terminal artifacts from `case.json`.
- [x] Independently replay all 34 D166 forecasts successfully.

### Task 4: Expose terminal outcomes in the indexed menu

**Files:**
- Modify: `runs/compact_menu_pilot.py`
- Modify: `runs/compact_menu_codec.py`
- Modify: `runs/compact_menu_codec_v3.py`
- Modify: `runs/compact_menu_codec_v4.py`
- Modify: `runs/native_order_successor.py`
- Modify: `runs/audit_native_order.py`
- Modify: `runs/audit_native_successor.py` if its exact menu reconstruction requires an update

**Interfaces:**
- Add ordered top-level `terminal_outcomes` entries `{id, ticks, status}` for terminal legal roots.
- At each comparison horizon, use its reached checkpoint or, after terminal, the terminal endpoint. The system prompt states the absorbing terminal convention.
- Keep candidate index order and JSON response schema unchanged.

- [x] Add codec checks for complete and malformed terminal metadata.
- [x] Implement lossless terminal metadata encoding/decoding and endpoint-backed horizon values.
- [x] Rebuild and compare the exact expected indexed request in the independent auditor.
- [x] Verify D166 request used 4,926 tokens, below the 7,808-token cap.

### Task 5: Resume and audit D166

**Files:**
- Modify after evidence: `docs/PLANNER_RESULTS.md`
- Modify after evidence: `docs/PLANNER_TODO.md`

- [x] Retry decision 166 from the audited D165 run, with all 34 legal roots and the unchanged 4,800-tick maximum.
- [x] Confirm both market roots are represented with native defeat at tick 4,533 and exact endpoint metrics.
- [x] Require schema-valid model output, exactly 800 delivered ticks, independent native replay, and independent successor audit.
- [x] Record outcomes and evidence paths in the planner docs while preserving unrelated work.

