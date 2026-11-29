# Enum-free ToolOutput mechanism plan

> **For agentic workers:** Use superpowers:executing-plans inline.

**Goal:** Test removal of the ordered provider enum with the exact accepted
candidate domain retained in the host. **Architecture:** New ignored copies of
the probe/transport/audit use strict dynamic Literal validation in both modes;
WithJsonSchema exposes a string without enum in the experimental mode.
**Tech stack:** Existing pinned Pydantic AI environment, instruct weights and
native DLL; no dependency/model installation. **Spec:** This document.

## Fixed design

Same verified 16800-tick city, complete 45-root compact facts and source pins.
Forecast inventory:
`d6f738703dce5e43fc1f72ff130645db7d8d3ccde407fb574a6d4df40fd44f06`.
Use the pinned prior row/enum audit for expected controls. Six calls:

| Index | Provider enum | Row order | Enum order |
|---|---|---|---|
| 0 | Present control | Original | Original |
| 1 | Absent | Original | Not emitted |
| 2 | Absent | Reversed | Not emitted |
| 3 | Absent exact repeat | Reversed | Not emitted |
| 4 | Absent exact repeat | Original | Not emitted |
| 5 | Present control | Reversed | Reversed |

Enum-free host IDs always use original order; all 45 stay in the input.
Hold system text, weights, seed20261122, temperature .7, top_p .8, top_k20,
min_p0, context8192, output256, effort none, deadline170s and output+safety384
fixed. Accepted prompt usage <=7808. At most six new requests, one HTTP attempt
and zero SDK/output retries each. No filtering, score, remapping, repair or vote.
Stop on first invalid/unsafe/timeout output; valid disagreement completes the
study but forbids execution. Source/model/evidence/cleanup errors withdraw claims.

## Required preflight proof

SDK mock wire must differ only by enum removal and declared row changes. Both
schemas require one string candidate_id, no extra properties. Actual Pydantic AI
parsing must accept all45 legal IDs and reject invented, missing, wrong-type,
extra, duplicate-key, thinking-only and unsafe replies without retry. Retain
strict Literal plus raw validation; provider constraints change, accepted host
domain does not. Bind domain_sha256 explicitly even when enum is absent. Check
all3105 native cells per table, full metadata, exact A/B repeats, distinct
dispatches and non-schema/non-row request equality. Mocks never authorize action.
Preserve guarded preflight failures, raw rejection evidence and unknown counts.
Archive/hash all directly executed helpers and source/control records.

## Conditional delivery and limits

Only six valid replies, all four enum-free answers identical, exact repeats,
both controls matching prior granary AA/general-housing BB, independent audit,
unchanged identity/source and alias cleanup authorize one macro plus idle,
exactly800 new ticks. Copied delivery helper re-audits, verifies pinned DLL,
replays16800 source primitives, matches full native base/six diagnostics,
regenerates all candidate actions and active fingerprint, then verifies every
delivered step and monthly endpoint against the selected replayed forecast.
Save actual city/six diagnostics and independently replay17600 ticks. No next
decision/request follows. Failed gate means no native environment/action.

Frozen identity is not active freshness. One state/seed/two row orders cannot
prove general robustness or strategy quality. Smaller input size is part of the
schema intervention; do not attribute changes to ordering alone. No rule change,
human build order, population cap or score. Autonomous execution/commit/push is
authorized; preserve BRUTUS.md, staged models and all historical experiments.

## Work

New ignored runs/ helpers: enum_free_transport.py, probe_enum_free.py,
audit_enum_free.py, audit_enum_free_case.py, check_enum_free.py,
deliver_enum_free_choice.py and review helper. Production code stays unchanged.

- [x] Red/green schema-mode and delivery-gate tests; SDK-built full-domain wire
  and parsing mocks, positive six-call and rejected-first-call independent audits.
- [x] Fresh read-only review; resolve findings and commit before inference.
- [x] Six-call study and independent audit; deliver/replay only if every gate passes.
- [x] Results/TODO/example docs, own-path commit/push and upstream/status verification.

## Ledger

No model calls or native actions yet. Prior offline Pydantic-only validation
does not establish actual SDK wire behavior; that is the first gate here.

Five focused checks pass after initial missing-feature failures: exact wire mode
and required property shape; all four outputs plus controls needed; mock or
incomplete evidence cannot authorize; failed preflight records zero calls and
unverified evidence; native prefix records actual divergence before rejection.
An initial test fixture path is corrected. The first SDK mock fails before HTTP
because the verifier expects a field title; inspection of actual prior wire
shows Pydantic AI strips it. Both wire verifiers now require enum/type in the
control and type alone when absent. That blocked record remains unchanged.

Actual SDK/Pydantic AI parsing and request serialization pass for all 45 legal
IDs and reject eight invalid/unsafe cases, each after one synthetic HTTP attempt
without retry. Duplicate-key rejection still requires the existing raw gate.
Provider candidate schema is exactly {type:string}, with required candidate_id
and no extra properties. Validation/transport sources and wire records retained:
`runs/enum-free-sdk-validation/20261129T085833.822801Z/`.
This is stronger than the earlier Pydantic-only feasibility check; it still
contains no real generation or native action.

Fresh review finds omitted native package helpers in the identity inventory.
Archive/current-hash verification now covers all 11 julius_gym Python modules;
follow-up review confirms the finding resolved, with no further material issues.
Regenerated fixed-source six-call mock independently audits complete native facts,
non-schema/non-row request equality and exact repeats:
`runs/planner-input-probes/2026-11-29/20261129T085936.965117Z_enum-free_ac6d2f34/`.
Mock gate_ready=true while native_delivery_authorized=false. Rejected-first-ID
mock independently audits one request/response and no further conditions:
`runs/planner-input-probes/2026-11-29/20261129T085944.292992Z_enum-free_753acf35/`.
Compilation and temporary-environment pip check pass. Old sources/intermediate
mocks stay unchanged; no real inference has run yet.

## Actual outcome

Protocol committed before inference: `a4b6d236`.
Real archive:
`runs/planner-input-probes/2026-11-29/20261129T090055.895558Z_enum-free_4b386c63/`.
Six requests/six complete responses, all legal and valid, zero retries.
Sequence: control granary district 2; free A expand housing; free B granary
district 1; free B repeat granary district 2; free A repeat expand housing;
control B expand housing. Both controls match the pinned prior results. The
A repeat reproduces and B does not despite exact request bytes and fixed seed.
repeats_reproduced=false, unique_choice=null, gate_ready=false and independent
native_delivery_authorized=false. No native helper, environment/action/save or
new replay is invoked. Actual city and prior failed records remain unchanged.

All four enum-free requests use 6933 prompt tokens; both controls use 7218.
Completions 27/23/27/27/23/23 and every worker completes within 75 seconds of 170.
Independent audit verifies actual schema mode, strict host-domain binding, all
3105 native values and metadata per request, non-schema/non-row equality,
byte-exact repeats, complete source hashes, unchanged model identity and alias
cleanup. Review JSON/CSV includes the already-replayed counterfactual forecasts;
none becomes a delivered policy result or a weighted ranking.

This mechanism is usable for valid host-constrained output on these calls but
does not solve selection consistency. One changed exact repeat is not a diagnosed
backend cause or a general causal effect of enum removal. Both lower-temperature
and enum-free mechanisms have now failed this state's consistency gate; scope
a different capability/comparison mechanism before more inference or delivery.
