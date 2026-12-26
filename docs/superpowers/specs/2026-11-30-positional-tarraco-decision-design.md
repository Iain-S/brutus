# Positional Tarraco Decision Design

## Intent

The keyed prompt for decision 9 contained the full 55-root native forecast
menu but reached Ollama's full 8,192-token context and was rejected before
delivery. A lossless positional prompt now round-trips the complete table,
reduces its user payload by 2,762 bytes, and has passed a mock end-to-end
native replay audit. The next experiment will make one fresh model decision
from the verified tick-19,200 A endpoint using a new decision ID and newly
generated decision-10 forecasts.

## Goals

- Ask the same Qwen model profile to choose one of all fresh legal native roots
  using the positional prompt and strict Pydantic `NativeOutput` schema.
- Use one HTTP attempt only; accept it only if complete raw JSON, typed output,
  dynamic root identity, request binding, resource identity, and usage
  telemetry all pass, including `prompt_tokens <= 7808`.
- Deliver at most 800 native ticks, matching every primitive and the full
  selected native forecast checkpoint.
- Independently replay the full 19,200-tick source and any delivered action;
  audit final state, six diagnostics, maps, resources, and victory state.
- Preserve native simulation rules and all menu candidates and facts.

## Non-goals and anti-goals

- Do not reuse decision 9's rejected response or request; do not retry or repair
  any response from this experiment.
- Do not filter, rank, score, or reorder candidates on the host beyond the
  predeclared reversed presentation order.
- Do not change native mechanics, campaign objectives, or the Pydantic output
  schema. Do not claim victory, selection stability, or policy improvement
  unless independently established.
- A model response that exceeds the usage limit remains unaccepted and causes
  zero new native ticks.

## Approaches

1. **Repeat decision 9 with a compressed prompt.** This would reuse a decision
   ID whose one-call budget was exhausted, so it is rejected.
2. **Start a fresh decision 10 from the unchanged verified A endpoint (chosen).**
   It has a new decision ID, new forecasts, a new request binding and a
   separately audited one-call budget; it does not reuse any prior response.
3. **Continue the mock wait branch.** It tests elapsed simulation but provides
   no model choice or useful strategic evidence, so it cannot serve as the
   next planner experiment.

The standing user instruction authorizes autonomous continuation. This is a
new, separate real decision from the unchanged native endpoint; no prior
candidate is preselected or reused.

## Constraints

- Source: independently audited native-order arm A at tick 19,200.
- Create a fresh decision-10 case and independently replay its full 55-root,
  six-month forecast set before any call.
- Keep the positional v1 field legend, values, null semantics, reverse root
  order, Pydantic output model and settings unchanged from the audited mock.
- Keep resource identity checks and unique alias cleanup. No previous model
  placement or native-order alias may remain at dispatch time.
- One actual request, one accepted candidate maximum, and at most 800 new
  ticks. Rejection yields no delivery and ends this decision.

## Validation and evidence

Before the actual call, run a decision-10 mock from the fresh certified case
and require its independent audit/replay. For the real run, require one API
call and response; exact raw response versus typed Pydantic output; prompt
usage within 7,808 tokens; active alias/model identity before and after;
resource gates; exact candidate membership; exact 800-tick primitive and
forecast comparison; and a separate full native replay/audit. A rejected or
failed model request is preserved as zero-delivery evidence and never retried.
