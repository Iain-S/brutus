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
- [x] Extend preparation, runner, replay, and audit to accept any independently audited source endpoint, verify its complete action prefix, and preserve global tick numbering.
- [x] Chain decisions 13–17 from accepted successor endpoints using new IDs and fresh, independently certified forecasts.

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

## Chained decisions 13–17

The continuation path now derives source ticks from the independently audited
source manifest, checks the complete source trace and native endpoint, and
keeps global checkpoint numbering. It accepts the original audited A source
or a successor run with a passed independent successor audit. A mock run
confirmed this behavior before decision 13 was sent to the model.

Every decision below had a newly prepared and independently replayed forecast
case, one real indexed PydanticAI request within the 7,808-prompt-token cap,
800 delivered ticks, an independently verified native replay, and a passing
independent successor audit with resource identity verified. None won the
campaign.

| Decision | Roots | Selected root | Usage (prompt/completion) | Global endpoint | Population | Favor | Treasury | Run / replay |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 13 | 56 | `send_generous_gift` (index 1) | 7,548 / 7 | 20,800 | 272 | 54 | 5,549 | `20261201T000211.402072Z_native-order-successor_091e0107` / `20261201T000442.082084Z_native-successor-replay_008ad450` |
| 14 | 55 | `send_modest_gift` (index 1) | 7,459 / 7 | 21,600 | 278 | 54 | 5,513 | `20261201T001915.471090Z_native-order-successor_99382c0a` / `20261201T002204.045816Z_native-successor-replay_7604e486` |
| 15 | 54 | `add_granary_district_3` (index 12) | 7,386 / 8 | 22,400 | 276 | 54 | 5,373 | `20261201T003521.079350Z_native-order-successor_8c3b35e6` / `20261201T003750.094420Z_native-successor-replay_db2780a1` |
| 16 | 55 | `send_modest_gift` (index 1) | 7,059 / 7 | 23,200 | 276 | 54 | 5,335 | `20261201T005123.342962Z_native-order-successor_bb33e26b` / `20261201T005355.536893Z_native-successor-replay_97a89c27` |
| 17 | 54 | `adjust_wages_down` (index 1) | 7,178 / 7 | 24,000 | 269 | 54 | 5,299 | `20261201T010750.262247Z_native-order-successor_faf85c79` / `20261201T011031.602682Z_native-successor-replay_a90b2186` |

The sequence provides an early quality signal: gifts raised favor from 46 to
51 and then 54, but the two later modest gifts did not increase it further;
the granary and wage decisions changed population/economy without a victory.
The model still chooses from the complete legal domain, so this history is
evidence for review rather than a host-side action filter. Decision 17 selected
a different economic root after the gift choices. Continue with decision 18
from the tick-24,000 audited endpoint and inspect whether the fresh forecasts
support a city-development action.


## Chained decisions 18-26 and wait-delta encoding

Decisions 18-23 continued from the independently audited native endpoints. The
7,808-token prompt gate rejected three responses before delivery (20, 21, 23);
these responses were independently audited and never reused. Decisions 18, 19,
and 22 each delivered exactly 800 ticks. Decision 24 was a mock-only harness
check. Decision 25 introduced the lossless `wait_delta_v1` forecast-series
encoding: each forecast value is represented as a delta from the corresponding
wait outcome at that horizon, and the host decodes it back to the original
absolute forecast table before candidate resolution. All root IDs, macro
attributes, fields, and numeric facts remain represented. The model system
prompt explicitly explains the delta semantics.

The corrected decision-25 case was prepared from decision 23's tick-26,400
rejected endpoint. A first preparation mistakenly used decision 21's tick-
25,600 endpoint and was discarded before model inference. The corrected case
had 54 roots and a complete, independently verified forecast receipt. Its mock
harness passed; the serialized request was 16,584 bytes versus 17,001 bytes in
the prior absolute-series history mock. The real request used 7,477 prompt and
8 completion tokens. Qwen returned index 53, mapped to `expand_housing` in the
fresh reversed root order. After 800 ticks, at tick 27,200, population was 267,
favor 54, treasury 4,769; no victory. Independent replay and audit passed,
including model evidence, resource identity, and native replay verification.
Run/replay: `20261201T033933.756801Z_native-order-successor_e9dd2635` /
`20261201T034224.670096Z_native-successor-replay_bc0d9477`.

