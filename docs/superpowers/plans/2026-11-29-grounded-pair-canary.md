# Grounded pair comparison canary

> **For agentic workers:** Use superpowers:executing-plans inline.

**Goal:** Test a smaller comparison interface with exact native fact witnesses
before designing any staged whole-menu selector. **Architecture:** Frozen native
forecasts are expanded to full metric names for two candidates per call. The
model selects one and cites an exact differing field/horizon/value pair. Strict
Pydantic and raw validation verify that witness without assigning a score.
**Tech stack:** Existing local Qwen instruct weights, pinned Pydantic AI
environment and prior independently replayed native archive. **Spec:** This plan.

## Design and limits

Use the pinned 16800-tick state and 45-root forecast inventory
`d6f738703dce5e43fc1f72ff130645db7d8d3ccde407fb574a6d4df40fd44f06`.
The two pairs are wait versus each previous control choice: granary district 2
and expand_housing, derived from the pinned prior row/enum audit. They are not
chosen by a human strategy ranking. Show the complete 45-ID inventory as context,
but explicitly label the current two-ID comparison domain. Include every macro
attribute, all 23 native fields at800/1600/4800 ticks, full base/calendar/goals,
and absolute values with full names; no sparse inheritance or aliases to decode.
This is a component canary, not a whole-menu selection or native policy action.

Output exactly candidate_id, horizon_ticks, comparison_field, first_value and
second_value. Candidate domain is the two fixed sorted IDs; provider enum order
is fixed independently of input row order. Horizon is800/1600/4800, field one of
the23 native metric names, values strict integers. Validate both quoted values
against native checkpoints in current input row order. If any differing field
exists, the citation must show a real difference. It need not justify all
tradeoffs or select the numerically larger side; do not claim hidden reasoning.

Six calls: pair0 A, pair1 B, pair0 B, pair1 A, pair0 A repeat, pair1 A repeat.
A is sorted pair row order, B its reversal. Require valid facts and A/B/A choice
agreement separately for each pair, plus byte-identical A repeat bodies and
distinct dispatch bindings. No majority, retry, repair or expected winning answer.
Stop at first invalid/unsafe/timeout/witness failure. Valid disagreement may
complete the canary but cannot authorize a whole-menu selector.

Hold Qwen weights, seed20261122, temperature .7, top_p .8, top_k20, min_p0,
context8192, output256, effort none, deadline170s and output+safety384 fixed.
At most six real requests, one HTTP attempt each, zero SDK/output retries.
Actual prompt usage <=7808. Archive source/identity/requests/raw responses and
grounded rejection evidence. Verify all native facts independently, source pins,
model metadata/cleanup and non-order request equality within each pair. Guard
preflight failures. No native environment, action, save or replay is created.

Only after this component passes may a separately specified staged whole-menu
algorithm be implemented. It must cover every legal root without human filtering,
preserve native data/strict gates, and demonstrate selection/forecast/delivery
independently. This canary never authorizes a preferred answer or a native action.

## Work

Ignored runs/ helpers: grounded_pair.py (native input/witness validation),
pair_transport.py, probe_grounded_pair.py, audit_grounded_pair.py and tests.
Preserve all old sources, actual16800-tick city, BRUTUS.md and staged models.

- [x] Red/green construction, native witness validation and strict output tests;
  SDK mocks include correct/swapped/invented/extra/duplicate/nondiscriminating
  citations, failure stop, exact repeat bytes and full pair fact equality.
- [x] Independent decoder/source/model/wire audit and fresh read-only review;
  fix findings and commit protocol before inference.
- [x] Run bounded canary, independently audit, and report component limits.
  Continue authorized development based on results, without promoting this into
  a native policy decision or stopping merely because a checkpoint completes.

## Independent model research/acquisition

Read-only official research identifies phi4-mini:3.8b-q4_K_M (2.5GB, tools,
MIT, Ollama0.5.13+) as a plausible alternative on current0.16.2. It is not
established to outperform Qwen here. Download can proceed without generation
or server upgrade; capture digest/template/defaults/capabilities after arrival.
Any generation needs a separate pinned profile/canary protocol. Current machine
has4GB VRAM and12GB RAM; actual8K placement/latency is unmeasured.

