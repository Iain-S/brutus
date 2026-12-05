# Indexed Native Choice Design

## Intent

The positional decision-10 request still reached Ollama's 8,192-token ceiling.
It retained the full root ID strings in the `candidate_id` schema enum in
addition to the menu. An offline, lossless prototype that stores root and
macro data positionally and constrains the response to an integer root index
reduced the archived full request from 21,915 to 16,180 UTF-8 bytes. This
design validates that representation and schema in a mock before a fresh
decision-11 inference.

## Goals

- Preserve all 55 root IDs, all macro attributes, all native values, horizons,
  and forecast series exactly.
- Use an ordered root array. Its zero-based array index is the sole
  `candidate_index` output meaning.
- Keep the output schema strict and model-generated with PydanticAI
  `NativeOutput`; constrain `candidate_index` to exactly `0..root_count-1`.
- Map the accepted index through the exact request root order, then verify the
  selected ID exists in the fresh certified legal domain before execution.
- Prove request construction, schema, index mapping, mock delivery, and native
  replay before one fresh real request.

## Non-goals and anti-goals

- Do not use the decision-10 request or `connect_farmland` response.
- Do not remove, rank, or host-score any legal root or native fact.
- Do not alter simulation mechanics, output fallback/repair, or retry behavior.
- Do not treat mock output as model evidence or native mock delivery as
  campaign progress.

## Approaches

1. **Keep string IDs in the output enum.** This is explicit but repeats the
   55 IDs in both the user menu and schema; decision 10 showed this remained
   over budget even after keyed forecast compression.
2. **Return a bounded integer root index (chosen).** A Pydantic `Literal`
   enum over `0..54` keeps schema validation and root-domain membership while
   removing repeated string IDs from the schema. The host maps the index using
   the exact ordered root array and independently verifies the mapped ID.
3. **Ask for free-form root strings and validate after generation.** This
   weakens schema enforcement and is rejected.

The standing instruction to continue authorizes successive fresh indexed
decisions. Each decision uses a new ID, newly generated and independently
replayed forecasts, one model call, and no reuse of a rejected response.

## Wire format

The top-level `fields` legend remains ordered `[alias, full_native_name]`
pairs. `base` and each wait outcome are vectors aligned to it. Each root
series entry is `[field_index, value_at_h1, value_at_h2, value_at_h3]`, with
null meaning the corresponding wait value.

`macro_fields` is an ordered list of `[alias, full_name]` pairs. Each legal
root entry is `[root_id, [presence_mask, present_values], series]`. Bit `i` in
the presence mask indicates whether macro field `i` is present. `present_values`
contains values in field order for set bits only; this preserves absent fields
without confusing them with JSON null. The root ID remains explicit at position
0. Root row order is the response index domain.

The response is exactly `{"candidate_index": n}`, with `n` a strict integer
enumerated by Pydantic as `0..N-1`. Booleans are rejected even though Python
models booleans as integers. The host resolves the root at that index from the
same ordered request, verifies the resolved ID equals the independently
reconstructed schema/domain entry at that position, and uses only that ID to
find the fresh native branch.

## Constraints

- Use a fresh decision-11 case from the independently audited arm-A endpoint
  at tick 19,200; independently replay every root forecast.
- Keep reversed root presentation order fixed before the call.
- Retain Qwen profile, serving settings, PydanticAI NativeOutput, the
  7,808-token prompt usage cap, fresh unique alias, resource checks, one-call
  maximum, and 800-tick delivery limit.
- If any response/schema/usage/resource/binding gate fails, deliver zero ticks
  and never retry or reuse its response.

## Follow-up experiment: rotate candidate presentation

Decisions 55–58 selected `protect_farm_17_prefecture`, which occupied the final
slot in each reversed (arm B) indexed menu. To test for a last-slot preference,
allow fresh successor runs to rotate the exact arm-B root list left by
`floor(root_count / 2)`. Follow this with a one-position left rotation to move
repeatedly selected roots away from the positions they occupied in the half
rotation. A decision-ID-derived offset can then vary root positions on each
continuation while remaining deterministic and independently auditable. Keep
the root set, forecasts, recent history, strict
`candidate_index` schema, one-call limit, 800-tick cap, native dispatch, and
independent replay unchanged. Store the presentation mode in run metadata and
have the independent successor auditor recompute the expected rotation from
the certified roots. The experiment is observational; it does not establish
policy quality by itself.

The default remains the existing reversed order. Enable rotation only for the
explicit counterbalance experiment. Reject rotation in `candidate_id` mode so
the tested behavior remains the strict indexed output path. The audit must
derive each allowed offset independently from the named mode. The
`rotate_decision` offset is the non-negative decision ID modulo root count.

## Validation and evidence

Test exact round-trip against the archived 55-root decision-10 table,
malformed masks/vectors/indexes, root order preservation, bounded integer
schema behavior, `candidate_index` to root-ID resolution, request binding,
mock-only full delivery and independent replay. Audit must validate the
positional table against the certified native case and report mock labels
accurately. Only then perform decision 11; actual usage and independent native
replay decide whether the request can be accepted and executed.


## Wait-delta forecast-series extension

After several absolute-series requests remained close to the context ceiling,
the wire format gained a lossless `wait_delta_v1` variant. A series row is
`[field_index, dh1, dh2, dh3]`; at horizon `h`, add `dh` to the matching
`wait_outcomes[h][field_index]` to recover the absolute forecast. Null continues
to mean inherit the wait value. The decoder validates numeric operands, removes
the encoding marker, and delegates to the prior codec's canonical decoder.
The audited host round-trips the complete table before it binds the root index
to the fresh native legal domain. No roots, native metrics, or macro attributes
are dropped or ranked.

Decisions 25 and 26 demonstrated accepted real requests at 7,477 and 7,166
prompt tokens respectively, both below the 7,808-token gate, with strict
integer-enum output and independent native replay. These two observations show
feasibility for those cases only; they do not establish stable selection or
campaign improvement.