Decision 26 was prepared from the audited decision-25 endpoint with 53 roots
and a complete independently verified forecast receipt. The mock request was
16,027 bytes. The real response used 7,166 prompt and 7 completion tokens and
selected `send_modest_gift` (index 1). At tick 28,000, population was 268,
favor 54, treasury 4,730; no victory. Independent replay and audit passed,
with no protocol failure. Run/replay:
`20261201T035559.657140Z_native-order-successor_f7ec908b` /
`20261201T035823.834671Z_native-successor-replay_a883bf7e`.

The two wait-delta choices differed (`expand_housing`, then
`send_modest_gift`) and fit under the usage gate. This is an encouraging
schema-and-context result, not evidence of policy quality or campaign victory;
selection stability and whole-policy improvement remain unestablished.

## Chained decisions 27–47

The same wait-delta/indexed-choice procedure continued with a fresh forecast,
mock validation, one model call, 800 delivered ticks, independent replay, and
audit for each accepted decision. Decisions 27–47 did not win the campaign.
The table records the audited choices and endpoint values; population varied
substantially and prosperity reached zero at decision 39.

| Decision | Tick | Selected root | Population | Favor | Treasury |
| --- | ---: | --- | ---: | ---: | ---: |
| 27 | 28,800 | `adjust_wages_down` | 284 | 52 | 4,694 |
| 28 | 29,600 | `add_forum_district_3` | 254 | 52 | 4,576 |
| 29 | 30,400 | `add_actor_colony_district_0` | 254 | 52 | 4,490 |
| 30 | 31,200 | `connect_farmland` | 237 | 52 | 4,201 |
| 31 | 32,000 | `send_modest_gift` | 239 | 49 | 4,171 |
| 32 | 32,800 | `send_modest_gift` | 219 | 49 | 4,142 |
| 33 | 33,600 | `adjust_wages_down` | 225 | 49 | 4,115 |
| 34 | 34,400 | `add_forum_district_3` | 218 | 49 | 4,007 |
| 35 | 35,200 | `add_forum_district_1` | 220 | 49 | 3,902 |
| 36 | 36,000 | `add_forum_district_1` | 226 | 49 | 3,798 |
| 37 | 36,800 | `add_actor_colony_district_0` | 230 | 49 | 3,714 |
| 38 | 37,600 | `expand_housing` | 236 | 49 | 3,487 |
| 39 | 38,400 | `send_modest_gift` | 265 | 47 | 3,456 |
| 40 | 39,200 | `send_modest_gift` | 255 | 47 | 3,423 |
| 41 | 40,000 | `send_modest_gift` | 258 | 47 | 3,393 |
| 42 | 40,800 | `add_wheat_farm` | 258 | 47 | 3,312 |
| 43 | 41,600 | `landscape_district_3` | 230 | 47 | 3,233 |
| 44 | 42,400 | `connect_farmland` | 236 | 47 | 2,864 |
| 45 | 43,200 | `expand_housing` | 236 | 47 | 2,662 |
| 46 | 44,000 | `expand_housing` | 260 | 47 | 2,442 |
| 47 | 44,800 | `send_modest_gift` | 300 | 47 | 2,409 |

Decision 46 used 57 candidate roots; its request was 18,103 bytes and its
indexed answer selected `expand_housing`. Decision 47 used 52 roots; its
request was 15,606 bytes and its answer selected `send_modest_gift`. Both
passed independent evidence, model-evidence, resource-identity, and native
replay audits. Runs and replays:

- 46: `20261201T101914.748526Z_native-order-successor_09c8b437` /
  `20261201T102233.468754Z_native-successor-replay_a73fb5ad`