Sources: [Ollama model](https://ollama.com/library/phi4-mini),
[exact tags](https://ollama.com/library/phi4-mini/tags),
[Microsoft model card](https://huggingface.co/microsoft/Phi-4-mini-instruct).
Qwen3.5 would require a server upgrade, so it is not the immediate test path:
[0.17.5 support](https://github.com/ollama/ollama/releases/tag/v0.17.5),
[0.17.6 tool fixes](https://github.com/ollama/ollama/releases/tag/v0.17.6).

## Ledger

User requests ongoing progress until interrupted or progress cannot be made.
No pair inference or native action yet; Phi download is acquisition only.

Three pure input/witness tests fail on stubs then pass; two independent rejection
classification checks fail before implementation and pass afterward. Actual SDK
mocks pass four correct pair/order cases and reject ten wrong/swapped/shared/
outside-domain/type/extra/missing/duplicate/thinking/usage cases after one request
each: `runs/grounded-pair-sdk-validation/20261129T100311.116642Z/`.
An intermediate generated probe indentation error is caught by compilation and
fixed before any mock or real request from that version.

Fresh review's rejection-attribution finding is resolved and re-reviewed. The
independent audit classifies raw/schema/domain/witness/usage failures separately
from transport/deadline and unexplained harness failures. A valid witness followed
by an SDK/archive error remains inconclusive, never a proven model rejection.
Effective acceptance respects parent deadline overrides. Preflight failures retain
zero/unknown counts and the source error in an explicitly unverified report.

Fixed-source six-call mock independently audits every pair fact and metadata,
all raw witness values, exact repeats and non-order equality:
`runs/planner-input-probes/2026-11-29/20261129T100722.199357Z_grounded-pair_a2881248/`.
Wrong-first-value mock stops after one request/response and independently proves
143 was quoted where native142 was required:
`runs/planner-input-probes/2026-11-29/20261129T100728.339573Z_grounded-pair_43e8b7a1/`.
An injected valid-response/harness-error integration fixture is correctly
unverified: `runs/grounded-pair-audit-regression/20261129T100856.426817Z/`.
Wrong-source-pin setup fixture retains zero calls and no component claim:
`runs/planner-input-probes/2026-11-29/20261129T100919.136941Z_grounded-pair_1beb5dca/`.
Compilation and temporary-environment pip check pass. No native authorization
exists even for a successful component; full-menu selection remains future work.

## Qwen actual result

Protocol commit: `aeea8886`. Actual archive:
`runs/planner-input-probes/2026-11-29/20261129T101047.634029Z_grounded-pair_e80cfda8/`.
Stop after two requests/two responses, one accepted witness. First comparison
chooses granary district2 while correctly citing population142 versus wait148 at
4800 ticks. Valid facts are not proof of a good preference. Second comparison
chooses expand_housing and quotes186/148, but reversed input rows are wait/housing,
so native values require148/186. Strict typed grounding rejects the swapped
association with no retry or repair. Independent audit verifies the evidence and
classifies incorrect_native_witness. No repeated controls run, so consistency
and component_passed remain unassessed/null. No native action is authorized.
Prompts2246/2255 and completions63/59 fit unchanged limits; workers34.2/28.1seconds.
Source/model identity and alias cleanup pass. The pair task is smaller but its
ordinal first/second association is still a demonstrated failure mode. Preserve
this failed record; a keyed-ID witness would be a separate interface experiment.

Phi acquisition completes without server upgrade or generation. API tag digest:
`78fad5d182a7c33065e153a5f8ba210754207ba9d91973f57dffa7f487363753`.
Local metadata archive:
`runs/model-profile-acquisition/20261129T101110.427733Z/`.
The shell reports exit1 while its captured CLI log says success; installed API
digest/capabilities verify completion. Model metadata has no explicit parameters
field; preserve that raw observation and treat only its override map as empty,
not as proof that the runtime has no defaults. A new pinned profile protocol is
required before generation. Continue authorized work after this checkpoint.
