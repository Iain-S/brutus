# Positional Native Menu Implementation Plan

> **For agentic workers:** Use superpowers:executing-plans. Steps use checkbox syntax.

**Goal:** Validate the lossless positional native-menu format through an end-to-end mock successor run and independent native audit.

**Architecture:** Encode the existing compact table into a positional user payload and explicitly define its legend and null semantics in the system prompt. Keep the response schema, legal candidate IDs, native controller, and audit boundaries unchanged; include the codec source in the run's source closure.

**Tech Stack:** Python, PydanticAI `NativeOutput` mock transport, Gymnasium C API, existing replay/audit scripts.

**Spec:** `docs/superpowers/specs/2026-11-30-positional-native-menu-design.md`

## Global Constraints

- Retain all 55 legal roots and all native facts, macros, and forecasts.
- No real API call, retry, output repair, host ranking, or candidate filtering in this protocol.
- The Pydantic output remains one `candidate_id` constrained to the legal root enum.
- Preserve unrelated staged, unstaged, and ignored user work.

## Review Focus

- Field-order drift: exact round-trip against the archived user payload.
- Null or omitted series semantics: compare decoded form to the existing compact table and reject redundant or empty series.
- Bad positional indices/vector lengths: reject before inference or native action.
- Prompt/output split: system prompt explains the positional inputs; output enum and response body remain unchanged.
- Mock evidence confusion: independent audit must state `mock: true`, `model_policy: false`, zero API calls, and must not imply model selection.

---

### Task 1: Harden codec controls against the exact archived request

**Files:**
- Modify: `runs/check_compact_menu_codec_v2.py`
- Modify: `runs/compact_menu_codec_v2.py`
- Test fixture: `runs/tarraco/2026-11-30/20261130T110324.162607Z_native-order-successor_b47c7a00/case-00/call/request.body`

**Interfaces:**
- Consumes: `codec.encode(table)`, `codec.decode(packed)`, `codec.serialize(value)`.
- Produces: strict round-trip and malformed structure checks for a 55-root archived menu.

- [x] Add checks that malformed base/wait vector lengths, duplicate indices, and duplicate field aliases are rejected.
- [x] Run `& 'S:/Environments/brutus_env/python.exe' runs/check_compact_menu_codec_v2.py` and verify all five checks pass.
- [x] Run an offline archived-request comparison and verify decoded equality, 55 roots, and the 19,771→17,009 UTF-8-byte user-payload result.

### Task 2: Bind positional prompt to the existing successor runner

**Files:**
- Modify: `runs/native_order_successor.py`
- Modify: `runs/audit_native_successor.py` only if the existing auditor cannot verify the new recorded codec/prompt evidence.
- Include in source closure: `runs/compact_menu_codec_v2.py`.

**Interfaces:**
- Consumes: the existing `original.payload(case, 'B')` compact menu, the v2 codec, and certified forecast receipt.
- Produces: request `base_request` with positional JSON and explicit field-order/null semantics; unchanged `config['order']` and response `candidate_id` schema.

- [x] Add a red check proving decoded outgoing positional prompt equals the original compact table and the candidate order equals its root IDs.
- [x] Run the check and verify it fails before prompt integration with the missing `positional_request` helper.
- [x] Build the positional prompt from the compact table; decode and compare exact equality immediately before serialization; retain all candidate IDs and root order.
- [x] Extend the run source closure and archived source hashing to include the codec implementation.
- [x] Run request-generation checks and verify the output schema/domain is unchanged.

### Task 3: Validate one full positional mock and replay

**Files:**
- Use: `runs/native_order_successor.py`, `runs/replay_native_successor.py`, `runs/audit_native_successor.py`.
- Evidence: a new ignored `runs/tarraco/...native-order-successor-harness...` run and replay.

**Interfaces:**
- Consumes: certified tick-19,200 A lineage and its 55-root prepared case.
- Produces: one mock-only candidate, at most 800 native ticks, exact forecast checkpoint comparison, independently replayed final state.

- [x] Run the successor with `--mock` and the certified prepared case; verify zero real model API calls and the positional prompt is recorded and bound. The mock transport itself records one synthetic call/response.
- [x] Independently replay the resulting full trace and verify exact final state, six diagnostics, maps, and victory state.
- [x] Run the independent auditor; it reports `mock: true`, `model_policy: false`, `model_evidence_verified: false`, `evidence_independently_verified: true`, and no policy-improvement claim.

### Task 4: Record protocol result and next real-call gate

**Files:**
- Modify: `docs/superpowers/plans/2026-11-30-native-successor-decision.md`
- Modify: this plan's completed checkboxes.

- [x] Record mock run/replay/audit identifiers, request byte sizes, and exact native endpoint.
- [x] State that mock success validates the harness only. The 2,762-byte reduction gives a plausible budget margin, but only a real response's usage can prove it fits.
- [x] Run focused controls and review the modified paths before committing only the docs and authorized code paths.
- [x] Push the narrow commit without staging unrelated assets or `BRUTUS.md`.

## Positional mock outcome (2026-11-30)

The exact archived 55-root payload decoded without loss and serialized 2,762
bytes smaller. Five codec controls and three positional-prompt/audit-label
controls passed. A mock successor run from the independently verified A
tick-19,200 endpoint used the positional prompt (17,009 user bytes, 21,914
request-body bytes), preserved the reversed 55-ID output enum, and selected
the mock transport's fixed first root, `wait`. It delivered 800 idle ticks,
ending at tick 20,000 with population 252, treasury 5,585, culture 0,
prosperity 4, favor 46, and no victory. This outcome validates formatting,
binding, native delivery, and replay only; it provides no model-choice,
peaceful progress, or policy evidence.

Mock run: `runs/tarraco/2026-11-30/20261130T222222.783593Z_native-order-successor-harness_be395efe`.
Independent replay: `runs/tarraco/2026-11-30/20261130T222351.746436Z_native-successor-replay_03aaa078`.
Independent audit: `evidence_independently_verified: true`,
`native_replay_verified: true`, `model_evidence_verified: false`,
`model_policy: false`. The legacy audit initially rejected the changed system
prompt; after tracing the assertion, the positional table was decoded and
passed through its original full native-forecast checks, while the actual
positional prompt was independently rebuilt and compared first.

The separate positional mock protocol is complete. A later real decision must
use a new decision ID and freshly generated forecast receipt; it must not reuse
the exhausted decision-9 request or response.