- 47: `20261201T104116.194817Z_native-order-successor_8bb543ab` /
  `20261201T104415.353835Z_native-successor-replay_77c6a355`

Decision 48's 54-root forecast completed with no replay errors and the mock
schema check passed (15,290-byte request). Its one real API call timed out
without a response (`api_calls: 1`, `api_responses: 0`), so no action was
accepted or delivered. Per the one-call/no-retry constraint, keep decision 47
as the latest valid endpoint; decision 48 is unresolved. Do not interpret the
timeout as a campaign action or victory. A subsequent continuation must first
resolve whether the serving endpoint can answer a fresh request without
replaying this decision's request.

## Recovery branch and decisions 49–56

A separate local Ollama schema health probe against the configured Qwen 4B
model returned valid JSON in 7.9 seconds. Decision 49 was then run as a fresh
branch from decision 47's audited tick-44,800 endpoint; decision 48 remains
unresolved and was not used as a source. Because 49 starts from the same
audited state as 47, its repeated `send_modest_gift` selection is a branch
observation, not an independent test of policy stability. Decisions 50–56
continue sequentially from this branch. Each accepted decision passed fresh
forecast replay, mock validation, one indexed model call, 800-tick delivery,
independent replay, and successor audit. None won Tarraco.

| Decision | Tick | Selected root | Population | Favor | Treasury |
| --- | ---: | --- | ---: | ---: | ---: |
| 49 | 45,600 | `send_modest_gift` | 271 | 47 | 2,376 |
| 50 | 46,400 | `adjust_wages_down` | 297 | 47 | 2,346 |
| 51 | 47,200 | `add_forum_district_3` | 299 | 47 | 2,241 |
| 52 | 48,000 | `add_wheat_farm` | 299 | 45 | 2,165 |
| 53 | 48,800 | `add_market_district_3` | 299 | 45 | 2,094 |
| 54 | 49,600 | `add_theater_district_0` | 299 | 45 | 2,011 |
| 55 | 50,400 | `protect_farm_17_prefecture` | 301 | 45 | 1,950 |
| 56 | 51,200 | `protect_farm_17_prefecture` | 301 | 40 | 1,889 |

Runs and independent replays:

- 49: `20261201T113901.468241Z_native-order-successor_1cb7e8a7` /
  `20261201T114203.245058Z_native-successor-replay_774eab7a`
- 50: `20261201T120157.212016Z_native-order-successor_09c5116a` /
  `20261201T120504.375610Z_native-successor-replay_a9f403e5`
- 51: `20261201T122455.924060Z_native-order-successor_a6bd5e75` /
  `20261201T122827.744657Z_native-successor-replay_9e45d006`
- 52: `20261201T124941.809586Z_native-order-successor_c23d3721` /
  `20261201T125258.108360Z_native-successor-replay_6cf7f4c9`
- 53: `20261201T131446.994299Z_native-order-successor_f71bedce` /
  `20261201T131819.219936Z_native-successor-replay_90520134`
- 54: `20261201T134015.457045Z_native-order-successor_c2e255d4` /
  `20261201T134346.379825Z_native-successor-replay_831453f8`
- 55: `20261201T140546.330437Z_native-order-successor_d40afd21` /
  `20261201T141013.611456Z_native-successor-replay_64a9ca74`
- 56: `20261201T145632.702794Z_native-order-successor_bf549290` /
  `20261201T150006.317296Z_native-successor-replay_431d4b03`

The first decision-56 forecast replay completed 53 branches before failing to
replace its receipt with a Windows `PermissionError` during live progress
polling. A clean full replay, monitored through its process handle, verified
all 55 roots with zero errors. No model call occurred until that rebuilt receipt
passed validation. Treat the polling/file-sharing link as a likely cause, not
a proven one; do not read the receipt while its replay process is writing it.

## Decisions 57â€“65 and counterbalanced order experiment

Decisions 57 and 58 continued the same native presentation from decision 56
and both selected `protect_farm_17_prefecture`, the final displayed root in
arm B. Decision 58 is the tick-52,800 endpoint used for the controlled order
experiment. The 56-root forecast replay completed with all rollback checks
passing. A rotated-order mock run passed independent replay and audit before
the real call.

