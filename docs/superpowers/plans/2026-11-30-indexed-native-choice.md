# Indexed Native Choice Implementation Plan

> **For agentic workers:** Use superpowers:executing-plans. Steps use checkbox syntax.

**Goal:** Validate an indexed PydanticAI root choice over a lossless compact native menu, then use fresh, audited decisions to advance the native Tarraco campaign toward victory.

**Architecture:** Encode root entries and macros positionally while retaining each root ID and every native forecast. Replace the string-ID output enum with a strict integer `Literal` enum and map the accepted index to the certified root order on the host. Keep old `candidate_id` behavior selectable for prior-run audit compatibility.

**Tech Stack:** Python, PydanticAI `NativeOutput`, strict Pydantic model, Ollama OpenAI-compatible transport, Gymnasium C API, existing native forecast/replay/audit tools.

**Spec:** `docs/superpowers/specs/2026-11-30-indexed-native-choice-design.md`

## Global Constraints

- Use a new decision ID and newly replayed forecast evidence for each real request; never retry, reuse a response, or deliver an output rejected by a gate.
- Keep all 55 roots, native facts, macro values, and forecast outcomes lossless.
- Preserve no-retry behavior, the 7,808-token cap, identity checks, and the 800-tick native delivery cap.
- Preserve prior protocol compatibility and unrelated staged/unstaged work.

## Review Focus

- Index/order drift: exact equality among encoded root order, config order, schema integer range, and host index mapping.
- Presence-mask corruption: reject negative/out-of-range masks and any value count inconsistent with set bits.
- Strict integer typing: reject booleans, floats, negative indices, and indices equal to root count.
- Output object shape: require exactly `candidate_index` with no rationale or extra keys.
- Failure safety: invalid response or unsafe usage must deliver zero ticks and remain non-retryable.

---

### Task 1: Add the indexed lossless menu codec

**Files:**
- Create: `runs/compact_menu_codec_v3.py`
- Test: `runs/check_compact_menu_codec_v3.py`

**Interfaces:**
- `encode(table) -> packed_table`, `decode(packed_table) -> table`, `serialize(value) -> str`.
- Input/output are the current compact v2 keyed table; packed root rows are `[id, [presence_mask, present_macro_values], series]`.

- [x] Add failing round-trip, mask-boundary, count-mismatch, invalid-root-index, duplicate-field, and size controls.
- [x] Run the controls and verify expected failures before implementation.
- [x] Implement strict encoding/decoding with existing compact structural validation.
- [x] Run five codec controls; exact archived 55-root table round-tripped.

### Task 2: Add a strict indexed `NativeOutput` transport mode

**Files:**
- Modify: `runs/native_choice_transport.py`
- Test: `runs/check_native_index_transport.py`

**Interfaces:**
- Existing `native_json_choice` mode remains unchanged.
- New `native_json_index_choice` mode uses `Selection.candidate_index: Literal[tuple(range(len(order)))]` and the exact integer enum schema.
- `strict_raw` returns `{"candidate_index": n}` only when `type(n) is int` and `0 <= n < len(order)`.

- [x] Add failing controls for exact index schema, valid integer, bool, float, negative/out-of-range, missing/extra keys, and duplicate JSON keys.
- [x] Run controls to verify failure before transport mode is implemented.
- [x] Add indexed mode without changing legacy ID mode.
- [x] Run five index transport controls plus four legacy native-order guard controls; all pass.

### Task 3: Bind indexed payload and root mapping into the successor

**Files:**
- Modify: `runs/native_order_successor.py`
- Modify: `runs/audit_native_successor.py`
- Modify: `runs/check_positional_native_prompt.py`

**Interfaces:**
- Add `output_mode='candidate_id'` default and `--output-mode index`; decision-11 runs select index mode.
- Model output index maps through the exact ordered IDs into the existing native branch ID.
- Source closure pins the v3 codec and all changed transport/audit files.

- [x] Add failing checks for index/domain/order mismatch and decision ID/config agreement.
- [x] Build v3 prompt with explicit root-array order and macro-mask semantics; require exact table round trip before request.
- [x] Configure strict dynamic integer `Literal` output and map only the accepted index to a legal root ID.
- [x] Extend audit to reconstruct the expected v3 request, validate the index response and map, then run established forecast checks on the decoded table.
- [x] Run focused controls; legacy candidate-ID transport/default controls remain green.

### Task 4: Fresh indexed cases, mocks, and real requests

**Files:**
- Modify: `runs/prepare_a_continuation.py`
- Use: preparation, forecast replay, successor, native replay, and independent audit scripts.

