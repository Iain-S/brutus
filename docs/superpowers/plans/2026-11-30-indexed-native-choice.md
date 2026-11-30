# Indexed Native Choice Implementation Plan

> **For agentic workers:** Use superpowers:executing-plans. Steps use checkbox syntax.

**Goal:** Validate an indexed PydanticAI root choice over a lossless compact native menu, then use it for one fresh decision-11 request and at most 800 audited native ticks.

**Architecture:** Encode root entries and macros positionally while retaining each root ID and every native forecast. Replace the string-ID output enum with a strict integer `Literal` enum and map the accepted index to the certified root order on the host. Keep old `candidate_id` behavior selectable for prior-run audit compatibility.

**Tech Stack:** Python, PydanticAI `NativeOutput`, strict Pydantic model, Ollama OpenAI-compatible transport, Gymnasium C API, existing native forecast/replay/audit tools.

**Spec:** `docs/superpowers/specs/2026-11-30-indexed-native-choice-design.md`

## Global Constraints

- Use a new decision ID and newly replayed forecast evidence; do not reuse decision 10's response.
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

### Task 4: Fresh decision-11 case, mock, and real request

**Files:**
- Modify: `runs/prepare_a_continuation.py`
- Use: preparation, forecast replay, successor, native replay, and independent audit scripts.

- [x] Prepare decision ID 11 from the verified A tick-19,200 endpoint; certify all 55 fresh forecasts.
- [x] Run a decision-11 index-mode mock, independently replay and audit it.
- [ ] Verify model placement/aliases are clear and make exactly one real index-mode request.
- [ ] Reject any invalid/unsafe output before delivery; otherwise deliver at most 800 ticks and compare every primitive and checkpoint.
- [ ] Independently replay and audit the complete trace, diagnostics, maps, resources, and victory state.

### Task 5: Record and push

- [ ] Record exact decision, case, run, replay, audit, token usage, candidate index/ID mapping, and outcome.
- [ ] Run focused tests, `git diff --check`, and protect unrelated user changes.
- [ ] Commit and push only the authorized source/docs paths.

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