Decision 59 presented the same 56 legal roots after a deterministic left
rotation by 28 positions. The strict indexed response selected index 39,
`add_temple_district_3`; the former final-position root was no longer at the
end. The action delivered 800 ticks, with no protocol failure, and both the
model evidence and native replay audited successfully. Final metrics were
population 299, culture 25, prosperity 0, favor 40, treasury 1,683, and no
victory. This single observation is consistent with positional sensitivity in
the earlier repeated choices, but it does not establish selection stability or
whole-policy improvement.

Decision 60 continued from decision 59 with the same 56-root half rotation.
The model selected `adjust_tax_up` at rotated index 34, and the action was
accepted for 800 ticks. Model evidence, resource identity, and independent
native replay all verified. The endpoint remains short of victory: population
299, culture 25, prosperity 0, favor 40, treasury 1,654. Two rotated-order
choices have now landed away from the old final slot and selected different
roots; this weakens the simple last-slot explanation but is still a small
sample.

- Decision 57: `20261201T152452.355902Z_native-order-successor_e1b131e7` /
  `20261201T152837.116936Z_native-successor-replay_ad6b1e9d`
- Decision 58: `20261201T155551.877911Z_native-order-successor_ccc3bc08` /
  `20261201T155927.873959Z_native-successor-replay_d8878cf9`
- Decision 59: `20261201T164139.192708Z_native-order-successor_fd5046e8` /
  `20261201T164514.728377Z_native-successor-replay_6b1b100b`
- Decision 60: `20261201T171213.618397Z_native-order-successor_e728119f` /
  `20261201T171551.831075Z_native-successor-replay_912510e8`

At that point, the audited endpoint was decision 60 at tick 54,400. The next
three decisions tested continued rotation and a return to the baseline order.

Decisions 61 and 62 continued the half-rotated 56-root menu and again selected
`add_temple_district_3` at index 39. Decision 60 had selected
`adjust_tax_up` at index 34. Decision 63 restored the baseline native order;
the model selected `protect_farm_17_prefecture` at index 55, the final slot.
All three real decisions passed model-evidence, resource-identity, and
independent native replay audits, with 800 ticks delivered apiece. This
baseline-versus-rotation pattern strengthens the positional-bias hypothesis:
the same final-slot root returned under baseline order, while rotated runs
selected different roots. The three repeated temple choices at index 39 also
show that root semantics and other menu-position effects remain possible.
This small sample does not establish a causal bias estimate or policy gain.

The latest audited endpoint, decision 63 at tick 56,800, has population 249,
culture 25, prosperity 0, favor 37, and treasury 1,438. Tarraco has not won;
population and resources continue to worsen under this selection policy.

- Decision 61: `20261201T174313.244030Z_native-order-successor_76a752f0` /
  `20261201T174659.364832Z_native-successor-replay_713d7bb8`
- Decision 62: `20261201T181302.528177Z_native-order-successor_ff8db6c6` /
  `20261201T181637.146303Z_native-successor-replay_05a2c22d`
- Decision 63: `20261201T184313.993715Z_native-order-successor_6d452369` /
  `20261201T184647.366296Z_native-successor-replay_794f7874`

Continue with a fresh rotated-order observation to increase the counterbalance
sample. Consider ending the current policy chain and diagnosing its economy if
the next action also deepens the food, population, or treasury decline.

Decision 64 returned to the half-rotated menu and again selected
`adjust_tax_up` at index 34, matching decision 60. It passed the full evidence,
resource, and replay audits and delivered 800 ticks. Population and treasury
continued to fall (decision 64 ended at population 249 and treasury 1,412),
with no victory. Thus all four rotated-order choices after decision 58 have
avoided the final slot; the native-order control selected that slot. This is
now a repeated positional pattern worth retaining as a model-behavior finding,
but the exact candidate position and native strategy quality remain unresolved.

- Decision 64: `20261201T191432.721094Z_native-order-successor_1d11faa9` /
  `20261201T191808.875841Z_native-successor-replay_fc86b142`

