# Positional Native Menu Design

## Intent

The next Tarraco planner experiment needs the full native-grounded decision
context to fit under the existing local model request budget. The 55-root
successor payload was rejected at 8,192 prompt tokens. An offline prototype
round-tripped the exact table and reduced its user payload by 2,762 UTF-8 bytes.
This design carries that encoding through a mock-only run so its interpretation,
request binding, native delivery, and replay can be checked before another real
model request.

## Goals

- Preserve all legal root IDs, macros, baseline values, wait forecasts, horizon
  values, and per-root forecast series exactly.
- Explain positional field alignment explicitly in the system prompt.
- Keep the response as exactly one `candidate_id`, validated against the
  unchanged dynamic enum of legal roots.
- Exercise request binding, schema validation, one 800-tick mock delivery,
  forecast comparison, independent replay, and audit without a model API call.
- Record the resulting request size and native outcome as mock-only evidence.

## Non-goals and anti-goals

- Do not select or filter roots, rank them on the host, change native rules,
  change the output schema, or reuse the rejected `connect_farmland` response.
- Do not treat a mock choice or its native outcome as model evidence or policy
  improvement.
- Do not retry a real request or execute another real action in this protocol.
- Do not claim the prompt fits the token guard from byte counts alone.

## Approaches

1. **Keep keyed dictionaries.** This preserves the current model-facing
   representation but retains the repeated field keys that caused the payload
   to exceed the configured context budget.
2. **Use positional arrays with one field legend (chosen).** It is lossless,
   preserves the output contract and root identities, and has already shown
   exact round-trip behavior with lower serialized size. The prompt must define
   the array alignment and null semantics.
3. **Remove fields or candidates.** This might save more tokens, but it would
   violate the requirement to retain the complete native decision domain and
   evidence, so it is rejected.

The positional format is the chosen proposal because it changes payload
serialization alone. The standing instruction to continue authorizes carrying
this design through a mock audit; no real inference is authorized by this
design.

## Wire format

The payload retains decision metadata, goals, calendar, horizon ticks, root
IDs, macros, unavailable roots, and root count. It replaces keyed forecast
maps with:

- `fields`: ordered pairs `[short_key, full_native_metric_name]`;
- `base`: values in the same order as `fields`;
- each row in `wait_outcomes`: values in that same order;
- each root's `series`: rows `[field_index, horizon_1, horizon_2, horizon_3]`.

The three forecast slots correspond, in order, to `charged_horizon_ticks`.
For a root series slot, `null` means use that horizon's wait value for that
field. An absent series row also means the root has no override for that field
at any horizon. The field index selects exactly one entry in `fields`; it is
not a candidate index. Macros remain named and unchanged.

The host decoder rejects malformed field legends, duplicate aliases or native
names, wrong vector lengths, out-of-range or repeated indices, non-numeric
values, empty/redundant series, incomplete root tables, and any decoded table
that fails the existing compact-table structural checks. The decoded table is
compared with the pre-encoding table before prompt dispatch. The output remains
the exact one-field JSON object `{"candidate_id": <legal root id>}`.

## Constraints

- Source state remains the independently replayed A endpoint at tick 19,200.
- The complete fresh legal domain and six-month native forecasts remain
  independently certified.
- Existing Pydantic `NativeOutput` and dynamic `Literal` enum validation stay
  unchanged.
- One real HTTP attempt and 800-tick guard remain in force for any separately
  authorized future experiment; this protocol itself performs zero real calls.
- Native state, forecasts, fees, and victory rules are not changed.

## Validation and evidence

The exact archived 55-root request is the primary fixture. Require full decoded
table equality, byte-size comparison, malformed-index and malformed-vector
rejection, unchanged response schema/domain, and an end-to-end mock run through
request binding and replay. Audit must label the run `mock: true` and
`model_policy: false`; no model-choice or improvement claim may be inferred.

Any later real model call requires a separate run with the fresh positional
prompt, strict usage telemetry within the existing cap, verified model identity
and resource state, a complete typed response, and the existing native replay
and audit gates. If the token gate rejects it, no action is delivered and that
response is not retried.
