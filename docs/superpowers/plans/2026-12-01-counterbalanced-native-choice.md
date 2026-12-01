# Counterbalanced Native Choice Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Run a strictly indexed native successor with the unchanged arm-B root set rotated by half its length, then independently verify that the returned index maps to the intended legal root.

**Architecture:** Add a small pure ordering helper and expose an explicit `rotate_half` presentation mode in the successor runner. Extend the independent auditor to reconstruct that permutation from certified roots and confirm the decoded prompt and response mapping. The existing native order remains the default.

**Tech Stack:** Python 3.13, PydanticAI NativeOutput, Ollama, Julius Gymnasium C API.

**Spec:** `docs/superpowers/specs/2026-11-30-indexed-native-choice-design.md`, “Follow-up experiment: rotate candidate presentation”.

## Global Constraints

- Preserve every legal root, native forecast, and macro attribute; change presentation order only.
- Keep the strict integer `candidate_index` output, 7,808 prompt-token cap, one model call, and 800 delivered ticks.
- Any gate failure delivers zero ticks; never retry or reuse the response.
- Keep source run and independent replay evidence pinned and auditable.

### Task 1: Deterministic root rotation

**Files:**
- Create: `runs/native_choice_order.py`
- Test: `runs/check_native_choice_order.py`

**Interfaces:**
- Produces `presented_ids(ids: list[str], mode: str) -> list[str]` and `reorder_table(table: dict, expected_ids: list[str], mode: str) -> tuple[dict, list[str]]`.
- Modes are exactly `native` and `rotate_half`; rotation is a left rotation by `len(ids) // 2`.

- [x] **Step 1: Write failing tests** for unchanged native order, odd/even half rotations, preservation of every unique root row, and rejection of duplicate or missing IDs.
- [x] **Step 2: Run the focused test and confirm the expected missing-function failures.**
- [x] **Step 3: Implement the pure helper with no mutation of its input table.**
- [x] **Step 4: Run the focused test and confirm all ordering cases pass.**

### Task 2: Bind rotated order to the native successor audit

**Files:**
- Modify: `runs/native_order_successor.py`
- Modify: `runs/audit_native_successor.py`
- Test: `runs/check_native_choice_order.py`

**Interfaces:**
- Runner accepts `presentation_order='native'` by default and `rotate_half` only when `output_mode='index'`.
- Run metadata and host context record the selected presentation order.
- Auditor derives expected IDs from arm-B roots, independently applies the specified rotation, rebuilds the exact request, and verifies response index to native root identity.

- [x] **Step 1: Add a mock-level audit fixture for `rotate_half` and assert the selected index resolves to the same row ID in the packed prompt, runner config, and certified legal roots.**
- [x] **Step 2: Run that test and confirm it fails because presentation mode is not recorded or reconstructed yet.**
- [x] **Step 3: Add the explicit runner option, apply the pure ordering helper before encoding, and record the order in run/host metadata.**
- [x] **Step 4: Extend the independent auditor to reconstruct and verify the rotated prompt and root mapping without relaxing any existing pin or delivery assertions.**
- [x] **Step 5: Run focused tests, prepare a fresh native forecast case, run mock validation, then make one real call and require independent replay plus successor audit.**
- [x] **Step 6: Record the selection and outcome as an order-bias observation; do not claim policy improvement from one run.**

**Result:** Six focused ordering tests pass and all three modified Python
modules compile. Decision 59's rotated index 39 resolved to
`add_temple_district_3` among 56 roots; independent evidence, model evidence,
resource identity, and native replay all verified. The result motivates a
short sequence of continued rotated-order observations, not a policy claim.