Latest audited endpoint: decision 64 at tick 57,600. Continue with one more
rotated choice, while considering a change of campaign objective or stopping
the current policy if the city continues its decline.

Decision 65 again selected `adjust_tax_up` at rotated index 34, matching
decisions 60 and 64. Its model evidence, resource identity, and native replay
all verified, with 800 ticks delivered. Final metrics were population 249,
culture 25, prosperity 0, favor 35, and treasury 1,390. This is the fifth
rotated-order selection since decision 58 to avoid the final slot, and the
third to repeat the same root at index 34. The native-order control at decision
63 selected the final-slot root. This strengthens the position-sensitivity
finding while showing a different repeated preference at index 34 under the
rotation. It is not evidence of improved campaign policy.

- Decision 65: `20261201T194547.394229Z_native-order-successor_75cc7ddf` /
  `20261201T194927.563578Z_native-successor-replay_af7d4745`

At that point the latest audited endpoint was decision 65 at tick 58,400.
Decisions 66-68 continued the order experiments.

Decision 66 returned to the half rotation and selected
`add_temple_district_3` at index 39, repeating the root and index seen at 59,
61, and 62. Decision 67 used the new one-position rotation and selected
`wait` at index 55, the final displayed slot; this shifted the former final
root `protect_farm_17_prefecture` to index 54. Decision 68 repeated the same
one-position rotation but selected `send_modest_gift` at index 1 while `wait`
remained last. All three decisions passed model-evidence, resource-identity,
and independent replay audits, with 800 ticks delivered. The one-position
results do not repeat a fixed last-slot choice, so order effects are plausible
but not deterministic. Across the fixed half rotation, repeated indices still
confound root preference and positional preference.

Decision 68 is the latest audited endpoint at tick 60,800: population 222,
culture 25, prosperity 0, favor 38, treasury 1,268. The campaign has not won
and its economic and population measures keep falling.

- Decision 66: `20261201T201730.072315Z_native-order-successor_dd303d52` /
  `20261201T202111.196664Z_native-successor-replay_c46e1e08`
- Decision 67: `20261201T205049.682332Z_native-order-successor_62bf1681` /
  `20261201T205429.392389Z_native-successor-replay_0c696313`
- Decision 68: `20261201T212308.065875Z_native-order-successor_94e1ddcc` /
  `20261201T212659.326994Z_native-successor-replay_71771e8d`

Further position testing can use a fresh variable offset across decisions.
Separately, the native campaign policy needs an economy-focused intervention;
continuing the current sequence is not producing victory progress.

## Decision 69 and current action-set limit

Decision 69 used the deterministic rotation `offset = decision_id % 56 = 13`
and selected `landscape_district_2` at index 15. The variable offset was
recomputed by the independent auditor; model evidence, resource identity, and
native replay all verified, with 800 ticks delivered. The endpoint was
population 205, culture 0, prosperity 0, peace 23, favor 38, treasury 1,191;
there was no victory.

The campaign requirements are population 2,500, culture 45, prosperity 25,
peace 30, and favor 70. The decision-69 context could not produce
`expand_housing` (no connected clear strip), `add_wheat_farm` (no connected
footprint), or `connect_farmland` (no valid bridge). The Gym action enum has
no demolition action. Across all 56 legal roots, every certified 4,800-tick
forecast remained non-winning; maxima were population 190, culture 25,
prosperity 0, peace 23, and favor 41. All forecast populations fell to
185-190. This evidence shows the current action set cannot make meaningful
victory progress from this endpoint; further blind choices would only spend
simulation time while the city declines.

- Decision 69: `20261201T215910.223157Z_native-order-successor_6443b21b` /
  `20261201T220245.932792Z_native-successor-replay_4a4f8741`

The next useful work is to expand the grounded action catalogue so it can
recover housing and food production on a crowded map, or restart from a state
where those roots are feasible. Do not resume native campaign choices until
fresh legal roots include a plausible route toward the five victory criteria.
