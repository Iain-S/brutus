# Recent-Root Prompt Hint Ablation

## Intent

Test whether naming the last accepted candidate in the system prompt anchors
the Qwen selector to repeat it. On decision 72, the frozen request named
`add_forum_district_3` as the last accepted root, and the model selected that
same root although `add_market_district_3` forecast 21 residents with food
versus zero for wait. The alternate market branch also forecast population
193 versus 189 for wait. The hinted arm chose the forum; a no-hint fork chose
theater and reached culture 25 at tick 64,000. On decision 73, another no-hint
call again chose theater while the market forecast retained its food-access
advantage; that delivery made no additional objective progress. These are
one-state observations and do not demonstrate a general causal effect or
policy-level reliability.

## Approaches

1. **Keep the hint unchanged:** preserves recent-action context, but cannot
   distinguish deliberate continuation from repetition caused by the hint.
2. **Ablate only the root-name hint (chosen):** run one indexed model choice
   from the same audited decision-72 base and exact forecast package, omitting
   only `Last accepted root: ...`. This directly tests the observed confound
   while retaining the legal domain, forecasts, output schema and game rules.
3. **Replace the hint with a service-outcome summary:** may better inform the
   model, but changes both history content and framing, so it cannot isolate
   whether the root name itself caused repetition.

## Requirements and limits

- Preserve all 57 legal candidates and all lossless forecast fields.
- Keep the same indexed PydanticAI response schema, model, temperature, token
  limit, and candidate presentation order as the audited decision-72 run.
- Omit only the appended recent-root sentence; do not change user prompt data.
- Keep exactly one model call and the normal native legality, 800-tick,
  independent replay, model evidence, resource and successor audit gates.
- Record the hint setting in run metadata and independently reconstruct the
  expected request from that setting. Historical runs without the setting
  retain the old default (hint enabled).
- Treat the comparison as one-state evidence. A changed choice does not prove
  general anchoring, reliable selection, or a better policy.

## Expected artifacts

Add an opt-in runner flag for the ablation and a focused unit test proving that
the default preserves the prior request while the opt-out changes only the
system message. Run the no-hint arm from the audited decision-71 source using
the already independently verified decision-72 forecast case. Continue from
that fork only if the delivered and audited outcome demonstrates useful native
progress.
