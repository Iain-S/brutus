# Compact Housing Recovery Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Keep a grounded housing expansion candidate available when the large starter strip does not fit, using only engine-valid homes along entry-connected roads.

**Architecture:** Preserve `starter_plan` as the preferred `expand_housing` macro. On its placement failure, generate up to six one-tile homes by repeatedly rebuilding the map view and using the existing `building_plan` inside a snapshot; restore the snapshot before normal candidate preview. No C API or action schema changes.

**Tech Stack:** Python 3.13, Gymnasium ctypes wrapper, existing native planner and snapshot API.

**Spec:** `docs/superpowers/specs/2026-12-01-compact-housing-recovery-design.md`

## Review Focus

- Existing starter plan still wins whenever it is feasible.
- Every fallback home is adjacent to an entry-connected road and placed once.
- Planning snapshots restore all map and simulation state.
- A failed native placement does not create a partial legal root.
- The 128-action, fresh-forecast, strict-schema, one-call, 800-tick, replay, and audit gates remain unchanged.

### Task 1: Add focused fallback controls

**Files:**
- Modify: `python/test_baseline_planning.py`
- Modify: `python/test_planner.py`

- [x] Add synthetic geometry coverage for up to six connected housing placements and unique sites.
- [x] Add fallback selection coverage: full starter plan remains preferred; compact plan is used only after its placement failure.
- [x] Add snapshot restoration and no-feasible-home coverage.
- [x] Run focused tests and confirm the new fallback tests fail before implementation.

### Task 2: Implement bounded compact housing planning

**Files:**
- Modify: `python/julius_gym/planner.py`

- [x] Implement `compact_housing_plan(env, mission, radius, max_homes=6)` using fresh map reads, `building_plan(..., A.BUILD_HOUSING, 1)`, native `step_at`, and snapshot restoration.
- [x] Add the starter-first fallback under the existing `expand_housing` proposal.
- [x] Run focused tests and confirm every placement and rollback control passes.

### Task 3: Validate against decision 69's crowded state

**Files:**
- Use: `runs/prepare_a_continuation.py`, forecast replay, `runs/native_order_successor.py`, `runs/replay_native_successor.py`, `runs/audit_native_successor.py`.

- [x] Prepare a fresh decision from the audited decision 69 endpoint; confirm `expand_housing` is available only if every macro action passes the Gym preview.
- [x] Inspect its forecast against population 2,500 and the culture, prosperity, peace, and favor goals; continue only while a plausible incremental route remains.
- [x] Run mock validation, exactly one indexed model call, independent native replay, and successor audit.
- [x] Record decisions, selected roots, endpoint metrics, and remaining blockers in the campaign log.

**Outcome:** The compact fallback is legal and initially forecast population 215
from 205, but later forecasts showed no sustained growth. The audited model
choices built a temple and forum district; no victory occurred. By decision 72,
the best 4,800-tick population forecast fell to 193, the housing branch to 189,
and food, water, farmland and worker-housing recovery roots were unavailable.
See `docs/PLANNER_RESULTS.md` for run archives and the full blocker list.

**Execution notes:** Preserve staged model artifacts and the unrelated `BRUTUS.md` edit. Commit only the spec, plan, planner, focused tests, and campaign documentation when the resulting recovery action is validated.
