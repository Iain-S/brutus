# Positional Tarraco Decision 10 Implementation Plan

> **For agentic workers:** Use superpowers:executing-plans. Steps use checkbox syntax.

**Goal:** Run one fresh, schema-constrained native decision from the verified Tarraco tick-19,200 endpoint with the audited positional prompt and deliver no more than 800 verified native ticks.

**Architecture:** Parameterize the existing isolated successor runner and case preparer by decision ID while preserving decision 9 defaults and evidence. Prepare fresh decision-10 forecasts, pass an end-to-end mock/replay gate, then use one real Qwen call under the existing schema, usage, identity, binding, and native replay gates.

**Tech Stack:** Python, PydanticAI `NativeOutput`, Ollama OpenAI-compatible API, Gymnasium C API, existing forecast and replay auditors.

**Spec:** `docs/superpowers/specs/2026-11-30-positional-tarraco-decision-design.md`

## Global Constraints

- Do not use decision 9's request or response.
- Preserve all 55 legal roots, forecast data, native rules, and the exact candidate-only Pydantic output schema.
- Allow one real API attempt and at most 800 delivered native ticks; rejected usage or identity means zero ticks and no retry.
- Do not modify or stage unrelated `BRUTUS.md` or user model assets.

## Review Focus

- Decision-ID mismatch: generated `case.json`, prompt, config, host context, replay, and audit all identify decision 10.
- Freshness: the case base and complete action domain equal reconstructed A tick 19,200 state; every forecast branch has a fresh independent replay receipt.
- Context budget: actual `prompt_tokens` must be in 1..7,808 or response is rejected before execution.
- Mock/real separation: mock API counters and labels never count as real model evidence.
- Partial failure: zero-delivery replays pin all available call evidence without requiring absent execution artifacts.

---

### Task 1: Parameterize fresh decision preparation

**Files:**
- Modify: `runs/prepare_a_continuation.py`
- Test: `runs/check_positional_native_prompt.py`

**Interfaces:**
- `run(..., decision_id=9)` retains the existing decision-9 default and passes the selected ID to `prepare_case`.
- CLI adds `--decision-id` (integer, default 9).

- [x] Add a control proving the preparer defaults to decision 9 and parses explicit decision ID 10.
- [x] Run the new control and verify it fails before the parser is implemented.
- [x] Add the parameter and CLI option.
- [x] Run the focused control and verify it passes.

### Task 2: Parameterize the isolated successor and independent audit

**Files:**
- Modify: `runs/native_order_successor.py`
- Modify: `runs/audit_native_successor.py`
- Test: `runs/check_positional_native_prompt.py`

**Interfaces:**
- `run(..., decision_id=9)` retains existing behavior by default; the selected ID flows through metadata, case generation, fresh `decision_context`, host context, and Pydantic worker config.
- The independent auditor reads the expected decision ID from the run and requires equality across case, host context, frozen prompt, and config.

- [x] Add a red control proving decision 10 is accepted consistently while mismatches across run/case/config are rejected.
- [x] Run the control and verify it fails before the identity checker is implemented.
- [x] Parameterize the runner and auditor without changing the positional or output schema.
- [x] Run the focused control and preserve a check that decision 9 remains the default.

### Task 3: Prepare and mock-audit decision 10

**Files:**
- Use: `runs/prepare_a_continuation.py`, `runs/replay_order_forecasts.py`, `runs/native_order_successor.py`, `runs/replay_native_successor.py`, `runs/audit_native_successor.py`.
- Evidence: new ignored decision-10 case, mock run, replay, and audit.

- [x] Prepare a new case from the verified A run with decision ID 10 and independently replay all forecasts.
- [x] Run the positional successor in mock mode with that prepared case.
- [x] Independently replay and audit it; require zero real API calls, `model_evidence_verified: false`, and exact request/case ID agreement.

### Task 4: Make one fresh real model decision

**Files:**
- Use: the now-reviewed decision-10 runner, fresh certified case, and independently audited mock.
- Evidence: one ignored real run and its independent replay/audit.

- [ ] Verify no old native-order alias or model placement remains and the correct fresh alias identity passes before dispatch.
- [ ] Make exactly one request; do not retry any failure.
- [ ] If raw response, Pydantic output, candidate ID, usage (`prompt_tokens <= 7808`), identity, or request binding fails, deliver zero ticks and preserve the run for replay/audit.
- [ ] If all gates pass, deliver at most 800 ticks and compare every native primitive and the full checkpoint with the selected fresh forecast.
- [ ] Independently replay the entire source plus successor trace and audit six diagnostics, maps, resource state, and victory state.
- [ ] Record the result without claiming victory or policy improvement unless independently demonstrated.

### Task 5: Record and push the result

- [ ] Update both positional protocol docs with exact case/run/replay/audit IDs, usage, candidate acceptance, native state, and limitations.
- [ ] Run focused controls, `git diff --check`, and review `git status --short`.
- [ ] Commit and push only the authorized code and docs paths.

## Decision-10 preparation and mock gate

The fresh decision-10 case at `runs/tarraco/2026-11-30/prepare-positional-decision-10/case-00`
contains 55 roots and independently replayed six-month branches; its verified
forecast receipt inventory SHA-256 is
`cc23b170d812e391c4af9f6f0c0ab1b72c771f01c1cb178797c91e8dae1b6ed1`.
The decision-10 mock run
`runs/tarraco/2026-11-30/20261130T224204.095413Z_native-order-successor-harness_ec3ced43`
kept `case.json`, positional prompt, host context, and Pydantic config on ID 10.
It selected mock `wait`, delivered 800 idle ticks, and ended at tick 20,000
with population 252, treasury 5,585, culture 0, prosperity 4, favor 46, and no
victory. The replay at
`runs/tarraco/2026-11-30/20261130T224338.042307Z_native-successor-replay_d848bcb4`
verified the full trace and checkpoint. The independent audit passed with
`model_evidence_verified: false`, `model_policy: false`, and
`native_replay_verified: true`. This validates the new decision-ID path and
positional harness only; it is not a model decision or campaign progress.