- [x] Prepare decision ID 11 from the verified A tick-19,200 endpoint; certify all 55 fresh forecasts.
- [x] Run a decision-11 index-mode mock, independently replay and audit it.
- [x] Make exactly one real decision-11 request. It returned `candidate_index: 1` / `send_generous_gift`, but usage was 7,812 prompt tokens (limit 7,808), so the gate rejected it before delivery. Independent native replay and audit verified zero delivered ticks; the response was not reused.
- [x] Shorten only redundant indexed system-prompt prose; preserve every native fact and wire semantic.
- [x] Prepare decision ID 12 from the same independently verified A endpoint with a newly generated and independently replayed set of 55 forecasts.
- [x] Run a decision-12 indexed mock and independently replay and audit its bounded 800-tick trace.
- [x] Verify model placement/aliases and make exactly one real decision-12 request. PydanticAI returned `candidate_index: 1`, accepted at 7,697 prompt tokens / 7 completion tokens.
- [x] Deliver at most 800 ticks and independently replay and audit the complete decision-12 trace, request binding, forecast evidence, resource identity, and victory state.
- [ ] Extend the runner to prepare a fresh decision from an accepted successor endpoint, then continue with new IDs and independently certified forecasts.

### Task 5: Record and push

- [x] Record exact decisions, cases, runs, replays, audits, token usage, candidate index/ID mapping, and outcomes.
- [x] Run focused controls, `git diff --check`, and preserve unrelated user changes.
- [x] Commit and push only the authorized docs paths.

## Decision-11 preparation and mock gate

Fresh case: `runs/tarraco/2026-11-30/prepare-indexed-decision-11/case-00`,
55 roots, six-month forecasts all independently verified, inventory SHA-256
`e7ef03b9baddf008f72df28d0867fd986ecc9e5c10c3913a71a53ea00720d0e0`.

Mock run: `runs/tarraco/2026-11-30/20261130T231321.061206Z_native-order-successor-harness_194db089`.
The generated request is 16,019 bytes (13,376 user-payload bytes, 1,413
system-prompt bytes) with the integer enum length 55. PydanticAI returned
`candidate_index: 0`, which the host mapped through the reversed root order to
`wait`. The run delivered 800 idle ticks and ended at tick 20,000 with
population 252, treasury 5,585, culture 0, prosperity 4, favor 46; no victory.
Independent replay:
`runs/tarraco/2026-11-30/20261130T231453.567974Z_native-successor-replay_9fc1d21d`.
Independent audit passed: `evidence_independently_verified: true`,
`native_replay_verified: true`, `model_evidence_verified: false`,
`model_policy: false`. This is harness-only evidence, not model choice or
campaign progress.

## Decision-11 real request

Fresh case: `runs/tarraco/2026-11-30/prepare-indexed-decision-11/case-00`,
55 roots with independently replayed forecasts and inventory SHA-256
`e7ef03b9baddf008f72df28d0867fd986ecc9e5c10c3913a53a53ea00720d0e0`.

Run: `runs/tarraco/2026-11-30/20261130T231803.460325Z_native-order-successor_d81cde90`.
Ollama returned `candidate_index: 1` (`send_generous_gift`) with 7,812 prompt
tokens and 7 completion tokens. The 7,808-token gate rejected it before
delivery. Summary: zero new-policy ticks, zero completed decisions, state
remained at the source tick-19,200 endpoint (population 228, favor 46,
treasury 5,621), no victory. Independent replay:
`runs/tarraco/2026-11-30/20261130T232335.078273Z_native-successor-replay_94bbbf16`.
Independent audit verified evidence and replay, resource identity, and zero
delivery. The rejected answer was not reused.

## Decision-12 indexed continuation probe

The index system prompt was reduced from 1,413 to 874 characters without
changing the lossless payload, root order, schema, or data. The decision-12
request is 15,480 bytes, 539 bytes smaller than decision 11; its user payload
remained 13,376 bytes. The shortened prompt retains field and macro legends,
mask semantics, forecast inheritance, absolute forecast horizons, root-index
mapping, native victory objective, and treasury caveat.

Fresh case: `runs/tarraco/2026-11-30/prepare-indexed-decision-12/case-00`,
55 roots, 4,800 forecast ticks per root, all rollbacks true, independently
verified at the source tick-19,200 endpoint. Inventory SHA-256
`49d78082cb45c1236473b28262c65aff084c802d94f82c969121e2deefbd4619`.

Mock run:
`runs/tarraco/2026-11-30/20261130T233507.373442Z_native-order-successor-harness_60e0e6de`.
The fixture selected index 0 (`wait`), delivered 800 ticks, and ended at tick
20,000 with population 252, treasury 5,585, culture 0, prosperity 4, favor 46;
no victory. Independent replay:
`runs/tarraco/2026-11-30/20261130T233657.458390Z_native-successor-replay_59b5296e`.
Independent audit passed; model evidence is false because this was a mock.

Real run:
`runs/tarraco/2026-11-30/20261130T233821.677581Z_native-order-successor_cc473575`.
Ollama returned exactly `{"candidate_index":1}` (7,697 prompt tokens,
7 completion tokens). The host mapped it to `send_generous_gift` in the exact
55-root order and delivered 800 ticks. The run ended at tick 20,000 with
population 252, culture 0, prosperity 4, favor 51, treasury 5,585; no victory.
Independent replay:
`runs/tarraco/2026-11-30/20261130T234102.889790Z_native-successor-replay_9c887e11`.
Independent audit passed with `evidence_independently_verified: true`,
`model_evidence_verified: true`, `native_replay_verified: true`, resource
identity verified, and zero protocol failures. Decision 12 is one accepted
root and an 800-tick measured outcome, not a completed campaign policy.
