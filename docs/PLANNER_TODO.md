# Campaign Planner Remaining Work

Updated: 2026-12-26. D223 bankruptcy, the D224-D278 audited continuation, D279 scenario loss, the D83 rebranch through D198, D199-D202 bankruptcy, the D194 rebranch through D206, and the D170 rebranch through D249, D236 terminal defeat, D237-D238 late-branch audits, and D281-D437 continuation and terminal experiments are recorded in
[results](PLANNER_RESULTS.md#crowded-map-housing-recovery-and-campaign-continuation-2026-12-0102).
Enum-free mechanism protocol: `a4b6d236`;
temperature-profile protocol: `b5100ee5`;
candidate-only protocol: `b537c37c`;
row/enum diagnostic protocol: `36251323`;
compact-menu protocol: `da32101e`;
bounded continuation: `e5ff0023`; receding-pilot protocol: `e298e441`;
complete-root selection protocol: `ca6926ba`;
native root/horizon protocol: `132dcbbd`;
channel-diagnostic source: `4f9682f1`;
frozen-order source: `56519054`; compound-model source:
`03089798`; preview foundation: `3ce633ac`.
See [results and evidence](PLANNER_RESULTS.md) before interpreting progress.

## Latest Native Continuation

- [x] Audit the one-state recent-root hint ablation. The hinted decision-72
  branch selected forum and stayed at culture 0; removing only the hint selected
  theater and reached culture 25. This is one-state evidence, not a general
  causal or selector-reliability result.
- [x] Continue the no-hint fork for one fresh decision. At decision 73 the
  model selected theater again while the full native forecasts showed the
  market candidate improving population (193 vs 189 for wait) and food access
  (21 residents vs 0). Native replay and independent audit passed; there was
  no further objective progress at tick 64,800.
- [x] Add a presentation-only selection view with host-computed, unweighted
  deltas for the five native victory goals against wait, retaining every legal
  root, every original forecast field, candidate order and the indexed output schema.
  Verify the derived values and exact prompt reconstruction before dispatch.
  On one identical frozen state, prompt usage rose from 4,837 to 6,309 tokens;
  the choice changed from theater to school, with culture subsequently rising
  from 25 to 40. This is a one-state presentation contrast, not general
  reliability evidence.
- [x] Continue goal-view deliveries through D80 under the established schema,
  legality, budget, forecast and independent replay gates. D74, D75, D77 and
  D79 each selected housing expansion and raised population by 30, 30, 20 and
  28. D76's market and D80's farm-protection actions produced no immediate
  food-service or victory-metric progress; D78's gift raised favor to 41 while
  reducing savings to 9. The D80 replay and successor audit passed. These
  outcomes do not establish a winning or consistently improving policy.
- [x] Inspect D80's independently replayed native forecast receipts and base
  constraints. At 4,800 ticks, market district 3 forecasts 21 more fed
  residents than wait but population 4 higher; farm protection forecasts
  population 20 higher with no food-coverage gain. All forecast zero fountain
  access. The water-supply branch includes two staffed, supplied fountains
  but no fountain-served homes. Of 57 base homes, 22 pass next-level
  goods/services and 10 pass cached desirability. Keep these as separate
  tradeoffs, not a score.
- [x] Test host-computed service/housing deltas beside the five victory-goal
  deltas on the same frozen D80 state. The first two-table layout exceeds
  context headroom (8,192 > 7,808 tokens) and is rejected before action.
  Compact to one combined row per root; all 53 roots and source reconstruction
  pass. The compact prompt uses 7,185 tokens and selects granary district 2,
  while the goal-only prompt selected farm protection. Independent replay and
  successor audit pass; population rises 307 to 311 after 800 ticks, with no
  food/fountain or victory-rating gain. One state does not establish stability
  or policy improvement.
- [x] Continue the compact fork through D83. D81–D83 full successor forecast
  menus, model calls, source audits and native replays passed at 7,339, 7,447
  and 7,696 prompt tokens. D81 added food access for 28 residents and raised
  max house level to 2 while population fell by 8. D82 raised population and
  savings by 8, with no added food access and health down 2. D83 raised
  population by 8 and food access by 8, with culture/prosperity unchanged and
  treasury down to 128. This is one path; selection stability and policy
  improvement remain unestablished. Monitor headroom as context usage nears
  the 7,808-token limit.
- [ ] Prepare and independently replay the full successor forecast menu from
  D83. Continue only within the unchanged schema, legality, budget, headroom
  and native replay gates; track food/fountain access, staffing, housing,
  health, all victory goals and finances as separate outcomes. Do not add a
  score or prescribed action sequence.
- [ ] Continue actual native deliveries only when their selected root passes
  the existing schema, legality, budget, forecast and independent replay gates;
  keep the campaign objective as the completion criterion.

## Active Continuation

- [x] Test grounded two-root ToolOutput comparisons. Qwen stops at an incorrect
  row-bound quote after two calls; Phi stops at output exhaustion after one.
  Preserve both failures and leave stability unassessed.
- [x] Prove the previous 40,000-tick limit cannot reach the peace goal. Verify
  the unchanged 16,800-tick prefix under administrative max_ticks=200000 with
  native state, six diagnostics, map hashes and parsed trace equality.
- [x] Specify and validate NativeOutput with candidate-ID keyed quotes, exact
  complete outbound schemas, strict native factual validation and independent
  source/wire/resource auditing. Resolve fresh review findings before inference.
- [x] Run and independently audit the two separately bounded model cohorts.
  Qwen passes all six native-quote/order/repeat gates; Phi stops at an incorrect
  native quote after one complete schema-valid reply.
- [x] Test Qwen over the complete 45-root domain with native quotes. It stops
  after one schema-valid reply quoting current population as a future value.
- [x] Test host-resolved comparison coordinates with all 45 roots. The first
  schema-valid reply selected equal native values and was rejected; no action.
- [x] Regenerate all 45 native forecasts under the longer administrative limit.
  Exact roots, 270 full checkpoints and 216,000 counterfactual action records
  match, with full base restoration. No new policy ticks.
- [x] Test staged complete-domain selection. Two exact native witnesses at the
  first node choose different roots with reversed rows; stop after two calls.
  No stable-selector pass or native action follows.
- [ ] Measure two separately specified short native rollouts of the explicitly
  order-sensitive policy. Keep complete-domain schema, native legality, state
  binding, forecast and independent replay gates. Report each arm separately;
  this does not establish numerical understanding or presentation stability.
- [ ] Continue toward repeated native progress and a win under an adequate
  administrative time budget. Reassess generic placement coverage if native
  evidence exposes a limitation; do not invent a required goods/build sequence.

## Completed Checkpoint: Native Compound Previews

The native two-step interface and engineering controls are implemented. The
separate compound experiment is now evaluated below; the standard planner is unchanged.

- [x] Define a bounded short-plan interface, initially two steps, and how
  future actions are identified without trusting stale candidate objects.
- [x] Regenerate and validate legal candidates in each simulated successor
  state. A legal first action must not authorize an unchecked second action.
- [x] Preview compound plans inside an outer native snapshot; restore the
  base state on success, invalid future action, termination, or exception.
- [x] Charge actual action and observation ticks against the real budget.
  Include an equal-time wait control; do not compare unequal simulated time.
- [x] Record per-step legality, messages, rewards, ticks, costs, staffing,
  food and ratings, plus final native diagnostic payloads.
- [x] Add focused unit tests before implementation, covering invalid and
  stale successors, budget exhaustion, terminal states, and restoration.
- [x] Recheck native health, then prove compound rollback and independent
  replay against all six diagnostic endpoints before trusting forecasts.
- [x] Obtain source review and commit verified source changes separately
  from generated artifacts and the user's staged model files.

## Completed Checkpoint: Bounded Model Feasibility Evaluation

The separate audited command and sequential proposal protocol are documented in
`python/examples/PLANNER.md`. Four decisions/twelve model calls deliver 6400 ticks
and pass independent protocol audit and native replay. Final population is 49
with fountain coverage 49; food delivery/culture/prosperity remain zero. The
model declines one second water build, but better campaign play is not established.
A legal first step still never authorizes an unchecked second action.

- [x] Run a small audited experiment with model-proposed short plans only
  after native controls pass. Do not supply a hand-picked winning sequence.
- [x] Compare explicit native goal and state outcomes at equal charged time,
  without introducing human-weighted scores or changing simulation rules.
- [x] Keep proposal validity, forecast reliability, action execution, and
  strategic improvement as separate acceptance gates.
- [x] Record failures as failures; do not weaken validation or replay checks
  to promote a run. Distinguish predicted outcomes from delivered outcomes.
- [x] Decide from evidence whether planning depth helps or whether model
  capability, lookup anchoring, or tool coverage needs separate investigation.
  A larger model is an option to evaluate, not an established requirement.

## Completed Checkpoint: Frozen Selection Presentation Diagnosis

- [x] Use the frozen audited comparisons to examine selection of additional
  construction with no improvement in named native goal/service endpoints and
  lower treasury. Do not infer verified reasoning from ID-only answers.
- [x] Run a separately controlled presentation diagnostic on the frozen late
  comparisons: all six row/schema orders on two states plus two exact repeats.
  Both repeated controls agree, while choices change with presentation. This
  does not isolate root selection, search breadth, model capability or horizon.
- [x] Account for food/staffing and annual-rating timescales before choosing
  a longer native evaluation. Keep all legal choices available and avoid a
  prescribed winning sequence or human-weighted score.

The fourteen-call input probe makes no native actions and creates no new native
save. Facts, labels and system instructions are retained; row/schema order change
together under one fixed seed. Do not describe the result as a first-item rule,
general model diagnosis or improved campaign play. See results for the full table.

## Next Checkpoint: Selection Capability And Native Planning

- [x] Run the separately bounded installed-thinking-profile canary on frozen
  facts. Two instruct controls reproduce, but the thinking final field is empty;
  reject it and stop after three calls. Preserve the failed archive and original
  gates, including the metadata presentation false alarm. No native actions.
- [x] Run a separate bounded channel diagnostic varying only provider `format`.
  Schema reproduces empty final/wrong-channel output; omission hits the hard
  deadline. Stop after two attempts/one response, before repeated controls.
  Evidence integrity passes, but no usable final answer or causal schema result
  is established. Never reinterpret thinking or retroactively promote failures.
- [x] Try Pydantic AI ToolOutput in an isolated throwaway environment. The
  instruct control returns one exact schema-valid compound tool call. Thinking
  effort=medium is rejected before generation; a separately recorded default-mode
  follow-up times out. Three attempts/two responses, no automatic retries or
  native actions; temporary aliases removed and original environment preserved.
- [x] Compare instruct ToolOutput on the same frozen native facts: three cyclic
  orders per state plus two exact repeats, eight valid calls total. Both repeats
  agree; both states change choices with order. Five of six balanced choices
  match the historical ID-only subset. Schema validity is established for these
  calls; selection reliability and strategic improvement are not. Reverse orders
  and causal isolation of the library effect remain untested.
- [ ] Establish selection reliability with a separately scoped capability or
  selection-mechanism comparison using the same audited native facts, balanced
  presentation and repeated controls. A stronger or reasoning model is an option
  to evaluate, not an established requirement. Do not merely put a desired answer
  first or introduce a human-ranked strategy score.
  The later complete 45-root compact-menu control again changes choice with
  presentation: granary/housing/granary for original/reversed/exact repeat.
  All outputs and context limits pass, but no action is authorized. Use these
  verified full-menu facts for a separate capability/profile comparison before
  extending the unchanged adaptive controller. Those jointly reversed calls do
  not isolate row and enum order; the subsequent diagnostic below does.
- [x] Separate forecast-row order from tool-schema enum order on the complete
  frozen 45-root state. Six conditions AA/BB/AB/BA/BB/AA yield granary/general
  housing/actor colony/farm-worker housing/general housing/granary. Both exact
  repeats reproduce; all four cells differ. All six outputs and headroom checks
  pass; independent audit verifies all native facts and only the two intended
  order changes. No native actions, score, root filtering or majority vote.
  This is one state/seed with no crossed-cell repeats, not general causal
  identification. Both presentation factors matter in the observed matrix;
  avoid another unchanged permutation-only study as the next strategic step.
- [x] Compare a separately scoped temperature-zero profile on the identical
  complete facts. Eight valid calls include fresh .7 AA/BB controls, four zero
  cells and exact zero AA/BB repeats. Both controls/repeats reproduce, but the
  four zero cells still differ; AB changes actor colony to temple. Independent
  evidence and headroom pass; native_delivery_authorized=false, no native action.
  Lower temperature alone does not resolve this state's presentation sensitivity.
- [x] Check offline enum-free provider-schema feasibility while preserving the
  strict 45-ID Literal host validator and duplicate-key/extra-field gates. All 45
  legal IDs pass and seven invalid cases reject. No actual SDK wire, model
  selection or native outcome is claimed from this Pydantic-only check.
- [x] Test the enum-free output mechanism separately: first inspect actual
  emitted Pydantic AI tool schemas and prove all invalid-ID/type/key cases still
  reject without retry or execution. Then compare balanced presentations and
  baseline controls on the complete frozen facts. Keep every legal root and all
  native fields; never weaken final acceptance to obtain a preferred answer.
  Any native delivery needs its own predeclared complete evidence/stability gate.
  Actual SDK mocks accept all 45 legal IDs and reject eight invalid/unsafe cases
  without retry. Six real calls pass schema/domain/headroom checks; controls
  reproduce, but enum-free choices disagree and the exact reversed-row repeat
  changes granary district 1 to district 2. Independent audit passes, both
  execution gates fail, and no native action occurs. Enum-free prompts use 6933
  tokens versus controls' 7218. This does not establish strategic improvement or
  a backend cause for non-reproduction.
- [ ] Choose a different selector-capability or comparison mechanism
  for the same native facts. Lower temperature and enum removal have both failed
  the predeclared consistency gate. Preserve strict validation and report failures;
  do not select an attractive answer, add a majority fallback, or extend the
  unchanged controller. Larger models or staged grounded comparisons remain
  options to scope and validate, not established solutions.
- [x] Measure complete existing root-menu forecasts at monthly horizons from
  the verified 6400-tick base. All 20 legal macros plus their idle continuations
  are covered (wait is one of the 20), through 9600 ticks each. Every rollback
  and all 240 monthly checkpoints pass independent primitive replay. No new model
  choice, delivered policy progress, rule change or winning sequence is imposed.
- [x] Distinguish food/staffing timing from annual rating updates empirically.
  Food-macro workers first appear at month 3, fed residents at month 5 (monthly
  samples), and 57 residents have food by year end. Short 800/1600 forecasts miss
  that food delivery; school/library/theater culture gains are visible by month
  1. The wait control also gains annual prosperity 5/peace 2, so those ratings
  alone do not establish construction value.
- [x] Test complete root forecasts in short/long profiles with original/reverse
  orders and exact ABBA repeats: eight valid calls all choose wheat supply.
  Added late outcomes do not change the choice on this state. Earlier order
  failures and broader selection reliability remain unresolved.
- [x] Apply the predeclared unique-choice gate, regenerate native legality and
  deliver one selected macro plus the fixed idle continuation. All twelve monthly
  checkpoints match forecasts; the full 16000-tick trace independently replays.
  Final population 103, fed residents 57, house level 2, treasury 6503 and fountain
  coverage 34, compared with native wait's 42/0/1/7308/42. No campaign win.
- [x] Prepare all 34 legal roots at the new actual state with six-month forecasts;
  verify exact rollback, all 204 monthly checkpoints by independent primitive
  replay, and lossless sparse encoding of all declared forecast fields.
- [x] Attempt the bounded receding pilot. First response has a legal candidate
  but omits required decision_id; reject and stop after one request/response,
  without retries, execution or altered budgets. Error status remains. Full
  16000-tick actual trace and six diagnostics independently replay unchanged.
- [x] Test a separately specified candidate-only output contract, binding
  decision/request/native-state identity in the host. Preserve the rejected
  two-field response; do not salvage it. Require strict schema/domain validation,
  order/repeat controls, headroom/deadline limits and native delivery/replay gates.
  Three valid calls agree on worker housing and deliver 800 verified ticks:
  population 114, farm workers 10, food coverage 57 and treasury 6263. Host-bound
  requests and full actual replay pass. The original run remains ERROR because
  of a later path-shadowing bug; its preserved result is one valid partial step.
- [x] Diagnose/fix the orchestration path overwrite in a copied continuation,
  with red/green regression, eleven passing offline checks and fresh review.
  Recheck all 45 successor roots independently before resuming within the
  original combined three-decision/nine-call bound. The first resumed response
  exceeds prompt headroom (8126 > 7808); reject without action or retry. Both
  failed records remain failed and the unchanged actual trace independently replays.
- [x] Restore complete-menu context headroom on the verified 45-root state with
  separately specified lossless encoding. All facts and 3105 forecast values
  per table are preserved. Actual prompt usage falls 8126 -> 7218 tokens, below
  unchanged 7808 allowance; all three output/binding/headroom checks pass.
  Choices disagree with presentation, so execution stops with zero new ticks;
  audit records pilot_passed=false and the unchanged 16800-tick trace replays.
- [ ] Recheck complete-menu context headroom on every future successor state.
  If another menu exceeds the limit, first prove further lossless compression or
  validate a larger context with actual usage evidence. Preserve every legal
  root, forecast field, strict output/binding gate and reserved headroom. Do not
  rerun known oversized requests or treat mock counts as real headroom proof.
- [ ] Demonstrate bounded repeated decisions from the new actual state,
  regenerating complete native forecasts and verifying each successor. The
  two-field pilot has zero new decisions; candidate-only delivers one before an
  orchestration error, and its continuation hits the context gate. Repeated
  adaptive control remains unestablished. The compact encoding clears context
  on 45 roots but fails selection agreement, delivering no additional decision.
  Separate decision cadence from preview horizon; the one-year idle delivery check is not an
  established efficient control policy. Recheck context headroom as the domain
  grows, keep every legal choice, and report food/service/finance tradeoffs and
  native goal progress without a weighted score or prescribed sequence.
  Do not spend more calls on the unchanged thinking profile; any new model,
  prompt or budget needs a separately scoped experiment.
- [ ] Require demonstrable delivered multi-goal progress before promoting the
  compound policy or extending it unchanged toward a whole-campaign attempt.
- [x] Resume D84 after verifying the pinned runner sends inference only to local
  Ollama at 127.0.0.1:11434 with proxy environment routing disabled. The v2
  response passed schema validation but exceeded the unchanged prompt gate
  (7970 > 7808) and delivered no action. Versioned v3 drops repeated root IDs
  only from the appended summary; all legal roots and original forecasts stay
  intact. Its real prompt used 7623 tokens, selected `expand_housing`, and
  passed native delivery, independent replay, and audit. This single delivery
  reduced population and treasury, held food access, and did not improve a
  victory metric. Five focused v2/v3 view tests pass; the D83 v2 audit still
  passes under the updated auditor. Do not infer strategy or policy improvement.
- [x] Continue D85 with v3 after all 54 legal-root forecasts independently
  replayed. The request used 6,815 tokens; `adjust_tax_down` passed output,
  native delivery, replay, and audit gates. Population fell by 16, treasury by
  30, and favor by 5; food access held. This did not advance a victory metric.
- [x] Continue D86 after all 54 legal-root forecasts independently verified.
  The v3 request used 6,936 tokens; `add_market_district_3` passed native
  delivery, independent replay, and audit. Population rose by 26, while food
  access held. Treasury rose by 5,927 and food stocks fell by 1,400; the
  selected 800-tick forecast matched actual exactly. Longer food-coverage
  values are forecasts, not delivered results.
- [x] Continue D87 across all 55 independently replayed legal roots. The v3
  request used 6,914 tokens; `adjust_tax_down` passed native delivery, replay,
  and audit. Population rose by 10 and food access by 35, while food stocks
  fell by 700. Fountain access and victory metrics did not change.
- [x] Continue D88 after 55 legal-root forecasts independently verified. The
  v3 request used 6,861 tokens; `expand_housing` passed native delivery,
  replay, and audit. Population rose by 14, food access by 21, and prosperity
  by 4. Favor and treasury fell; fountain access remained zero. This is a
  delivered native outcome, not evidence of policy causality or a win.
- [x] Continue D89 with all 56 legal roots independently replayed. The v3
  request used 7,100 tokens; `expand_housing` passed native delivery, replay,
  and audit. Population rose by 43, food access by 2, and prosperity held at 4.
  Treasury fell and blocked houses rose; report this tradeoff without claiming
  a win or stable policy.
- [x] Continue D90 after all 56 legal roots independently replayed. The v3
  request used 7,461 prompt tokens; `expand_housing` passed native delivery,
  independent replay, and audit. Population rose by 41 and food access by 28;
  prosperity and culture held. Treasury fell and fountain access remained
  zero. This remains one audited path, not a win or stable-policy result.
- [x] Continue D91 after all 56 legal roots independently replayed. The v3
  request used 7,130 prompt tokens; `expand_housing` passed native delivery,
  independent replay, and audit. Population rose by 38 and food access by 4;
  prosperity and culture held. Treasury fell and fountain access remained
  zero. This remains one audited path, not a win or stable-policy result.
- [x] Continue D92 after all 56 legal roots independently replayed. The v3
  request used 7,174 prompt tokens; `establish_water_supply_district_2` passed
  native delivery, independent replay, and audit. Fountain access rose from 0
  to 52 residents, while population and treasury fell. Food access held. This
  is first delivered fountain coverage in this branch, not a win or stable
  policy result.
- [x] Continue D93 after all 56 legal roots independently replayed. The v3
  request used 7,127 prompt tokens; `send_modest_gift` passed native delivery,
  independent replay, and audit. Favor rose by 3 while population and services
  held. Treasury and savings fell. This remains one audited path, not a win or
  stable-policy result.
- [x] Continue D94 after all 56 legal roots independently replayed. The v3
  request used 7,225 prompt tokens; `send_generous_gift` passed native delivery,
  independent replay, and audit. Favor rose by 3 while population and services
  held. Treasury, personal savings, and food stocks fell. This remains one
  audited path, not a win or stable-policy result.
- [x] Continue D95 after all 55 legal roots independently replayed. The v3
  request used 7,106 prompt tokens; `add_doctor_district_2` passed native
  delivery, independent replay, and audit. Health rose by 2; population,
  services, and victory metrics held. Treasury fell while food stocks and
  savings rose. This remains one audited path, not a win or stable-policy
  result.
- [x] Continue D96 after all 55 legal roots independently replayed. The v3
  request used 7,174 prompt tokens; `add_library_district_2` passed native
  delivery, independent replay, and audit. Health rose by 2 while population,
  services, and victory metrics held. Treasury fell, with food stocks and
  savings rising. This remains one audited path, not a win or stable-policy
  result.
- [x] Continue D97 after all 55 legal roots independently replayed. The v3
  request used 6,982 prompt tokens; `add_forum_district_2` passed native
  delivery, independent replay, and audit. Culture rose from 40 to 60 and
  cleared its target. Health rose by 2; population, food, fountain access, and
  favor held. Treasury and food stocks fell. The campaign is still un-won.
- [x] Continue D98 after all 55 legal roots independently replayed. The v3
  request used 6,894 prompt tokens; `landscape_district_1` passed native
  delivery, independent replay, and audit. Culture stayed above target and
  health rose by 2, but population fell by 30. Services held, blocked houses
  fell, and treasury fell. The campaign remains un-won.
- [x] Continue D99 after all 55 legal roots independently replayed. The v3
  request used 6,956 prompt tokens; `protect_farm_40_prefecture` passed native
  delivery, independent replay, and audit, but farm workers fell from 20 to 14
  and population fell by 4. Health rose by 2 and stocks rose, while treasury
  fell. Culture and services held. This remains one audited path, not a win or
  stable-policy result.
- [x] Continue D100 after all 56 legal roots independently replayed. The v3
  request used 6,928 prompt tokens; `landscape_district_1` passed native
  delivery, independent replay, and audit. Population rose by 12, farm workers
  recovered from 14 to 20, and fountain access rose by 8. Culture held above
  target, while prosperity, favor, and health fell. This remains one audited
  path, not a win or stable-policy result.
- [x] Continue from the audited D100 state after all 55 D101 legal-root
  forecasts independently verified. The v3 request used 6,813 prompt tokens;
  `add_actor_colony_district_0` passed native delivery, independent replay, and
  audit. Population, culture, prosperity, favor, food access, and fountain
  access held; covered population rose by 39. Health fell by 2, treasury by 98,
  and food stocks by 1,000, while savings rose by 8. The campaign remains
  un-won; this is one audited path, not evidence of stable policy improvement.
- [x] Continue from the audited D101 state after all 55 D102 legal-root
  forecasts independently verified. The v3 request used 6,875 prompt tokens;
  `landscape_district_3` passed native delivery, independent replay, and audit.
  Population, ratings, and service counts held, while covered population fell
  by 23. Treasury fell by 86; food stocks and savings rose. The campaign
  remains un-won; this is one audited path, not stable-policy evidence.
- [x] Continue from the audited D102 state after all 55 D103 legal-root
  forecasts independently verified. The v3 request used 6,818 prompt tokens;
  `adjust_wages_down` passed native delivery, independent replay, and audit.
  Food access rose by 14 and covered population by 50; stocks and savings also
  rose. Favor fell by 5 and treasury by 33, while population, culture,
  prosperity, health, and fountain access held. The campaign remains un-won.
- [x] Continue from the audited D103 state after all 55 D104 legal-root
  forecasts independently verified. The v3 request used 7,062 prompt tokens;
  `adjust_wages_up` passed native delivery, independent replay, and audit.
  Health rose by 2 and food stocks and savings rose; other service counts held.
  Treasury fell by 34. This single delivery partially reversed D103's wage
  adjustment and does not establish a stable policy.
- [x] Continue from the audited D104 state after all 55 D105 legal-root
  forecasts independently verified. The v3 request used 7,008 prompt tokens;
  `add_granary_district_2` passed native delivery, independent replay, and audit.
  Health rose by 2 and food stocks by 100, while food access held. Population
  fell by 5, farm workers by 6, and covered population by 71; favor fell by 3
  and treasury by 143. Savings rose by 8. The campaign remains un-won.
- [x] Continue from the audited D105 state after all 55 D106 legal-root
  forecasts independently verified. The v3 request used 7,411 prompt tokens;
  `add_actor_colony_district_2` passed native delivery, independent replay, and
  audit. Health rose by 2 and stocks by 200, while food access and farm staffing
  held. Covered population fell by 78 and treasury by 107; savings rose by 8.
  No victory metric advanced and the campaign remains un-won.
- [x] Continue from the audited D106 state after all 55 D107 legal-root
  forecasts independently verified. The v3 request used 7,381 prompt tokens;
  `send_generous_gift` passed native delivery, independent replay, and audit.
  Favor and health rose by 5 and 2; covered population rose by 64. Population,
  food access, and farm staffing held. Savings fell by 73, food stocks by 100,
  and treasury by 37. This remains one audited path, not policy evidence.
- [x] Continue from the audited D107 state after all 54 D108 legal-root
  forecasts independently verified. The v3 request used 7,178 prompt tokens;
  `add_theater_district_2` passed native delivery, independent replay, and audit.
  Health rose by 2 and covered population by 80; population and services held.
  Treasury fell by 107, while savings rose by 8. Culture was already above
  target and did not advance. The campaign remains un-won.
- [x] Continue from the audited D108 state after all 54 D109 legal-root
  forecasts independently verified. The v3 request used 6,536 prompt tokens;
  `adjust_wages_down` passed native delivery, independent replay, and audit.
  Health, stocks, savings, and farm staffing rose; favor and fountain access
  held. Population and food access fell by 7, covered population by 7, and
  treasury by 33. The campaign remains un-won.
- [x] Continue from the audited D109 state after all 55 D110 legal-root
  forecasts independently verified. The v3 request used 6,624 prompt tokens;
  `adjust_wages_up` passed native delivery, independent replay, and audit.
  Health and food stocks rose; population, food access, and farm staffing held.
  Covered population fell by 116 and treasury by 38, while savings rose by 8.
  The campaign remains un-won.
- [x] Continue from the audited D110 state after all 55 D111 legal-root
  forecasts independently verified. The v3 request used 6,629 prompt tokens;
  `add_temple_district_2` passed native delivery, independent replay, and audit.
  Covered population rose by 89; health fell by 2, food stocks by 700 and
  treasury by 89, while savings rose by 8. Population and food access held.
  The campaign remains un-won.
- [x] Continue from the audited D111 state after all 55 D112 legal-root
  forecasts independently verified. The v3 request used 6,435 prompt tokens;
  `send_generous_gift` passed native delivery, independent replay, and audit.
  Covered population rose by 22 and food stocks by 200, while population fell
  by 5, prosperity by 2, favor and health by 2, savings by 63 and treasury by
  33. Food access, fountain access and culture held. The campaign remains
  un-won.
- [x] Continue from the audited D112 state after all 53 D113 legal-root
  forecasts independently verified. The v3 request used 6,250 prompt tokens;
  `adjust_wages_down` passed native delivery, independent replay, and audit.
  Food stocks rose by 800 and savings by 8, while population fell by 5, covered
  population by 100, health by 2, farm workers by 1 and treasury by 36.
  Culture, prosperity, favor, food access and fountain access held. The campaign
  remains un-won.
- [x] Continue from the audited D113 state after all 54 D114 legal-root
  forecasts independently verified. The v3 request used 6,341 prompt tokens;
  `expand_housing` passed native delivery, independent replay, and audit.
  Population, coverage and farm staffing held; savings rose by 8, while
  treasury fell by 95, food stocks by 1,400 and health by 2. The campaign
  remains un-won.
- [x] Continue from the audited D114 state after all 53 D115 legal-root
  forecasts independently verified. The v3 request used 6,697 prompt tokens;
  `add_forum_district_0` passed native delivery, independent replay, and audit.
  Food stocks rose by 100 and savings by 8, while population fell by 15,
  covered population by 60, health by 12 and treasury by 123. Farm staffing,
  culture, prosperity, favor and food access held. The campaign remains
  un-won.
- [x] Continue from the audited D115 state after all 55 D116 legal-root
  forecasts independently verified. The v3 request used 7,127 prompt tokens;
  `house_farm_workers_98` passed native delivery, independent replay, and audit.
  Covered population rose by 88 and health by 2, while population fell by 48,
  farm workers by 1, food stocks by 500 and treasury by 293. Savings rose by 8;
  culture, prosperity, favor and food access held. The campaign remains
  un-won.
- [x] Continue from the audited D116 state after all 53 D117 legal-root
  forecasts independently verified. The v3 request used 7,034 prompt tokens;
  `adjust_wages_up` passed native delivery, independent replay, and audit.
  Health, food stocks and savings rose slightly; population fell by 48, farm
  workers by 3, covered population by 4 and treasury by 26. Culture, favor and
  food access held. The campaign remains un-won.
- [x] Continue from the audited D117 state after all 53 D118 legal-root
  forecasts independently verified. The v3 request used 7,086 prompt tokens;
  `expand_housing` passed native delivery, independent replay, and audit.
  Health and stocks rose slightly, while population fell by 6, coverage by 24,
  farm workers by 1 and treasury by 89. The campaign remains un-won.
- [x] Continue from the audited D118 state after all 54 D119 legal-root
  forecasts independently verified. The v3 request used 7,502 prompt tokens;
  `add_actor_colony_district_2` passed native delivery, independent replay, and
  audit. Population rose by 34, food access by 5, covered population by 35,
  health by 2, stocks by 200 and farm workers by 1; savings rose by 8 and
  treasury fell by 84. The campaign remains un-won.
- [x] Continue from the audited D119 state after all 54 D120 legal-root
  forecasts independently verified. The v3 request used 7,330 prompt tokens;
  `expand_housing` passed native delivery, independent replay, and audit.
  Population rose by 70, food access by 4, fountain access by 9, health by 2,
  food stocks by 200, savings by 8, and farm workers by 7. Covered population
  fell by 88 and treasury by 105; other victory ratings held. This is mixed
  one-decision movement and does not establish stability or policy improvement.
- [x] Continue from the audited D120 state after all 46 D121 legal-root
  forecasts independently verified. The v3 request used 6,473 prompt tokens;
  `expand_housing` passed native delivery, independent replay, and audit.
  Population rose by 79, food access by 5, health by 2, food stocks by 800,
  savings by 8, and farm workers by 3; fountain access held. Covered population
  fell by 2 and treasury by 108. This is another mixed one-decision result, not
  evidence of selection stability or whole-policy improvement.
- [x] Continue from the audited D121 state after all 54 D122 legal-root
  forecasts independently verified. The compact-v3 presentation exceeded the
  strict 7808-token gate by 11 tokens under both rotated and native root order;
  neither request delivered an action. The base indexed request with the same
  complete root set and certified forecasts used 5,714 prompt tokens.
  `send_generous_gift` passed native delivery, independent replay, and audit.
  Population rose by 57, covered population by 76, and favor by 1. Residents
  with food fell by 13, savings by 65, treasury by 50, and health by 2; stocks,
  fountain access, and farm workers held. This remains mixed one-decision
  evidence; stability and policy improvement are unestablished.
- [x] Continue from the audited D122 state after all 53 D123 legal-root
  forecasts independently verified. The base indexed request used 5,944 prompt
  tokens; `send_modest_gift` passed native delivery, independent replay, and
  audit. Population rose by 29, residents with food by 54, covered population
  by 57, and max house level advanced from 2 to 3. Food stocks fell by 100,
  health by 2, savings by 15, and treasury by 53; favor, fountain access, and
  farm workers held. This is one notable service/housing outcome, not evidence
  of selector stability or whole-policy improvement.
- [x] Continue from the audited D123 state after all 52 D124 legal-root
  forecasts independently verified. The base indexed request used 5,457 prompt
  tokens; `add_granary_district_3` passed native delivery, independent replay,
  and audit. Population rose by 28, residents with food by 23, and covered
  population by 73. Food stocks fell by 1,400, treasury by 155, favor by 2, and
  health by 1; savings rose by 8, while fountain access, farm staffing, and max
  house level held. This is a pronounced service/stock tradeoff over one step.
- [x] Continue from the audited D124 state after all 52 D125 legal-root
  forecasts independently verified. The base indexed request used 5,540 prompt
  tokens; `add_granary_district_3` repeated D124's root and passed native
  delivery, independent replay, and audit. Population rose by 8, food stocks by
  700, residents with food by 8, and savings by 8. Covered population fell by
  47, treasury by 153, health by 2 and farm workers by 3; favor, fountain
  access, and max house level held. This is mixed repeat-root evidence, not
  evidence of selector stability or whole-policy improvement.
- [x] Continue from the audited D125 state after all 53 D126 legal-root
  forecasts independently verified. The base indexed request used 5,781 prompt
  tokens; `send_modest_gift` passed native delivery, independent replay, and
  audit. Population rose by 4 and farm workers by 1, while residents with food
  fell by 10, covered population by 14, stocks by 100, savings by 15, treasury
  by 54, and health by 2. Favor, fountain access, and max house level held.
  This one-step favor hold does not show whole-policy improvement.
- [x] Continue from the audited D126 state after all 52 D127 legal-root
  forecasts independently verified. The base indexed request used 5,852 prompt
  tokens; `add_granary_district_3` repeated D125's root and passed native
  delivery, independent replay, and audit. Residents with food held; stocks,
  savings, health, and farm workers rose slightly. Population fell by 4, covered
  population by 30, and treasury by 161; favor, fountain access, and max house
  level held. This repeat root did not establish selector stability or
  whole-policy improvement.
- [x] Continue from the audited D127 state after all 53 D128 legal-root
  forecasts independently verified. The base indexed request used 6,011 prompt
  tokens; `send_modest_gift` passed native delivery, independent replay, and
  audit. Population held; residents with food rose by 14, coverage by 5, health
  by 1, and farm workers by 1. Food stocks fell by 900, savings by 14, and
  treasury by 55; favor, fountain access, and max house level held. This is
  modest service movement with a large stock cost, not a policy-improvement
  result.
- [x] Continue from the audited D128 state after all 52 D129 legal-root
  forecasts independently verified. The base indexed request used 5,738 prompt
  tokens; `adjust_wages_down` passed native delivery, independent replay, and
  audit. Covered population rose by 86 and stocks by 300; residents with food,
  population, health, and fountain access held. Farm workers fell by 3, favor
  by 5, and treasury by 49; savings rose by 8. This large one-step coverage
  change merits follow-up but does not establish durable improvement.
- [x] Continue from the audited D129 state after all 52 D130 legal-root
  forecasts independently verified. The base indexed request used 5,826 prompt
  tokens; `adjust_wages_down` passed native delivery, independent replay, and
  audit. Population rose by 2, residents with food by 2, coverage by 35, and
  stocks by 200. Savings rose by 8 while treasury fell by 46 and farm workers
  fell by 2; health, favor, fountain access, and max house level held. Two
  consecutive coverage/stock increases merit tracking but do not establish
  durable service improvement.
- [x] Continue from the audited D130 state after all 53 D131 legal-root
  forecasts independently verified. The base indexed request used 5,896 prompt
  tokens; `send_modest_gift` passed native delivery, independent replay, and
  audit. Population rose by 2, residents with food by 2, and farm workers by 3.
  Coverage fell by 12, stocks by 400, savings by 15, and treasury by 47;
  health, favor, fountain access, and max house level held. The preceding two
  coverage increases reversed, so durable service improvement is not established.
- [x] Continue from the audited D131 state after all 52 D132 legal-root
  forecasts independently verified. The base indexed request used 5,900 prompt
  tokens; `adjust_wages_down` passed native delivery, independent replay, and
  audit. Population and food access held; coverage rose by 34, stocks by 500,
  and savings by 8. Farm workers fell by 3 and treasury by 43; health, favor,
  fountain access, and max house level held. Coverage and stocks rebounded from
  D131 while staffing and treasury declined further; no durable improvement is
  established.
- [x] Continue from the audited D132 state after all 52 D133 legal-root
  forecasts independently verified. The base indexed request used 5,600 prompt
  tokens; `adjust_wages_down` passed native delivery, independent replay, and
  audit. Population and food access held; coverage fell by 7, stocks by 100 and
  treasury by 40. Savings rose by 8 while farm workers fell by 1, favor by 3
  and health by 2; fountain access held. The repeated wage reduction coincided
  with declines across several service and stability measures; this sequence
  still does not establish causality or whole-policy improvement.
- [x] Continue from the audited D133 state after all 53 D134 legal-root
  forecasts independently verified. The base indexed request used 5,578 prompt
  tokens; `send_modest_gift` passed native delivery, independent replay, and
  audit. Population fell by 4 and coverage by 49; residents with food held.
  Stocks fell by 200, savings by 15, treasury by 43, and health by 1. Farm
  workers rose by 3; favor, fountain access, and max house level held. The
  service and reserve declines continued; no durable improvement is established.
- [x] Continue from the audited D134 state after all 52 D135 legal-root
  forecasts independently verified. The base indexed request used 5,819 prompt
  tokens; `adjust_wages_down` passed native delivery, independent replay, and
  audit. Population fell by 16 and residents with food by 10; coverage rose by
  16 and stocks by 100. Savings rose by 8 while treasury fell by 40; farm
  workers fell by 4 and health rose by 2. Favor, fountain access, and max house
  level held. These mixed signals do not establish durable service improvement.
- [x] Continue from the audited D135 state after all 52 D136 legal-root
  forecasts independently verified. The base indexed request used 7,185 prompt
  tokens; `adjust_tax_down` passed native delivery, independent replay, and
  audit within the 7,808-token gate. Population fell by 21 while food access
  held; coverage rose by 85 and stocks by 500. Savings rose by 8 as treasury
  fell by 39; health and farm workers rose by 1, favor fell by 2, and fountain
  access held. The large service-count increase does not offset the population
  decline or establish durable improvement.
- [x] Continue from the audited D136 state after all 53 D137 legal-root
  forecasts independently verified. The base indexed request used 6,730 prompt
  tokens; `send_modest_gift` passed native delivery, independent replay, and
  audit. Population fell by 48 while residents with food and fountain access
  held. Coverage fell by 12, stocks by 300, savings by 15, and treasury by 33.
  Farm workers rose by 2 and health by 2; favor and max house level held. These
  mixed changes do not establish a durable service gain.
- [x] Continue from the audited D137 state after all 52 D138 legal-root
  forecasts independently verified. The base indexed request used 7,286 prompt
  tokens; `adjust_wages_down` passed native delivery, independent replay, and
  audit within the 7,808-token gate. Population fell by 61, residents with food
  by 7, fountain access by 9, coverage by 128, stocks by 900, and farm workers
  by 4. Savings rose by 8, treasury fell by 31, and health rose by 1; favor
  held. This does not establish a durable policy gain.
- [x] Continue from the audited D138 state after all 52 D139 legal-root
  forecasts independently verified. The indexed request used 7,593 prompt
  tokens; `add_actor_colony_district_2` passed native delivery, independent
  replay, and audit under the 7,808-token gate. Population fell by 42,
  coverage by 98, farm workers by 3, health by 2, and treasury by 102; food
  access, fountain access, food stocks, favor, culture, prosperity, and max
  house level held. Savings rose by 8. This does not establish durable service
  or policy improvement.
- [x] Continue from the audited D139 state after all 53 D140 legal-root
  forecasts independently verified. The indexed request used 5,336 prompt
  tokens; `add_doctor_district_1` passed native delivery, independent replay,
  and audit under the 7,808-token gate. Population fell by 30 and fountain
  access by 21; food access held. Coverage and stocks rose by 124 and 200,
  while treasury fell by 56, farm workers by 2, and health by 12. Savings rose
  by 8. These mixed outcomes do not establish durable service or policy gain.
- [x] Continue from the audited D140 state after all 53 D141 legal-root
  forecasts independently verified. The indexed request used 5,321 prompt
  tokens; `send_modest_gift` passed native delivery, independent replay, and
  audit under the 7,808-token gate. Population fell by 49, food access by 7,
  fountain access by 31, and coverage by 138. Stocks rose by 200 while savings
  fell by 16 and treasury by 25. Health fell by 2; farm workers, favor, culture,
  prosperity, and max house level held. These outcomes do not establish durable
  service or policy improvement.
- [x] Continue from the audited D141 state after all 52 D142 legal-root
  forecasts independently verified. The indexed request used 5,298 prompt
  tokens; `adjust_wages_down` passed native delivery, independent replay, and
  audit under the 7,808-token gate. Population fell by 49 and food access by 16;
  fountain access rose by 1, coverage by 3, and stocks by 100. Treasury fell by
  24 and farm workers by 2, while savings rose by 8 and health by 8. This does
  not establish durable service or policy improvement.
- [x] Continue from the audited D142 state after all 53 D143 legal-root
  forecasts independently verified. The indexed request used 5,262 prompt
  tokens; `adjust_wages_up` passed native delivery, independent replay, and
  audit under the 7,808-token gate. Population rose by 17, while fountain access
  fell by 9, coverage by 130, treasury by 27, and health by 2. Food access,
  stocks, farm staffing, favor, culture, prosperity, and max house level held;
  savings rose by 8. These changes do not establish durable service or policy
  improvement.
- [x] Continue from the audited D143 state after all 53 D144 legal-root
  forecasts independently verified. The indexed request used 5,326 prompt
  tokens; `send_modest_gift` passed native delivery, independent replay, and
  audit under the 7,808-token gate. Population rose by 97, food access by 6,
  fountain access by 6, stocks by 200, and farm workers by 5. Coverage fell by
  6, treasury by 34, and health by 2; savings fell by 16. This does not establish
  durable service or policy improvement.
- [x] Continue from the audited D144 state after all 52 D145 legal-root
  forecasts independently verified. The indexed request used 5,110 prompt
  tokens; `adjust_wages_down` passed native delivery, independent replay, and
  audit under the 7,808-token gate. Population rose by 18, food access and
  fountain access held. Stocks fell by 100, coverage by 1, treasury by 36,
  farm workers by 1, and health by 2; savings rose by 8. This does not establish
  durable service or policy improvement.
- [x] Continue from the audited D145 state after all 53 D146 legal-root
  forecasts independently verified. The indexed request used 5,497 prompt
  tokens; `send_modest_gift` passed native delivery, independent replay, and
  audit under the 7,808-token gate. Population fell by 14 and food access by 4;
  fountain access held. Coverage rose by 55, stocks by 200, farm workers by 2,
  while savings fell by 15, treasury by 33, and health by 2. This does not
  establish durable service or policy improvement.
- [x] Continue from the audited D146 state after all 52 D147 legal-root
  forecasts independently verified. The indexed request used 5,579 prompt
  tokens; `adjust_wages_down` passed native delivery, independent replay, and
  audit under the 7,808-token gate. Population and food access fell by 20 and
  18, fountain access rose by 2, coverage by 24, stocks held, and finances
  weakened: treasury fell by 31 while savings rose by 8. Farm workers fell by
  3 and health rose by 2. This does not establish durable service or policy
  improvement.
- [x] Continue from the audited D147 state after all 52 D148 legal-root
  forecasts independently verified. The indexed request used 5,750 prompt
  tokens; `add_doctor_district_3` passed native delivery, independent replay,
  and audit under the 7,808-token gate. Population and food access fell by 38
  and 15; fountain access rose by 1. Coverage fell by 45 while stocks rose by
  100. Savings rose by 8, treasury fell by 60, and farm workers and health
  rose by 1 and 2; favor fell by 2. This does not establish durable service or
  policy improvement.
- [x] Continue from the audited D148 state after all 53 D149 legal-root
  forecasts independently verified. The indexed request used 5,984 prompt
  tokens; `send_modest_gift` passed native delivery, independent replay, and
  audit under the 7,808-token gate. Population fell by 85, culture by 20, food
  access by 12, coverage by 49, savings by 15, treasury by 23, and farm workers
  by 3. Fountain access rose by 2, stocks by 100, and health by 2; favor held.
  This does not establish durable service or policy improvement.
- [x] Continue from the audited D149 state after all 52 D150 legal-root
  forecasts independently verified. The indexed request used 5,461 prompt
  tokens; `add_actor_colony_district_2` passed native delivery, independent
  replay, and audit under the 7,808-token gate. Population rose by 21, culture
  by 20, health by 2, coverage by 7, and farm workers and yearly collections
  by 1. Blocked houses rose by 5; savings rose by 8 while treasury fell by 77
  and market food units by 16. Food/fountain access, stocks, favor, prosperity
  and max house level held. This does not establish durable service or policy
  improvement.
- [x] Continue from the audited D150 state after all 49 D151 legal-root
  forecasts independently verified. The indexed request used 5,519 prompt
  tokens; `add_theater_district_2` passed native delivery, independent replay,
  and audit under the 7,808-token gate. Population rose by 101; food and fountain
  access each rose by 5, coverage by 6, stocks by 100, yearly collections by 2,
  farm workers by 3, health by 2 and savings by 8. Blocked houses rose by 19;
  treasury fell by 84 and favor by 3. Culture, prosperity, granary/market units
  and max house level held. This does not establish durable service or policy
  improvement.
- [x] Continue from the audited D151 state after all 50 D152 legal-root
  forecasts independently verified. The indexed request used 6,127 prompt
  tokens; `send_modest_gift` passed native delivery, independent replay, and
  audit under the 7,808-token gate. Population rose by 47 and fountain access
  by 12, while food access fell by 8. Coverage rose by 114, yearly collections
  by 5, farm workers and health by 2, stocks by 200, and granary units by 200.
  Savings fell by 15, treasury by 31 to -19, and favor by 5. Blocked houses
  rose by 10; culture, prosperity, market units and max house level held.
  This does not establish durable service or policy improvement.
- [x] Continue from the audited D152 state after all 49 D153 legal-root
  forecasts independently verified. The indexed request used 6,791 prompt
  tokens; `establish_water_supply_district_3` passed native delivery, independent
  replay, and audit under the 7,808-token gate. Food/fountain access held;
  population fell by 1 and coverage by 34. Stocks rose by 500 and granary units
  by 100; yearly collections rose by 5, savings by 8, while treasury fell by
  134. Health fell by 2, blocked houses rose by 2, and farm workers, culture,
  favor, prosperity, market units and max house level held. This does not
  establish durable service or policy improvement.
- [x] Continue from the audited D153 state after all 47 D154 legal-root
  forecasts independently verified. The indexed request used 6,573 prompt
  tokens; `send_modest_gift` passed native delivery, independent replay, and
  audit under the 7,808-token gate. Population fell by 22; food access held and
  fountain access rose by 9. Coverage rose by 48 and yearly collections by 6.
  Stocks fell by 200, granary units rose by 200, and market units fell by 88.
  Savings fell by 14 and treasury by 31; health fell by 2 and farm workers by
  1. Blocked houses fell by 4; favor, culture, prosperity and max house level
  held. This does not establish durable service or policy improvement.
- [x] Continue from the audited D154 state after all 49 D155 legal-root
  forecasts independently verified. The indexed request used 6,724 prompt
  tokens; `establish_water_supply_district_3` passed native delivery, independent
  replay, and audit under the 7,808-token gate. Population fell by 57; food
  access fell by 14 and fountain access by 3. Coverage fell by 66, while stocks
  and granary units rose by 100; yearly collections rose by 5. Savings rose by
  8 and treasury fell by 43. Health rose by 2; farm workers fell by 3 and
  blocked houses by 14. Culture, favor, prosperity and max house level held.
  This does not establish durable service or policy improvement.
- [x] Continue from the audited D155 state after all 48 D156 legal-root
  forecasts independently verified. The indexed request used 6,991 prompt
  tokens; `add_school_district_2` passed native delivery, independent replay,
  and audit under the 7,808-token gate. Population fell by 85; food access fell
  by 4 and fountain access by 8. Coverage fell by 79; stocks and granary units
  rose by 200, while market units fell by 604. Yearly collections rose by 1,
  savings by 8, and treasury fell by 86. Health and farm workers fell by 2 and
  1; blocked houses fell by 8. Culture, favor, prosperity and max house level
  held. This does not establish durable service or policy improvement.
- [x] Continue from the audited D156 state after all 49 D157 legal-root
  forecasts independently verified. The indexed request used 5,534 prompt
  tokens; `send_modest_gift` passed native delivery, independent replay, and
  audit under the 7,808-token gate. Population rose by 17, but food access fell
  by 9 and fountain access fell by 26 to 0. Coverage rose by 10 and yearly
  collections by 1; stocks and granary units each fell by 100, while market
  units rose by 156. Savings fell by 15, treasury by 29 and favor by 5. Health
  fell by 1; farm workers rose by 2 and blocked houses by 5. This single poor
  outcome does not establish a general policy effect.
- [x] Continue from the audited D157 state after all 48 D158 legal-root
  forecasts independently verified. The indexed request used 5,105 prompt
  tokens; `adjust_wages_down` passed native delivery, independent replay, and
  audit under the 7,808-token gate. Population rose by 111; food access rose by
  7 and fountain access recovered from 0 to 37. Coverage rose by 65, yearly
  collections by 3, stocks and granary units by 200, and farm workers by 7.
  Savings rose by 8, while treasury fell by 33. Blocked houses rose by 16;
  favor, culture, prosperity and max house level held. The campaign remains
  un-won and insolvent; this single recovery does not establish durable service
  or policy improvement.
- [x] Continue from the audited D158 state after all 48 D159 legal-root
  forecasts independently verified. The indexed request used 5,914 prompt
  tokens; `adjust_wages_down` passed native delivery, independent replay, and
  audit under the 7,808-token gate. Population rose by 44; food access by 2 and
  fountain access by 1. Coverage rose by 23, yearly collections by 5, stocks
  by 400, granary units by 100, savings by 8, health by 2, and farm workers by
  1. Market units fell by 72 and treasury fell by 33; blocked houses rose by 7.
  Finances remain insolvent; this does not establish durable service or policy
  improvement.
- [x] Continue from the audited D159 state after all 49 D160 legal-root
  forecasts independently verified. The indexed request used 6,807 prompt
  tokens; `send_modest_gift` passed native delivery, independent replay, and
  audit under the 7,808-token gate. Population rose by 6 and food access by 6,
  but fountain access fell by 38 to 0, yearly collections by 36 to 0, and favor
  by 5 to 0. Coverage fell by 21; granary units fell by 100 while market units
  rose by 200. Savings fell by 15 and treasury by 35. Health rose by 2, while
  farm workers fell by 2 and blocked houses by 4. This single outcome does not
  establish a general policy effect.
- [x] Continue from the audited D160 state after all 48 D161 legal-root
  forecasts independently verified. The indexed request used 6,333 prompt
  tokens; `add_granary_district_3` passed native delivery, independent replay,
  and audit under the 7,808-token gate. Population fell by 54 and food access
  by 5; fountain access and favor remained 0. Coverage rose by 5 and yearly
  collections by 4, while stocks fell by 2,000 and granary units by 1,500.
  Market units fell by 44; savings rose by 8 and treasury fell by 138. Health
  rose by 2, farm workers fell by 2 and blocked houses fell by 14. This is one
  poor outcome, not evidence of a general policy effect.
- [x] Continue from the audited D161 state after all 48 D162 legal-root
  forecasts independently verified. The indexed request used 7,706 prompt
  tokens; `add_school_district_0` passed native delivery, independent replay,
  and audit under the 7,808-token gate. Population fell by 85 and food access
  by 7; fountain access rose by 9. Coverage fell by 79, while yearly collections
  rose by 3. Stocks rose by 100, granary units by 200, and market units held.
  Savings rose by 8, treasury fell by 107, health rose by 2, farm workers fell
  by 3, and blocked houses fell by 6. This is one poor outcome, not evidence of
  a general policy effect.
- [x] Continue from the audited D162 state after all 50 D163 legal-root
  forecasts independently verified. The indexed request used 6,334 prompt
  tokens; `send_modest_gift` passed native delivery, independent replay, and
  audit under the 7,808-token gate. Population rose by 17 and fountain access
  by 31; food access held. Coverage and yearly collections each rose by 7 and
  1 respectively. Stocks and granary units rose by 100; market units held.
  Savings fell by 15 and treasury by 31; health and farm workers rose by 2.
  Blocked houses rose by 5. This single outcome does not establish a general
  policy effect.
- [x] Continue from the audited D163 state after all 49 D164 legal-root
  forecasts independently verified. The indexed request used 6,706 prompt
  tokens; `adjust_wages_down` passed native delivery, independent replay, and
  audit under the 7,808-token gate. Population rose by 37, food access by 5, and
  fountain access held. Coverage rose by 78 and yearly collections by 3. Stocks
  and granary units held; market units rose by 156. Savings rose by 8, treasury
  fell by 31, health fell by 8, and farm staffing held. Blocked houses rose by
  9. This single outcome does not establish a general policy effect.
- [x] Continue from the audited D164 state after all 48 D165 legal-root
  forecasts independently verified. The indexed request used 6,420 prompt
  tokens; `add_granary_district_3` passed native delivery, independent replay,
  and audit under the 7,808-token gate. Population fell by 69, culture by 20,
  food access by 14, and fountain access by 40 to zero. Coverage fell by 34;
  yearly collections rose by 4. Stocks and granary units fell by 100, market
  units by 752. Savings rose by 8, treasury fell by 140, health rose by 2, farm
  workers rose by 2, and blocked houses fell by 16. This is a poor single
  outcome, not evidence of a general policy effect.
- [x] Preserve all 34 D166 legal roots and the shared horizons after two market
  forecasts reached native defeat at tick 4,533. The terminal endpoints and all
  reached checkpoints passed independent replay. The indexed request stayed
  within 7,808 tokens; `send_modest_gift` passed native delivery, independent
  replay, and audit. Population fell by 50 and food access by 52; this poor
  single result does not establish a general policy effect.
- [x] Continue from audited D166 at tick 139,200. Keep the terminal-aware
  forecast contract, explicit terminal outcomes, indexed schema, 7,808-token
  ceiling, 800-tick delivery, and independent forecast/successor audits. Track
  population, food and fountain access, treasury, staffing, and native victory
  state. D167 replayed all 48 roots and delivered `add_school_district_0` under
  the 5,299-token gate. Population and food access held; health rose by 2. The
  campaign remains un-won and insolvent; this single result does not establish
  a general policy effect.
- [x] Continue from audited D167 at tick 140,000 with the same terminal-aware
  forecast and independent audit gates. D168 replayed all 51 roots and delivered
  `adjust_tax_down` under the 4,941-token gate. Population fell by 1, coverage
  fell by 9, and treasury fell by 28; food access held. This does not establish
  a general policy effect.
- [x] Continue from audited D168 at tick 140,800. D169 replayed all 52 roots
  and delivered `adjust_wages_up` under the 5,064-token gate. Population fell by
  13, food access by 7, coverage by 36, and treasury by 29; this single result
  does not establish a general policy effect.
- [x] Continue from audited D169 at tick 141,600. D170 replayed all 52 roots
  and delivered `adjust_wages_up` under the 5,075-token gate. Population held
  while coverage rose by 65; food access held and treasury fell by 29. This
  single result does not establish a general policy effect.
- [x] Continue from audited D170 at tick 142,400. D171 replayed all 52 roots
  and delivered `adjust_wages_up` under the 5,123-token gate. Population and
  food access held, coverage rose by 94, and yearly collections rose by 5;
  health fell by 2 and treasury fell by 27. This single result does not
  establish a general policy effect.
- [x] Continue from audited D171 at tick 143,200. D172 replayed all 52 roots
  and delivered `landscape_district_3` under the 5,183-token gate. Population
  rose by 9, coverage by 2, and health by 1; food access held while collections
  fell to zero and treasury fell by 75. This single result does not establish
  a general policy effect.
- [x] Continue from audited D172 at tick 144,000. D173 replayed all 52 roots
  and delivered `expand_housing` under the 5,211-token gate. Population and food
  access held, health rose by 2, but coverage fell by 28 and treasury fell by
  98. This single result does not establish a general policy effect.
- [x] Continue from audited D173 at tick 144,800. D174 replayed all 53 roots
  and delivered `expand_housing` under the 4,903-token gate. Population and food
  access held, health rose by 2, while coverage fell by 116 and treasury fell
  by 94. This single result does not establish a general policy effect.
- [x] Continue from audited D174 at tick 145,600. D175 replayed all 53 roots
  and delivered `add_temple_district_1` under the 4,893-token gate. Population,
  food access, and coverage held; health rose by 2 and collections by 1, while
  treasury fell by 97. This single result does not establish a general policy
  effect.
- [x] Continue from audited D175 at tick 146,400. D176 replayed all 53 roots
  and delivered `protect_farm_40_engineers` under the 4,492-token gate.
  Population and food access held, but culture fell by 25; coverage and health
  rose, while treasury fell by 65. This is a poor single outcome, not evidence
  of a general policy effect.
- [x] Continue from audited D176 at tick 147,200. D177 replayed all 51 roots
  and delivered `protect_farm_40_prefecture` under the 4,354-token gate.
  Population, food, and culture held; collections rose by 2, health by 2, and
  treasury fell by 65. D176 native diagnostics traced the culture-rating drop
  to average entertainment falling 6 to 1; it remains low at D177.
- [x] Continue from audited D177 at tick 148,000. D178 replayed all 51 roots
  and delivered `protect_farm_40_prefecture` under the 4,371-token gate.
  Population, food, and culture held; health rose by 2 and collections by 2,
  while coverage fell by 12 and treasury by 67. Entertainment recovery remains
  unresolved.
- [x] Continue from audited D178 at tick 148,800. D179 replayed all 51 roots
  and delivered `protect_farm_40_prefecture` under the 4,379-token gate.
  Coverage rose by 83 and collections by 4; population and health fell by 2,
  while culture held at 15 and treasury fell by 66. Entertainment averaged 1
  before and after delivery.
- [x] Continue from audited D179 at tick 149,600. D180 replayed all 51 roots
  and delivered `protect_farm_40_prefecture` under the 4,854-token gate.
  Population fell by 5, culture held at 15, and health fell by 2. Coverage fell
  150 to 120 and treasury fell by 65. Entertainment still averaged 1 with four
  entertainment buildings; food stocks dropped 2,200 to 200. Independent
  replay and successor audit passed.
- [x] Continue from audited D180 at tick 150,400. D181 replayed all 51 roots
  and again selected `protect_farm_40_prefecture` under the 4,416-token gate.
  Population and culture held; food stocks recovered 200 to 2,300, while health
  fell by 2, coverage fell by 4, and treasury fell by 65. Average entertainment
  remained 1 after delivery. At 4,800 ticks, all 51 forecasts predict the
  entertainment average falls to 0, including `wait`. Independent replay and
  successor audit passed.
- [x] Continue from audited D181 at tick 151,200. D182 used decision-rotated
  candidate order and selected `add_granary_district_2` under the 4,509-token
  gate. Population, culture, food access, and stocks held; coverage fell 116 to
  15, treasury fell by 164, and health fell by 2. This differs from native-order
  farm-protection selections, but one call cannot establish position bias.
  Independent replay and successor audit passed.
- [x] Continue from audited D182 at tick 152,000. D183 used native order and
  selected `add_library_district_0` under the 4,442-token gate. Population,
  culture, food access, and coverage held; food stocks fell 2,300 to 400,
  treasury fell by 117, and health fell by 2. Entertainment averaged 0, and all
  51 long-horizon forecasts still predict 0. Independent replay and successor
  audit passed.
- [x] Continue from audited D183 at tick 152,800. D184 replayed the expanded
  53-root domain and selected `protect_farm_40_engineers` under the 4,688-token
  gate. Population rose by 5, coverage by 102, and health by 2; food stocks rose
  by 100 while treasury fell by 68. Culture held at 15 and entertainment stayed
  0; all 53 long-horizon forecasts predict 0. Independent replay and successor
  audit passed.
- [x] Continue from audited D184 at tick 153,600. D185 selected
  `landscape_district_0` under the 4,713-token gate. Food stocks recovered 500
  to 2,500, coverage held at 117, and health rose by 2; treasury fell by 76.
  Culture held at 15 and entertainment stayed 0 in the actual observation and
  all 53 long-horizon forecasts. Independent replay and successor audit passed.
- [x] Continue from audited D185 at tick 154,400. D186 selected
  `expand_housing` under the 4,630-token gate. Population and coverage held,
  food stocks rose by 100, health rose by 2, and treasury fell by 103. Fed
  residents fell by 2; culture stayed 15 and entertainment remained 0 in the
  actual state and all 52 long-horizon forecasts. Independent replay and
  successor audit passed.
- [x] Continue from audited D186 at tick 155,200. D187 selected
  `add_market_district_3` under the 5,115-token gate. Health rose by 2, while
  food stocks fell by 2,000, coverage fell by 33, and treasury fell by 82.
  Fed residents, culture, and fountain access held; entertainment remained 0
  in the actual state and all 50 long-horizon forecasts. Independent forecast
  replay, native replay, and successor audit passed.
- [x] Continue from audited D187 at tick 156,000. D188 selected
  `protect_farm_40_engineers` under the 5,273-token gate. Food stocks rose by
  2,100 and health by 2, while coverage fell by 69 and treasury by 74. Fed
  residents, culture, and fountain access held; entertainment remained 0 in
  the actual state and all 50 long-horizon forecasts. Independent forecast
  replay, native replay, and successor audit passed.
- [x] Continue from audited D188 at tick 156,800. D189 selected `expand_housing`
  under the 5,326-token gate. Food stocks held, coverage rose by 45, and health
  rose by 2, while treasury fell by 106. Fed residents, culture, and fountain
  access held; entertainment remained 0 in the actual state and all 50
  long-horizon forecasts. Independent forecast replay, native replay, and
  successor audit passed.
- [x] Continue from audited D189 at tick 157,600. D190 selected
  `landscape_district_3` under the 4,211-token gate. Food stocks rose by 100 and
  coverage by 57, while treasury fell by 96 and health by 2. Fed residents,
  culture, and fountain access held; entertainment remained 0 in the actual
  state and all 48 long-horizon forecasts. Independent forecast replay, native
  replay, and successor audit passed.
- [x] Continue from audited D190 at tick 158,400. D191 selected
  `add_library_district_0` under the 4,278-token gate. Food stocks rose by 100,
  while treasury fell by 122 and health by 2; coverage and fed residents held.
  Entertainment remained 0 in the actual state and all 49 long-horizon
  forecasts. A receipt replacement permission error stopped the first attempt
  before any model call or action; standalone forecast replay then verified all
  roots, and the prepared case was reused. Native replay and successor audit
  passed.
- [x] Continue from audited D191 at tick 159,200. D192 selected
  `add_granary_district_0` under the 4,532-token gate. Fed residents rose by 25
  and coverage held, while food stocks fell by 2,000, treasury by 154, and
  health by 2. Culture and fountain access held; entertainment remained 0 in
  the actual state and all 53 long-horizon forecasts. Independent forecast
  replay, native replay, and successor audit passed.
- [x] Continue from audited D192 at tick 160,000. D193 selected
  `add_granary_district_0` again under the 4,023-token gate. Food stocks rose
  by 100, while coverage fell by 102, treasury by 155, and health by 2. Fed
  residents and culture held; entertainment remained 0 in the actual state and
  all 53 long-horizon forecasts. Independent forecast replay, native replay,
  and successor audit passed. Consecutive identical roots are not enough to
  establish selection stability.
- [x] Continue from audited D193 at tick 160,800. D194 selected
  `establish_water_supply_district_1` under the 4,163-token gate. Food stocks
  and fed residents held; coverage fell by 102, treasury by 157, and health by
  12. Entertainment remained 0 in the actual state and all 53 long-horizon
  forecasts. Independent forecast replay, native replay, and successor audit
  passed.
- [x] Continue from audited D194 at tick 161,600. D195 selected
  `expand_housing` under the 4,139-token gate. Food stocks rose by 100,
  coverage by 102, health by 2, and treasury fell by 68. Fed residents and
  culture held; entertainment remained 0 in the actual state and all 53
  long-horizon forecasts. Independent forecast replay, native replay, and
  successor audit passed.
- [x] Continue from audited D195 at tick 162,400. D195 selected
  `expand_housing` under the 4,139-token gate. Food stocks rose by 100,
  coverage by 102, and health by 2; treasury fell by 68. Fed residents and
  culture held; entertainment remained 0 in the actual state and all 53
  long-horizon forecasts. Independent forecast replay, native replay, and
  successor audit passed.
- [x] Continue from audited D195 at tick 162,400. D196 selected
  `send_lavish_gift` under the 2,381-token gate. Population rose by 9 and fed
  residents by 7; health rose by 2. Food stocks fell by 200, personal savings
  by 214, and treasury by 48; favor remained 0. Entertainment remained 0 in the
  actual state and all 10 long-horizon forecasts. Independent forecast replay,
  native replay, and successor audit passed. This one step does not establish
  the selected action caused the changes or a general policy improvement.
- [x] Continue from audited D196 at tick 163,200. After an initial zero-call
  model-placement failure, D197 selected `send_modest_gift` under the
  2,272-token gate. Population fell by 5, food stocks rose by 100, favor rose
  to 1, and health rose by 2; personal savings and treasury fell. Entertainment
  remained 0 in the actual state and all 8 long-horizon forecasts. Independent
  forecast replay, native replay, and successor audit passed.
- [x] Continue from audited D197 at tick 164,000. After a zero-call retry caused
  by the prior model placement still being loaded, D198 selected
  `landscape_district_3` under the 2,216-token gate. Coverage fell by 102,
  treasury by 63, while population and food access held and health rose by 2.
  Entertainment remained 0 in the actual state and all 7 long-horizon
  forecasts. Independent forecast replay, native replay, and successor audit
  passed.
- [x] Continue from audited D198 at tick 164,800. After one zero-call startup
  failure during the prior model's unload window, D199 selected `landscape_district_2`
  under the 2,245-token gate. Health rose by 2 and food stocks by 100;
  coverage remained 15 and treasury fell by 103. Entertainment remained 0 in
  the actual state and all 7 long-horizon forecasts. Independent forecast
  replay, native replay, and successor audit passed.
- [x] Continue from audited D199 at tick 165,600. D200 selected `adjust_tax_up`
  under the 2,262-token gate. Coverage recovered by 102, yearly collections
  doubled from 4 to 8, food stocks rose by 100, and health by 2; treasury fell
  by 49. Entertainment remained 0 in the actual state and all 7 long-horizon
  forecasts. Independent forecast replay, native replay, and successor audit
  passed. One checkpoint does not establish sustainable improvement.
- [x] Continue from audited D200 at tick 166,400. D201 selected
  `adjust_tax_up` again under the 2,258-token gate. Coverage held at 117,
  yearly collections rose by 4, and health by 2; population fell by 5, favor
  returned to 0, and treasury fell by 49. Entertainment remained 0 in the
  actual state and all 7 long-horizon forecasts. Independent forecast replay,
  native replay, and successor audit passed. Consecutive identical roots do
  not establish stability.
- [x] Continue from audited D201 at tick 167,200. D202 selected
  `adjust_tax_up` for a third consecutive checkpoint under the 2,262-token
  gate. Coverage held at 117, collections rose by 5, and food stocks by 100;
  health fell by 2 and treasury by 48. Entertainment remained 0 in the actual
  state and all 7 long-horizon forecasts. Independent forecast replay, native
  replay, and successor audit passed. Repeated choices do not establish
  policy stability.
- [x] Continue from audited D202 at tick 168,000. D203 selected
  `adjust_tax_up` for a fourth consecutive checkpoint under the 2,271-token
  gate. Collections rose by 5 and savings by 8, but population fell by 7,
  food access by 18, coverage by 50, health by 2, and treasury by 48.
  Entertainment remained 0 in the actual state and all 7 long-horizon
  forecasts. Independent forecast replay, native replay, and successor audit
  passed. Repeated roots do not establish stability.
- [x] Continue from audited D203 at tick 168,800. D204 selected
  `adjust_tax_up` for a fifth consecutive checkpoint under the 2,276-token
  gate. Collections held and savings rose by 8, but population fell by 10,
  food access by 2, coverage by 52, health by 2, and treasury by 54.
  Entertainment remained 0 in the actual state and all 7 long-horizon
  forecasts. Independent forecast replay, native replay, and successor audit
  passed. Repeated selections do not establish stability.
- [x] Continue from audited D204 at tick 169,600. D205 selected
  `adjust_tax_down` after five consecutive increases under the 2,191-token
  gate. Coverage rose by 69 and health by 5, but population fell by 14, food
  access by 5, and treasury by 51. Entertainment remained 0 in the actual
  state and all 7 long-horizon forecasts. Independent forecast replay, native
  replay, and successor audit passed.
- [x] Continue from audited D205 at tick 170,400. D206 selected
  `adjust_tax_down` again under the 2,423-token gate. Coverage rose by 26,
  health held, food stocks by 100, and collections by 4; the deficit widened
  by 49. Population and food access held. Entertainment remained 0 in the
  actual state and all 9 long-horizon forecasts. Independent forecast replay,
  native replay, and successor audit passed.
- [x] Continue from audited D206 at tick 171,200. D207 selected
  `adjust_tax_down` again under the 2,434-token gate. Food stocks rose by 100,
  collections by 4, and savings by 8; coverage, health, population, and food
  access held, while treasury fell by 49. Entertainment remained 0 in the
  actual state and all 9 long-horizon forecasts. Independent forecast replay,
  native replay, and successor audit passed. Consecutive choices do not
  establish a policy effect.
- [x] Continue from audited D207 at tick 172,000. D208 selected
  `adjust_tax_down` for a third consecutive checkpoint under the 2,397-token
  gate. Population rose by 6, food access by 3, and food stocks by 100;
  coverage and health held. Treasury fell by 50, and yearly collections were
  0 at the checkpoint. Entertainment remained 0 in the actual state and all 9
  long-horizon forecasts. Independent forecast replay, native replay, and
  successor audit passed.
- [x] Continue from audited D208 at tick 172,800. D209 selected
  `adjust_tax_down` for a fourth consecutive checkpoint under the 2,403-token
  gate. Population, food access, and health held, but coverage fell by 95,
  food stocks by 100, and collections were 0 again; treasury fell by 54.
  Entertainment remained 0 in the actual state and all 9 long-horizon
  forecasts. Independent forecast replay, native replay, and successor audit
  passed.
- [x] Continue from audited D209 at tick 173,600. D210 selected
  `adjust_tax_down` for a fifth consecutive checkpoint under the 2,435-token
  gate. Population, food access, and health held, but coverage stayed at 15,
  collections at 0, food stocks rose by 100, and treasury fell by 54.
  Entertainment was 0 in the actual state and all nine branches; one terminated
  before tick 4,800. Independent forecast replay, native replay, and successor
  audit passed.
- [x] Continue from audited D210 at tick 174,400. D211 selected
  `adjust_tax_down` for a sixth consecutive checkpoint under the 2,407-token
  gate. Coverage rose by 83 and collections from 0 to 1, but population fell
  by 12, food access by 5, and treasury by 53. Entertainment was 0 in the
  actual and all 9 branch end states. Independent forecast replay, native
  replay, and successor audit passed.
- [x] Continue from audited D211 at tick 175,200. D212 selected
  `adjust_tax_down` for a seventh consecutive checkpoint under the 2,378-token
  gate. Coverage rose by 83, collections from 1 to 2, and food stocks by 100;
  health, population, and food access held, while treasury fell by 53.
  Entertainment was 0 in the actual state and all 9 branch end states.
  Independent forecast replay, native replay, and successor audit passed.
- [x] Continue from audited D212 at tick 176,000. D213 selected
  `adjust_tax_down` for an eighth consecutive checkpoint under the 2,410-token
  gate. Population, fed residents, coverage, and health held; food stocks fell
  by 600 and treasury by 55, while collections held at 2. Entertainment was 0
  in the actual state and all 9 branch end states. Independent forecast replay,
  native replay, and successor audit passed.
- [x] Continue from audited D213 at tick 176,800. D214 selected
  `adjust_tax_down` for a ninth consecutive checkpoint under the 2,393-token
  gate. Food stocks rose by 700, but coverage fell by 83; population, food
  access, and health held, and treasury fell by 55. Entertainment was 0 in the
  actual state and all 9 branch end states. Independent forecast replay,
  native replay, and successor audit passed.
- [x] Continue from audited D214 at tick 177,600. D215 selected
  `adjust_tax_down` for a tenth consecutive checkpoint under the 2,372-token
  gate. Food stocks rose by 100; population, food access, coverage, and health
  held. Collections held at 2 and treasury fell by 56. Entertainment was 0 in
  the actual state and all 9 branch end states. Independent forecast replay,
  native replay, and successor audit passed.
- [x] Continue from audited D215 at tick 178,400. D216 selected
  `adjust_wages_down` under the 2,367-token gate, ending repeated tax-root
  selections. Coverage rose by 83, but food stocks fell by 700 and treasury by
  56; population, food access, health, and collections held. Entertainment was
  0 in the actual state and all 8 branch end states. Independent forecast
  replay, native replay, and successor audit passed.
- [x] Continue from audited D216 at tick 179,200. D217 selected
  `adjust_wages_down` under the 2,385-token gate. Food stocks rose by 800;
  population, food access, coverage, and health held; collections held at 2
  and treasury fell by 56. Two pre-inference attempts were blocked by a stale
  Ollama alias; after clearing it, the decision passed forecast replay, native
  replay, and independent audit. The short-term improvement in food stocks is
  not yet sustained evidence.
- [x] Represent Gym-wrapper bankruptcy as a distinct `bankrupt` forecast
  outcome, separate from native `won` and `lost`. Require the exact bridge
  message, replay the terminal tick, and verify treasury below -5,000 in both
  replay and audit evidence. The first D218 attempt exposed the missing status;
  the retry retained both bankruptcy branches in the model menu.
- [x] Continue from audited D217 at tick 180,000. D218 selected
  `adjust_wages_down` under the 2,424-token gate. Two housing roots forecast
  bankruptcy at tick 184,642; the selected 800-tick delivery held population,
  food access, coverage, and health, but stocks fell by 700 and treasury by 55.
  Independent forecast replay, native replay, and successor audit passed.
- [x] Continue from audited D218 at tick 180,800. D219 selected
  `adjust_wages_down` under the 2,470-token gate. All 8 forecast roots ended in
  bankruptcy at tick 184,642; the delivered 800 ticks held population, food
  access, and health but coverage fell by 48. Stocks rose by 100 and treasury
  fell by 55. Forecast replay, native replay, and successor audit passed.
- [x] Continue from audited D219 at tick 181,600. D220 again selected
  `adjust_wages_down`; seven other roots forecast bankruptcy at tick 183,842,
  while this root reached the same stop at tick 184,642. Delivery raised
  population by 2 and food access by 1, but coverage fell by 35, collections
  fell to 0, and treasury fell by 55. Stocks rose by 100; replay and audit
  passed. This extends forecasted survival without demonstrating recovery.
- [x] Continue from audited D220 at tick 182,400. D221 selected
  `landscape_district_3` under the 2,583-token gate after five wage reductions.
  Coverage rose by 83 and max house level reached 3, while treasury fell by
  106 to 119 above bankruptcy. All 9 roots still forecast bankruptcy; native
  replay and independent audit passed.
- [x] Continue from audited D221 at tick 183,200. D222 selected
  `landscape_district_2` under the 2,476-token gate. Coverage held at 98 and
  stocks rose by 100, but treasury fell to 14 denarii above bankruptcy. The
  selected branch forecasts bankruptcy in 1,442 ticks; all 8 branches
  terminate within 2,242 ticks. Native replay and independent audit passed.
- [x] Attempt continuation from audited D222 at tick 184,000. D223 selected
  `adjust_wages_up`; all seven legal roots independently reached the exact Gym
  bankruptcy stop after 642 ticks. Native replay and the partial-terminal
  successor audit verified the trace and treasury -5,036. No 800-tick decision
  completed, so this episode is terminal.
- [x] Branch from an earlier solvent, audited Tarraco checkpoint. D224
  continued from tick 146,400 with population 225, culture 40, and treasury
  -1,474; `expand_housing` raised coverage 36 to 81 over 800 native ticks,
  while culture fell to 15. All 53 legal-root forecasts were independently
  replayed; native successor replay and audit passed.
- [x] Continue from audited D224 at tick 147,200. D225 selected
  `add_library_district_0`: collections rose 7 to 9 and health 51 to 53, but
  coverage fell 81 to 79 while culture held at 15. All 49 roots passed forecast
  replay; native replay and successor audit passed.
- [x] Continue from audited D225 at tick 148,000. D226 selected
  `protect_farm_40_prefecture`: health rose 53 to 55 and collections 9 to 11,
  while coverage fell 79 to 67 and culture stayed at 15. All 51 roots passed
  forecast replay; native replay and successor audit passed.
- [x] Continue from audited D226 at tick 148,800. D227 selected
  `protect_farm_40_prefecture` again: coverage rose 67 to 150 and collections
  11 to 15, while population fell by two and health by two. All 51 roots passed
  forecast replay; native replay and successor audit passed.
- [x] Continue from audited D227 at tick 149,600. D228 selected
  `protect_farm_40_prefecture` under the 4,841-token schema gate. All 51 roots
  passed forecast replay; native replay and independent audit passed. Coverage
  fell 150 to 120 and population 223 to 218; health fell 53 to 51, stocks
  2,200 to 200, and treasury -1,819 to -1,885. Food access held at 49,
  collections rose 15 to 19, and culture remained 15. This continues the mixed
  tradeoffs and makes the sharp stock drawdown a priority to inspect.
- [x] Continue from audited D228 at tick 150,400. D229 selected
  `protect_farm_40_prefecture` under the 4,587-token schema gate. All 51 roots
  passed forecast replay; native replay and independent audit passed. Food
  stocks recovered 200 to 2,300, population held at 218, and collections rose
  19 to 22. Coverage slipped 120 to 116, health 51 to 49, and treasury
  -1,885 to -1,951; food access held at 49 and culture at 15.
- [x] Continue from audited D229 at tick 151,200. D230 selected
  `protect_farm_40_prefecture` under the 4,659-token schema gate. All 51 roots
  passed forecast replay; native replay and independent audit passed. Food
  stocks held at 2,300 and population at 218, but coverage fell 116 to 15, fed
  residents 49 to 47, health 49 to 47, and treasury -1,951 to -2,019. Culture
  remained 15 and yearly collections rose 22 to 23.
- [x] Continue from audited D230 at tick 152,000. D231 selected
  `protect_farm_40_prefecture` under the 4,767-token schema gate. All 51 roots
  passed forecast replay; native replay and independent audit passed. Coverage
  remained 15, fed residents 47, and population 218; health fell 47 to 45,
  stocks 2,300 to 400, and treasury -2,019 to -2,089. Culture stayed 15.
- [x] Continue from audited D231 at tick 152,800. D232 selected
  `protect_farm_40_prefecture` under the 4,739-token schema gate. All 51 roots
  passed forecast replay; native replay and independent audit passed. Coverage
  rebounded 15 to 117 and population 218 to 225; health rose 45 to 47. Food
  access held at 47 and stocks rose 400 to 500, while treasury fell -2,089 to
  -2,156 and yearly collections fell 23 to 0.
- [x] Continue from audited D232 at tick 153,600. D233 selected
  `protect_farm_40_prefecture` under the 4,790-token schema gate. All 51 roots
  passed forecast replay; native replay and independent audit passed. Coverage
  held at 117 and population at 225; health rose 47 to 49, stocks 500 to 2,500,
  and collections 0 to 3. Treasury fell -2,156 to -2,224; food access stayed
  47 and culture 15.
- [x] Continue from audited D233 at tick 154,400. D234 selected
  `expand_housing` under the 4,411-token schema gate. All 49 roots passed
  forecast replay; native replay and independent audit passed. Coverage held at
  117, health rose 49 to 51, stocks 2,500 to 2,600, and collections 3 to 6.
  Population held at 225 and food access at 47; treasury fell -2,224 to -2,325.
- [x] Continue from audited D234 at tick 155,200. D235 selected
  `add_granary_district_3` under the 3,968-token schema gate. All 49 roots
  passed forecast replay; native replay and independent audit passed. Stocks
  held at 2,600, food access at 47, health rose 51 to 53, and collections 6 to
  9. Coverage fell 117 to 84 and treasury -2,325 to -2,473; population held at
  225 and culture at 15.
- [x] Continue from audited D252 at tick 169,600. D253 selected
  `adjust_tax_down`; all 9 candidate forecasts, native replay, and independent
  audit passed. At tick 170,400 population fell 218 to 211 while coverage
  recovered 15 to 110; food access held at 27, stocks rose to 2,000, and
  treasury fell to -3,453.
- [x] Continue from audited D253 at tick 170,400 under the unchanged schema,
  legality, budget, forecast and independent replay gates. D254 selected
  `adjust_tax_down`; all 9 forecasts, native replay, and independent audit
  passed. At tick 171,200 population held at 211, coverage at 110, and food
  access at 27; health rose to 41 while treasury fell to -3,501.
- [x] Continue from audited D254 at tick 171,200. D255 selected
  `adjust_tax_down`; all 9 forecasts, native replay, and independent audit
  passed. At tick 172,000 population, coverage, and food access held at 211,
  110, and 27; stocks fell to 1,800 while health rose to 43.
- [x] Continue from audited D255 at tick 172,000. D256 selected
  `adjust_tax_down`; all 9 forecasts, native replay, and independent audit
  passed. At tick 172,800 population rose to 215 and stocks to 2,100, while
  coverage fell to 50, staffing to 9, and collections to 0.
- [x] Continue from audited D256 at tick 172,800. D257 selected
  `adjust_tax_down`; all 9 forecasts, native replay, and independent audit
  passed. At tick 173,600 population fell to 210 and coverage to 15, food
  access held at 27, and collections remained 0.
- [x] Continue from audited D257 at tick 173,600. D258 selected
  `adjust_tax_down`; all 9 forecasts, native replay, and independent audit
  passed. At tick 174,400 population fell to 206, coverage recovered to 110,
  and health rose to 49; food access stayed at 27 and collections at 0.
- [x] Continue from audited D258 at tick 174,400. D259 selected
  `adjust_tax_up`; all 8 forecasts, native replay, and independent audit
  passed. At tick 175,200 population held at 206 and coverage at 110; stocks
  rose to 2,300, health to 51, and workers fell to 8. Collections remained 0.
- [x] Continue from audited D259 at tick 175,200. D260 selected
  `adjust_tax_down`; all 9 forecasts, native replay, and independent audit
  passed. At tick 176,000 population fell to 201, coverage to 105, and stocks
  rose to 2,400; food access stayed at 27 and collections at 0.
- [x] Continue from audited D260 at tick 176,000. D261 selected
  `landscape_district_0`; all 8 forecasts, native replay, and independent
  audit passed. At tick 176,800 population held at 201, coverage at 105, and
  food access at 27; health fell to 47 and treasury to -3,896.
- [x] Continue from audited D261 at tick 176,800. D262 selected
  `landscape_district_2`; all 7 forecasts, native replay, and independent audit
  passed. At tick 177,600 the maximum house level rose to 2, but coverage fell
  to 10; food access held at 27, stocks fell to 2,100, and health to 45.
- [x] Continue from audited D262 at tick 177,600. D263 selected
  `landscape_district_2` again; all 7 forecasts, native replay, and independent
  audit passed. At tick 178,400 population held at 201 and maximum house level
  at 2; coverage rose to 20 and stocks to 2,500 while health fell to 43.
- [x] Continue from audited D263 at tick 178,400. D264 selected
  `landscape_district_2` again; all 8 forecasts, native replay, and independent
  audit passed. At tick 179,200 coverage recovered to 105, house level held at
  2, food access at 27, and health at 45; treasury fell to -4,191.
- [x] Continue from audited D264 at tick 179,200. D265 selected
  `send_lavish_gift`; all 7 forecasts, native replay, and independent audit
  passed. At tick 180,000 favor rose to 10 and personal savings fell to 15;
  population held at 201, coverage at 105, food access at 27, and stocks 2,600.
- [x] Continue from audited D265 at tick 180,000. D266 selected
  `adjust_tax_up`; all 4 forecasts, native replay, and independent audit
  passed. At tick 180,800 population held at 201, favor at 10, and coverage
  at 105; stocks fell to 2,300 and health to 39.
- [x] Continue from audited D266 at tick 180,800. D267 selected
  `adjust_tax_up`; all 6 forecasts, native replay, and independent audit
  passed. At tick 181,600 tax reached 2%, stocks rose to 2,800, but coverage
  fell to 10 and health to 41; collections remained 0.
- [x] Continue from audited D267 at tick 181,600. D268 selected
  `adjust_tax_up`; all 6 forecasts, native replay, and independent audit
  passed. At tick 182,400 tax reached 3%, population rose to 204 and food
  access to 28; coverage held at 10, favor returned to 0, collections at 0.
- [x] Continue from audited D268 at tick 182,400. D269 selected
  `adjust_tax_up`; all 6 forecasts, native replay, and independent audit
  passed. At tick 183,200 yearly collections reached 2 for the first time in
  several decisions; coverage recovered to 105 and food access to 28.
- [x] Continue from audited D269 at tick 183,200. D270 selected
  `adjust_tax_up`; all 6 forecasts, native replay, and independent audit
  passed. At tick 184,000 collections rose from 2 to 4 for a second consecutive
  nonzero decision; coverage held at 105, food access at 28, and health at 50.
- [x] Continue from audited D270 at tick 184,000. D271 selected
  `adjust_tax_up`; all 6 forecasts, native replay, and independent audit
  passed. At tick 184,800 collections rose from 4 to 7, a third consecutive
  increase; coverage held at 105, food access at 28, and health at 50.
- [x] Continue from audited D271 at tick 184,800. D272 selected
  `adjust_tax_up`; all 6 forecasts, native replay, and independent audit
  passed. At tick 185,600 collections rose 7 to 9, but population fell to 184,
  food access to 18, stocks to 1,500, coverage to 30, and workers to 5.
- [x] Continue from audited D272 at tick 185,600. D273 selected
  `adjust_tax_down`; all 7 forecasts, native replay, and independent audit
  passed. At tick 186,400 coverage fell to 10, food access to 12, and max
  house level to 1; collections held at 9 and workers recovered to 8.
- [x] Continue from audited D273 at tick 186,400. D274 selected
  `adjust_tax_down`; all 7 forecasts, native replay, and independent audit
  passed. At tick 187,200 coverage rebounded 10 to 100, but food access held
  at 12 and population fell to 177. Stocks fell to 900; workers rose to 10;
  collections rose to 10 while treasury fell to -4,743.
- [x] Continue from audited D274 at tick 187,200. D275 selected
  `adjust_tax_down`; all 7 forecasts, native replay, and independent audit
  passed. At tick 188,000 coverage held at 100 and stocks recovered to 1,600,
  but population fell to 160 and workers fell to 5. Collections rose to 12
  while treasury fell to -4,798.
- [x] Continue from audited D275 at tick 188,000. D276 selected
  `adjust_tax_down`; all 7 forecasts, native replay, and independent audit
  passed. At tick 188,800 population held at 160, coverage at 100, and food
  access at 12. Stocks rose to 1,700 and workers to 6; collections rose to 13
  while treasury fell to -4,854.
- [x] Continue from audited D276 at tick 188,800. D277 selected
  `adjust_tax_down`; all 7 forecasts, native replay, and independent audit
  passed. At tick 189,600 coverage held at 100 and food access at 12, but
  population fell to 155 and stocks to 1,100. Workers rose to 10; collections
  rose to 14 while treasury fell to -4,910.
- [x] Continue from audited D277 at tick 189,600. D278 selected
  `adjust_tax_down`; all 7 forecasts, native replay, and independent audit
  passed. At tick 190,400 population held at 155 and stocks rose to 1,800,
  but coverage fell from 100 to 10; food access held at 12. Workers fell to 6
  and treasury to -4,967.
- [x] Attempt continuation from audited D278 at tick 190,400. D279 selected
  `adjust_tax_down`; all seven legal roots replayed to scenario loss at tick
  87. The selected trace matched native replay exactly, which verified final
  state, diagnostics, and maps. No 800-tick decision completed. The existing
  partial-terminal audit only recognizes bankruptcy, so it did not classify
  this scenario-loss terminal. All roots lose at the same tick; no D280 state
  is available from this continuation.
- [x] Restart from audited D83 at tick 72,800 in a separate branch. The new
  D84 schema-valid response again selected `expand_housing`; all 54 roots,
  native replay, and independent audit passed. At tick 73,600 population fell
  to 309 and coverage to 214, while food access held at 36, culture at 40,
  and treasury at 42.
- [x] Continue the D83 rebranch from audited D84 at tick 73,600. D85 selected
  `add_forum_district_1`; all 54 roots, native replay, and independent audit
  passed. Population fell to 293 and coverage to 130, while food access held
  at 36. The finance diagnostic attributes the treasury rise to a native
  6,000-denarii donation during the interval.
- [x] Continue the D83 rebranch from audited D85 at tick 74,400. D86 selected
  `expand_housing`; all 54 roots, native replay, and independent audit passed.
  Population rose by 30, coverage by 14, workers by 6, and health by 2, while
  food stocks fell by 1,400 and treasury by 94.
- [x] Continue the D83 rebranch from audited D86 at tick 75,200. D87 selected
  `expand_housing`; all 56 roots, native replay, and independent audit passed.
  Population rose by 6, coverage by 90, health by 2, and collections by 11;
  food access held at 36 and food stocks rose by 100.
- [x] Continue the D83 rebranch from audited D87 at tick 76,000. D88 selected
  `expand_housing`; all 56 roots, native replay, and independent audit passed.
  Population rose by 8, coverage by 8, and health by 2; food access held at 36,
  fountain access remained 0, and treasury fell by 1,347.
- [x] Continue the D83 rebranch from audited D88 at tick 76,800. D89 selected
  `expand_housing`; all 56 roots, native replay, and independent audit passed.
  Population and coverage fell by 16, health rose by 2, food access held at 36,
  and treasury fell by 88.
- [x] Continue the D83 rebranch from audited D89 at tick 77,600. D90 selected
  `expand_housing`; all 56 roots, native replay, and independent audit passed.
  Population fell by 16 and coverage by 133, health rose by 2, food access held
  at 36, and treasury fell by 92.
- [x] Continue the D83 rebranch from audited D90 at tick 78,400. D91 selected
  `expand_housing`; all 56 roots, native replay, and independent audit passed.
  Population fell by 27, coverage rose by 23, health fell by 8, and food access
  held at 36 while treasury fell by 88.
- [x] Continue the D83 rebranch from audited D91 at tick 79,200. D92 selected
  `add_forum_district_1`; all 56 roots, native replay, and independent audit
  passed. Population rose by 58, coverage by 96, workers by 5, and health by 2;
  food access held at 36 while treasury fell by 111.
- [x] Continue the D83 rebranch from audited D92 at tick 80,000. D93 selected
  `expand_housing`; all 58 roots, native replay, and independent audit passed.
  Population rose by 26, coverage by 36, workers by 2, and health by 2; food
  access held at 36 while treasury fell by 289.
- [x] Continue the D83 rebranch from audited D93 at tick 80,800. D94 selected
  `expand_housing`; all 56 roots, native replay, and independent audit passed.
  Population fell by 5, coverage by 56, health rose by 2, food access held at
  36, and treasury fell by 90.
- [x] Continue the D83 rebranch from audited D94 at tick 81,600. D95 selected
  `expand_housing`; all 56 roots, native replay, and independent audit passed.
  Population fell by 17, coverage rose by 4, health rose by 2, and food access
  held at 36 while treasury fell by 93.
- [x] Continue the D83 rebranch from audited D95 at tick 82,400. D96 selected
  `expand_housing`; all 56 roots, native replay, and independent audit passed.
  Population fell by 16, coverage by 35, health rose by 2, and food stocks rose
  by 200; food access held at 36 while treasury fell by 89.
- [x] Continue the D83 rebranch from audited D96 at tick 83,200. D97 selected
  `expand_housing`; all 56 roots, native replay, and independent audit passed.
  Population fell by 22, coverage rose by 46, health rose by 2, and food stocks
  rose by 100; food access held at 36 while treasury fell by 95.
- [x] Continue the D83 rebranch from audited D97 at tick 84,000. D98 selected
  `add_forum_district_1`; all 56 roots, native replay, and independent audit
  passed. Population rose by 15, coverage fell by 34, workers rose by 1, and
  health rose by 2; food access held at 36 while treasury fell by 102.
- [x] Continue the D83 rebranch from audited D98 at tick 84,800. D99 selected
  `expand_housing`; all 56 roots, native replay, and independent audit passed.
  Population rose by 9, coverage by 13, and workers by 3; health fell by 2,
  food access held at 36 and stocks at 2,900, while treasury fell by 97.
- [x] Continue the D83 rebranch from audited D99 at tick 85,600. D100 selected
  `add_forum_district_1`; all 56 roots, native replay, and independent audit
  passed. Population rose by 16 and coverage by 37; prosperity and favor fell
  by 2, health by 2, food stocks rose by 200, and treasury fell by 105.
- [x] Continue the D83 rebranch from audited D100 at tick 86,400. D101 selected
  `expand_housing`; all 56 roots, native replay, and independent audit passed.
  Population fell by 17, coverage by 56, workers by 3, health by 2, and
  treasury by 91; food stocks rose by 200 while food access held at 36.
- [x] Continue the D83 rebranch from audited D101 at tick 87,200. D102 selected
  `add_market_district_3`; all 56 roots, native replay, and independent audit
  passed. Population fell by 26, coverage rose by 20, food access fell by 9,
  health by 2, treasury by 67, and stocks rose by 100.
- [x] Continue the D83 rebranch from audited D102 at tick 88,000. D103 selected
  `expand_housing`; all 57 roots, native replay, and independent audit passed.
  Population rose by 28, coverage by 47, workers by 1, health by 2, and food
  stocks by 200; food access held at 27 while favor fell by 5 and treasury by 87.
- [x] Continue the D83 rebranch from audited D103 at tick 88,800. D104 selected
  `add_doctor_district_1`; all 57 roots, native replay, and independent audit
  passed. Population rose by 8, coverage by 3, workers by 1, health by 2,
  food access held at 27, stocks rose by 100, and treasury fell by 58.
- [x] Continue the D83 rebranch from audited D104 at tick 89,600. D105 selected
  `expand_housing`; all 57 roots, native replay, and independent audit passed.
  Population held, coverage fell by 2, health rose by 2, and food access held
  at 27; food stocks fell by 700, treasury by 92, and favor by 3.
- [x] Continue the D83 rebranch from audited D105 at tick 90,400. D106 selected
  `expand_housing`; all 57 roots, native replay, and independent audit passed.
  Food access rose by 7 and health by 2; population fell by 20, coverage by 85,
  and treasury by 93, while food stocks rose by 200.
- [x] Continue the D83 rebranch from audited D106 at tick 91,200. D107 selected
  `expand_housing`; all 57 roots, native replay, and independent audit passed.
  Population fell by 16, coverage by 76, and workers by 4; food access held
  at 34, health rose by 2, treasury fell by 96, and stocks rose by 100.
- [x] Continue from audited D107 at tick 92,000. D108 selected
  `expand_housing`; all 57 roots, native replay, and independent audit passed.
  Population rose by 13 and coverage by 146; food access held at 34, health
  rose by 2, treasury fell by 85, and stocks fell by 100. Victory remains false.
- [x] Continue from audited D108 at tick 92,800. D109 selected
  `expand_housing`; all 57 roots, native replay, and independent audit passed.
  Population rose by 15 while coverage fell by 3; food access held at 34, health
  fell by 2, treasury fell by 89, and stocks rose by 200. Victory remains false.
- [x] Continue from audited D109 at tick 93,600. D110 selected
  `expand_housing`; all 54 roots, native replay, and independent audit passed.
  Population fell by 1, coverage and food access held, health fell by 2, treasury
  fell by 94, and stocks held. Victory remains false.
- [x] Continue from audited D110 at tick 94,400. D111 selected
  `expand_housing`; all 53 roots, native replay, and independent audit passed.
  Population fell by 12, coverage by 93, food access held, health fell by 2,
  treasury fell by 91, and stocks rose by 200. Victory remains false.
- [x] Continue from audited D111 at tick 95,200. D112 selected
  `expand_housing`; all 53 roots, native replay, and independent audit passed.
  Population fell by 1, coverage rose by 16, food access held, health fell by 2,
  treasury fell by 96, stocks rose by 100, prosperity fell to 0, and favor to 17.
- [x] Continue from audited D112 at tick 96,000. D113 selected
  `expand_housing`; all 57 roots, native replay, and independent audit passed.
  Population fell by 22, coverage rose by 63, food access held, health fell by 2,
  treasury fell by 90, and stocks rose by 200. Prosperity and favor stayed at 0
  and 17, respectively. Victory remains false.
- [x] Continue from audited D113 at tick 96,800. D114 selected
  `expand_housing`; all 57 roots, native replay, and independent audit passed.
  Population rose by 5, coverage by 17, and food access held; health rose by 2,
  treasury fell by 42 and food stocks by 1,500. Prosperity and favor held at 0
  and 17. Victory remains false.
- [x] Continue from audited D114 at tick 97,600. D115 selected
  `send_lavish_gift`; all 12 roots, native replay, and independent audit passed.
  Population rose by 46 and favor by 10, while coverage fell by 47; food access
  held at 34. Treasury fell by 27, food stocks rose by 200, and victory remains
  false.
- [x] Continue from audited D115 at tick 98,400. D116 selected
  `send_modest_gift`; all 10 roots, native replay, and independent audit passed.
  Population rose by 12, coverage by 43, favor by 1, and food access fell by 9.
  Treasury fell by 31, stocks rose by 200, and victory remains false.
- [x] Continue from audited D116 at tick 99,200. D117 selected
  `send_modest_gift`; all 10 roots, native replay, and independent audit passed.
  Population held, coverage fell by 46, food access held at 25, and favor held at
  28. Treasury fell by 31, stocks rose by 100, health rose by 2; no victory.
- [x] Continue from audited D117 at tick 100,000. D118 selected
  `send_modest_gift`; all 10 roots, native replay, and independent audit passed.
  Population fell by 12, coverage rose by 51, food access held at 25, and favor
  held at 28. Treasury fell by 28, stocks rose by 200, health rose by 2.
- [x] Continue from audited D118 at tick 100,800. D119 selected
  `landscape_district_1`; all 9 roots, native replay, and independent audit passed.
  Population fell by 16, coverage rose by 8, food access held at 25; treasury
  fell by 74, stocks rose by 100, health rose by 2. Victory remains false.
- [x] Continue from audited D119 at tick 101,600. D120 selected
  `landscape_district_1`; all 9 roots, native replay, and independent audit passed.
  Population fell by 22, coverage by 15, food access held, health fell by 12,
  treasury fell by 49, stocks rose by 100. Victory remains false.
- [x] Continue from audited D120 at tick 102,400. D121 selected
  `landscape_district_2`; all 9 roots, native replay, and independent audit passed.
  Population rose by 5, coverage fell by 22, food access rose by 10, health fell
  by 2, treasury fell by 62, and stocks rose by 100. Victory remains false.
- [x] Continue from audited D121 at tick 103,200. D122 selected
  `adjust_tax_up`; all 8 roots, native replay, and independent audit passed.
  Population rose by 14, coverage fell by 41, food access held, treasury fell by
  28, stocks rose by 200, and farm workers rose by 3. Victory remains false.
- [x] Continue from audited D122 at tick 104,000. D123 selected
  `adjust_tax_up`; all 8 roots, native replay, and independent audit passed.
  Population rose by 1, coverage by 42, food access held, health fell by 2,
  treasury fell by 24, and stocks rose by 100. Victory remains false.
- [x] Continue from audited D123 at tick 104,800. D124 selected
  `adjust_tax_up`; all 8 roots, native replay, and independent audit passed.
  Population fell by 1, coverage by 21, food access rose by 2, health rose by 2,
  treasury fell by 25, and stocks rose by 200. Victory remains false.
- [x] Continue from audited D124 at tick 105,600. D125 selected
  `adjust_tax_up`; all 8 roots, native replay, and independent audit passed.
  Population fell by 26, coverage rose by 39, food access held, health rose by 2,
  treasury fell by 19, and stocks rose by 100. Victory remains false.
- [x] Continue from audited D125 at tick 106,400. D126 selected
  `adjust_tax_up`; all 8 roots, native replay, and independent audit passed.
  Population rose by 24, coverage by 6, food access held, health rose by 2,
  treasury fell by 18, and stocks held. Victory remains false.
- [x] Continue from audited D126 at tick 107,200. D127 selected
  `adjust_tax_down`; all 9 roots, native replay, and independent audit passed.
  Population and food access held, coverage fell by 58, health rose by 2,
  treasury fell by 24, and stocks rose by 100. Victory remains false.
- [x] Continue from audited D127 at tick 108,000. D128 selected
  `adjust_tax_down`; all 9 roots, native replay, and independent audit passed.
  Population fell by 22, coverage by 24, food access held, health fell by 2,
  treasury fell by 27, and stocks rose by 200. Victory remains false.
- [x] Continue from audited D128 at tick 108,800. D129 selected
  `adjust_tax_down`; all 9 roots, native replay, and independent audit passed.
  Population rose by 5, coverage by 97, food access held, favor fell by 5,
  treasury fell by 19, and stocks rose by 100. Victory remains false.
- [x] Continue from audited D129 at tick 109,600. D130 selected
  `adjust_tax_down`; all 9 roots, native replay, and independent audit passed.
  Population rose by 37, coverage by 26, food access held, health rose by 2,
  treasury fell by 22, and food stocks fell by 1,900. Victory remains false.
- [x] Continue from audited D130 at tick 110,400. D131 selected
  `adjust_tax_down`; all 9 roots, native replay, and independent audit passed.
  Population rose by 30, coverage fell by 7, food access rose by 2, health fell
  by 2, treasury fell by 28, and stocks rose by 2,200. Victory remains false.
- [x] Continue from audited D131 at tick 112,000. D132 selected
  `adjust_tax_down`; all 9 roots, native replay, and independent audit passed.
  Population fell by 5, coverage by 146, food access held, health fell by 2,
  treasury fell by 35, and stocks rose by 200. Victory remains false.
- [x] Continue from audited D132 at tick 112,800. D133 selected
  `adjust_tax_down`; all 9 roots, native replay, and independent audit passed.
  Population and food access held, coverage rose by 87, favor fell by 3,
  health fell by 2, and treasury fell by 32. Victory remains false.
- [x] Continue from audited D133 at tick 114,400. D134 selected
  `adjust_tax_down`; all 9 roots, native replay, and independent audit passed.
  Population held, coverage rose by 60, food access held, health fell by 2,
  treasury fell by 31, and stocks rose by 200. Victory remains false.
- [x] Continue from audited D134 at tick 116,000. D135 selected
  `adjust_tax_down`; all 9 roots, native replay, and independent audit passed.
  Population held, coverage rose by 17, food access held, health fell by 2,
  treasury fell by 31, and stocks fell by 200. Victory remains false.
- [x] Continue from audited D135 at tick 116,800. D136 selected
  `adjust_tax_down`; all 9 roots, native replay, and independent audit passed.
  Population rose by 14, coverage fell by 58, food access held, health rose by
  2, treasury fell by 34, stocks rose by 300, and collections fell to zero.
  Victory remains false.
- [x] Continue from audited D136 at tick 117,600. D137 selected
  `adjust_tax_down`; all 9 roots, native replay, and independent audit passed.
  Population held, coverage fell by 18, food access held, health rose by 2,
  treasury fell by 35, and stocks rose by 200. Victory remains false.
- [x] Continue from audited D137 at tick 118,400. D138 selected
  `adjust_tax_down`; all 9 roots, native replay, and independent audit passed.
  Population rose by 1, coverage by 11, food access held, health rose by 2,
  treasury fell by 37, and stocks held. Victory remains false.
- [x] Continue from audited D138 at tick 119,200. D139 selected
  `adjust_tax_down`; all 9 roots, native replay, and independent audit passed.
  Population rose by 86, coverage by 53, food access by 6, and fountain access
  from 0 to 11; health rose by 2 and treasury fell by 42. Victory remains false.
- [x] Continue from audited D139 at tick 120,000. D140 selected
  `adjust_tax_down`; all 9 roots, native replay, and independent audit passed.
  Population rose by 46, coverage by 2, food access by 14, fountain access by 6,
  health by 1, treasury fell by 50, and food stocks rose by 1,000. Victory
  remains false.
- [x] Continue from audited D140 at tick 120,800. D141 selected
  `adjust_tax_down`; all 9 roots, native replay, and independent audit passed.
  Population rose by 96, coverage by 25, food access by 19, and fountain access
  by 8, while culture fell by 18 and treasury fell by 60. Victory remains false.
- [x] Continue from audited D141 at tick 121,600. D142 selected
  `adjust_wages_down`; all 8 roots, native replay, and independent audit passed.
  Population rose by 125, culture by 13, food access by 53, and coverage by 23;
  stocks fell by 700 and treasury by 69. Victory remains false.
- [x] Continue from audited D142 at tick 122,400. D143 selected
  `adjust_wages_up`; all 9 roots, native replay, and independent audit passed.
  Population rose by 152, coverage by 279, food access by 12, and fountain
  access by 2; culture fell by 4, treasury by 85, and food stocks by 700.
  Victory remains false.
- [x] Continue from audited D143 at tick 123,200. D144 selected
  `adjust_wages_up`; all 9 roots, native replay, and independent audit passed.
  Population rose by 111, coverage by 232, food access by 19, and fountain access
  by 4; culture fell by 4, treasury by 94, and stocks by 200. Victory remains
  false.
- [x] Continue from audited D144 at tick 124,000. D145 selected
  `adjust_wages_up`; all 9 roots, native replay, and independent audit passed.
  Population rose by 23, coverage by 148, food access by 7, and health by 2;
  culture fell by 9, treasury by 97, and stocks fell by 100. Victory remains
  false.
- [x] Continue from audited D145 at tick 125,600. D146 selected
  `adjust_wages_up`; all 9 roots, native replay, and independent audit passed.
  Population rose by 26, coverage by 46, health by 2, and stocks by 200; food
  access fell by 14 and treasury by 100. Culture and fountain access held.
  Victory remains false.
- [x] Continue from audited D146 at tick 123,200. D147 selected
  `adjust_wages_up`; all 9 roots, native replay, and independent audit passed.
  Population fell by 6, coverage by 88, food access rose by 23, health rose by
  2, food stocks fell by 2,000, and treasury fell by 103. Victory remains false.
- [x] Continue from audited D147 at tick 124,000. D148 selected
  `landscape_district_3`; all 9 roots, native replay, and independent audit
  passed. Population and coverage held, food access rose by 6, health by 2,
  favor fell by 2, treasury by 253, stocks rose by 200, and collections fell to
  zero. Victory remains false.
- [x] Continue from audited D148 at tick 124,800. D149 selected
  `landscape_district_0`; all 8 roots, native replay, and independent audit
  passed. Coverage reached population parity and food access rose by 2, but
  health fell by 8, treasury by 153 to 23, and collections remained zero.
  Victory remains false.
- [x] Continue from audited D149 at tick 125,600. D150 selected
  `adjust_wages_up`; all 8 roots, native replay, and independent audit passed.
  Population and service access mostly held, health rose by 2, but favor fell
  by 5 and treasury crossed from 23 to -83; collections remained zero. Victory
  remains false.
- [x] Continue from audited D150 at tick 126,400. D151 selected
  `adjust_wages_up`; all 8 roots, native replay, and independent audit passed.
  Population and food access held, coverage fell by 36, health rose by 2,
  favor fell by 3, treasury declined from -83 to -193, and collections remained
  zero. Victory remains false.
- [x] Continue from audited D151 at tick 127,200. D152 selected
  `adjust_wages_up`; all 8 roots, native replay, and independent audit passed.
  Population and coverage each fell by 10, health rose by 2 and stocks by 200,
  while treasury declined from -193 to -307 and collections stayed zero.
  Victory remains false.
- [x] Continue from audited D152 at tick 128,000. D153 selected
  `adjust_wages_up`; all 8 roots, native replay, and independent audit passed.
  Population held, coverage fell by 50, health rose by 2 and stocks by 100,
  while treasury declined from -307 to -425 and collections stayed zero.
  Victory remains false.
- [x] Continue from audited D153 at tick 128,800. D154 selected
  `adjust_wages_up`; all 8 roots, native replay, and independent audit passed.
  Population held, coverage rose by 59, health rose by 2, and stocks fell by
  100, while treasury declined from -425 to -547 and collections stayed zero.
  Victory remains false.
- [x] Continue from audited D154 at tick 129,600. D155 selected
  `adjust_wages_up`; all 8 roots, native replay, and independent audit passed.
  Population held, coverage reached population parity, health rose by 2, and
  stocks fell by 100, while treasury declined from -547 to -673 and collections
  stayed zero. Victory remains false.
- [x] Continue from audited D155 at tick 130,400. D156 selected
  `adjust_wages_up`; all 8 roots, native replay, and independent audit passed.
  Population held, coverage fell by 34, health rose by 2, and stocks rose by
  100, while treasury declined from -673 to -803 and collections stayed zero.
  Victory remains false.
- [x] Continue from audited D156 at tick 131,200. D157 selected
  `adjust_wages_up`; all 8 roots, native replay, and independent audit passed.
  Population held, coverage fell by 7, health and stocks rose by 2 and 100,
  while favor fell to 1, treasury declined from -803 to -937, and collections
  stayed zero. Victory remains false.
- [x] Continue from audited D157 at tick 132,000. D158 selected
  `adjust_wages_up`; all 8 roots, native replay, and independent audit passed.
  Population held, coverage fell by 58, health rose by 2, and food stocks fell
  by 200, while treasury declined from -937 to -1,076 and collections stayed
  zero. Victory remains false.
- [x] Continue from audited D158 at tick 132,800. D159 selected
  `adjust_wages_up`; all 8 roots, native replay, and independent audit passed.
  Population fell by 5, coverage again matched population, health rose by 2,
  and stocks rose by 200; treasury declined from -1,076 to -1,220. Victory
  remains false.
- [x] Continue from audited D159 at tick 133,600. D160 selected
  `landscape_district_0`; all 8 roots, native replay, and independent audit
  passed. Population held, coverage returned to population parity, health and
  stocks rose by 2 and 100, while favor fell to zero and treasury declined from
  -1,220 to -1,377. Victory remains false.
- [x] Continue from audited D160 at tick 134,400. D161 selected
  `send_lavish_gift`; all 7 roots, native replay, and independent audit passed.
  Population and coverage held, favor rose by 10, and culture and health rose
  by 2; food stocks fell by 1,400 and treasury declined from -1,377 to -1,523.
  Victory remains false.
- [x] Continue from audited D161 at tick 135,200. D162 selected
  `send_generous_gift`; all 6 roots, native replay, and independent audit passed.
  Population and culture held, favor fell by 7, coverage fell by 68, health
  rose by 1, and stocks rose by 100; treasury declined from -1,523 to -1,670.
  Victory remains false.
- [x] Continue from audited D162 at tick 136,000. D163 selected
  `adjust_wages_down`; all 4 roots, native replay, and independent audit passed.
  Population fell by 40, culture by 20, coverage by 11, health by 1, and stocks
  by 100; treasury declined from -1,670 to -1,801. Victory remains false.
- [x] Continue from audited D163 at tick 136,800. D164 selected
  `adjust_wages_down`; all 5 roots, native replay, and independent audit passed.
  Population fell by 127, culture by 3, coverage by 115, food access by 52,
  fountain access fell to zero, and stocks fell by 2,300; treasury declined
  from -1,801 to -1,922. Victory remains false.
- [x] Continue from audited D164 at tick 137,600. D165 selected
  `adjust_wages_down`; all 5 roots, native replay, and independent audit passed.
  Population fell by 180, coverage by 265, food access by 68, health by 2,
  culture rose by 3, and stocks by 100; treasury declined from -1,922 to -2,016.
  Victory remains false.
- [x] Continue from audited D165 at tick 138,400. D166 selected
  `adjust_wages_down`; all 6 roots, native replay, and independent audit passed.
  Population and food access rose by 2, coverage fell by 5, health fell by 2,
  and stocks rose by 200; treasury declined from -2,016 to -2,103. Victory
  remains false.
- [x] Continue from audited D166 at tick 139,200. D167 selected
  `adjust_wages_down`; all 6 roots, native replay, and independent audit passed.
  Population fell by 22, coverage rose by 63, food access fell by 7, health by
  2, and stocks rose by 100; treasury declined from -2,103 to -2,189. Victory
  remains false.
- [x] Continue from audited D167 at tick 140,000. D168 selected
  `adjust_wages_down`; all 6 roots, native replay, and independent audit passed.
  Population fell by 55, coverage by 114, health by 12, stocks rose by 200,
  and treasury declined from -2,189 to -2,273. Victory remains false.
- [x] Continue from audited D168 at tick 140,800. D169 selected
  `adjust_wages_down`; all 7 roots, native replay, and independent audit passed.
  Population fell by 25, coverage rose by 19, health rose by 2, food access
  held, and stocks rose by 100; treasury declined from -2,273 to -2,357.
  Victory remains false.
- [x] Continue from audited D169 at tick 141,600. D170 selected
  `landscape_district_3`; all 7 roots, native replay, and independent audit
  passed. Population held, coverage rose by 35, food access by 15, health by 2,
  and stocks by 100; treasury declined from -2,357 to -2,492. Victory remains
  false.
- [x] Continue from audited D170 at tick 142,400. D171 selected
  `landscape_district_3`; all 7 roots, native replay, and independent audit
  passed. Population fell by 15, culture and health rose by 2, coverage fell by
  113, food access by 5, and stocks rose by 200; treasury declined from -2,492
  to -2,626. Victory remains false.
- [x] Continue from audited D171 at tick 143,200. D172 selected
  `adjust_tax_up`; all 7 roots, native replay, and independent audit passed.
  Population rose by 22, coverage by 7, food access by 10, health by 2, and
  stocks by 100; favor fell to zero and treasury declined from -2,626 to -2,711.
  Victory remains false.
- [x] Continue from audited D172 at tick 144,000. D173 selected
  `adjust_tax_down`; all 8 roots, native replay, and independent audit passed.
  Population held, coverage rose by 127 to population parity, culture and health
  fell by 2, food access and stocks held, and treasury declined by 88. Victory
  remains false.
- [x] Continue from audited D173 at tick 144,800. D174 selected
  `adjust_tax_up`; all 7 roots, native replay, and independent audit passed.
  Population fell by 20, coverage by 69, health by 2, and food access and stocks
  held; treasury declined by 86. Victory remains false.
- [x] Continue from audited D174 at tick 145,600. D175 selected
  `landscape_district_3`; all 8 roots, native replay, and independent audit
  passed. Population fell by 30, coverage by 55, health by 2, while food access
  rose by 42 to 123 residents; stocks fell by 200 and treasury by 125. Victory
  remains false.
- [x] Continue from audited D175 at tick 146,400. D176 selected
  `send_generous_gift`; all 7 roots, native replay, and independent audit passed.
  Favor rose by 5 and health by 2, while population fell by 37, coverage by 92,
  food access by 25, stocks reached zero, farm workers fell by 10, and treasury
  declined by 83. Victory remains false.
- [x] Continue from audited D176 at tick 147,200. D177 selected
  `send_modest_gift`; all 6 roots, native replay, and independent audit passed.
  Population fell by 21, favor by 2, and food access by 2; coverage rose by 50
  and health by 2. Food stocks stayed at zero, farm workers at 10, and treasury
  declined by 83. Victory remains false.
- [x] Continue from audited D177 at tick 148,000. D178 selected
  `send_modest_gift`; all 6 roots, native replay, and independent audit passed.
  Population, food access, and reserves held, coverage rose by 12 and health by
  2, but maximum house level fell from 3 to 2 and treasury declined by 81.
  Victory remains false.
- [x] Continue from audited D178 at tick 148,800. D179 selected
  `adjust_wages_down`; all 5 roots, native replay, and independent audit passed.
  Population fell by 28, coverage by 93, and food access by 23; culture and
  health rose by 2, food stocks and staffing held, while treasury declined by
  81. Victory remains false.
- [x] Continue from audited D179 at tick 149,600. D180 selected
  `adjust_wages_down`; all 6 roots, native replay, and independent audit passed.
  Population fell by 96, coverage by 112, food access by 51, and maximum house
  level fell to 1, while culture rose by 9 and health by 2. Food stocks remained
  zero and treasury declined by 77. Victory remains false.
- [x] Continue from audited D180 at tick 150,400. D181 selected
  `adjust_wages_down`; all 7 roots, native replay, and independent audit passed.
  Population, culture, food access, housing, and staffing held; coverage rose
  by 66, while health fell by 8 and treasury declined by 75. Victory remains
  false.
- [x] Continue from audited D181 at tick 151,200. D182 selected
  `adjust_wages_down`; all 7 roots, native replay, and independent audit passed.
  Population, culture, food access, and staffing held; coverage rose by 49 and
  health by 2, while treasury declined by 75. Food stocks remained zero and
  victory remains false.
- [x] Continue from audited D182 at tick 152,000. D183 selected
  `adjust_wages_down`; all 7 roots, native replay, and independent audit passed.
  Population, culture, and food access held, coverage fell by 3, health rose by
  2, and treasury declined by 75. Food stocks remained zero. Victory remains
  false.
- [x] Continue from audited D183 at tick 152,800. D184 selected
  `adjust_wages_down`; all 7 roots, native replay, and independent audit passed.
  Population fell by 5, coverage by 14, favor fell to zero, health rose by 2,
  and food access and stocks held. Treasury declined by 73. Victory remains
  false.
- [x] Continue from audited D184 at tick 153,600. D185 selected
  `adjust_wages_down`; all 7 roots, native replay, and independent audit passed.
  Population fell by 12 and coverage by 135; health rose by 2, while food
  access and staffing held and treasury declined by 74. Food stocks remained
  zero. Victory remains false.
- [x] Continue from audited D185 at tick 154,400. D186 selected
  `landscape_district_3`; all 8 roots, native replay, and independent audit
  passed. Population, culture, food access, housing, and staffing held; coverage
  rose by 130 and health by 2, while treasury declined by 122. Food stocks
  remained zero. Victory remains false.
- [x] Continue from audited D186 at tick 155,200. D187 selected
  `landscape_district_3`; all 8 roots, native replay, and independent audit
  passed. Population, culture, food access, staffing, and housing held; coverage
  rose by 17 and health by 2, while treasury declined by 123. Food stocks
  remained zero. Victory remains false.
- [x] Continue from audited D187 at tick 156,000. D188 selected
  `landscape_district_3`; all 8 roots, native replay, and independent audit
  passed. Population fell by 5, coverage by 15, health rose by 2, while food
  access and stocks held; treasury declined by 124. Victory remains false.
- [x] Continue from audited D188 at tick 156,800. D189 selected
  `adjust_tax_down`; all 8 roots, native replay, and independent audit passed.
  Population fell by 5, coverage by 135, health rose by 2, and food access and
  stocks held; treasury declined by 77. Victory remains false.
- [x] Continue from audited D189 at tick 157,600. D190 selected
  `adjust_wages_down`; all 7 roots, native replay, and independent audit passed.
  Population fell by 7, coverage rose by 89, health by 2, and food access and
  stocks held; treasury declined by 75. Victory remains false.
- [x] Continue from audited D190 at tick 158,400. D191 selected
  `adjust_wages_down`; all 7 roots, native replay, and independent audit passed.
  Population, culture, favor, food access, and stocks held; coverage rose by 39
  and health by 2, while treasury declined by 75. Victory remains false.
- [x] Continue from audited D191 at tick 159,200. D192 selected
  `landscape_district_3`; all 7 roots, native replay, and independent audit
  passed. Population and food access held, health rose by 2, coverage fell by
  15, and treasury declined by 87. Food stocks remained zero. Victory remains
  false.
- [x] Continue from audited D192 at tick 160,000. D193 selected
  `send_generous_gift`; all 6 roots, native replay, and independent audit passed.
  Favor rose by 5, coverage by 8, and health by 2; population, food access, and
  reserves held, while treasury declined by 76. Victory remains false.
- [x] Continue from audited D193 at tick 160,800. D194 selected
  `send_modest_gift`; all 5 roots, native replay, and independent audit passed.
  Favor rose by 1 and health by 2, while coverage fell by 128; population,
  food access, and reserves held, and treasury declined by 77. Victory remains
  false.
- [x] Continue the D83 rebranch from audited D194 at tick 161,600. D195 selected
  `send_modest_gift`; all 5 roots, native replay, and independent audit passed.
  Coverage rose by 96 and health by 2; farm workers fell from 10 to 0, while
  treasury declined by 77. Population, food access, and stocks held; victory
  remains false.
- [x] Continue the D83 rebranch from audited D195 at tick 162,400. D196 selected
  `adjust_wages_down`; all 4 roots, native replay, and independent audit passed.
  Population rose by 2, coverage by 46, farm workers returned to 10, and health
  rose by 2; favor fell to 0 and treasury declined by 76. Food access and
  stocks held; victory remains false.
- [x] Continue the D83 rebranch from audited D196 at tick 163,200. D197 selected
  `adjust_wages_down`; all 5 roots, native replay, and independent audit passed.
  Health rose by 2 while coverage fell by 22 and treasury declined by 77.
  Population, food access, staffing, and stocks held; victory remains false.
- [x] Continue the D83 rebranch from audited D197 at tick 164,000. D198 again
  selected `adjust_wages_down`; all 5 roots, native replay, and independent audit
  passed. Coverage fell by 24, farm workers fell from 10 to 0, and treasury
  declined by 75; population, health, food access, and stocks held. The repeated
  choice does not establish selection stability. Victory remains false.
- [x] Continue from audited D198 at tick 164,800. D199 selected
  `adjust_wages_down`; all 5 forecasts and independent terminal replay/audit
  passed. Native bankruptcy ended the run after 642 ticks at tick 165,442 with
  treasury -5,002, population 322, and coverage 192. Victory remains false.
- [x] Rebranch from audited D198 at tick 164,800 as D200 after the D199
  bankruptcy. It selected the same root and reproduced the same bankruptcy at
  tick 165,442 after 642 ticks; forecasts, terminal replay, and independent
  audit passed. This is a deterministic repeat, not a new campaign outcome.
- [x] Probe audited D198 as D201 with `rotate_decision` indexed presentation
  order. All 5 forecasts, terminal replay, and independent audit passed, but the
  model still selected `adjust_wages_down` and reproduced the same bankruptcy.
  The ordering change did not alter this decision.
- [x] Probe audited D198 as D202 with `rotate_half` indexed presentation order.
  After a zero-call retry for a still-loaded Ollama placement, all 5 legal-root
  forecasts, terminal replay, and independent audit passed. Every candidate
  forecast ended bankrupt at tick 642; the actual run repeated bankruptcy at
  tick 165,442 after 642 ticks. Neither tested rotation changed the selected
  root. The current D198 menu cannot complete another delivery.
- [x] Rebranch from audited D194 as D203 with `rotate_half`. All 5 roots,
  native replay, and independent audit passed; `send_modest_gift` reproduced
  the D195 endpoint at tick 162,400. This is a validated rebranch, not a policy
  improvement.
- [x] Continue the D203 rebranch from tick 162,400 with `rotate_half`. D204
  selected `adjust_wages_down`; all 4 roots, replay, and independent audit
  passed. It reproduced D196 at tick 163,200: population rose by 2, coverage by
  46, farm workers returned to 10, health rose by 2, and treasury fell by 76.
  Food stocks and access held; victory remains false.
- [x] Continue the D204 rebranch from tick 163,200 with `rotate_half`. D205
  selected `adjust_wages_down`; all 5 roots, replay, and independent audit
  passed. It reproduced D197 at tick 164,000: population held at 329, health
  rose by 2, coverage fell by 22, and treasury fell by 77. Food access, stocks,
  and staffing held; victory remains false.
- [x] Continue the D205 rebranch from tick 164,000 with `rotate_half`. D206
  selected `adjust_wages_down`; all 5 roots, native replay, and independent audit
  passed. It reproduced D198 at tick 164,800. Four root futures bankrupt at
  tick 165,442; the remaining root forecasts mission loss at tick 166,183.
- [x] Rebranch from audited D170 as D207 with `rotate_half`. All 7 roots,
  native replay, and independent audit passed. `landscape_district_3` reproduced
  D171 at tick 143,200: population 571, coverage 459, food stocks 2,300, and
  treasury -2,626.
- [x] Probe audited D170 as D208 with `rotate_one`. All 7 roots, native replay,
  and independent audit passed. It selected `adjust_tax_up`, unlike D207's
  `landscape_district_3`; the endpoint matched D171 on population, service,
  health, and food, with treasury 50 higher and 2 yearly collections. This is
  consistent with order sensitivity but does not establish a stable effect.
- [x] Continue D208 from tick 143,200 with `rotate_one`. D209 again selected
  `adjust_tax_up`; all 8 roots, native replay, and independent audit passed.
  Population rose by 6, fed residents by 6, health by 2, and food stocks by 100;
  treasury fell by 82 and yearly collections reset to 0. Two steps do not
  establish a stable policy effect.
- [x] Continue the D209 rebranch from tick 144,000 with `rotate_one`. D210 again
  selected `adjust_tax_up`; all 8 roots, native replay, and independent audit
  passed. Coverage rose by 117 to match population and collections rose by 8;
  culture fell by 2 and treasury by 79. Food access and stocks held; victory
  remains false.
- [x] Continue the D210 rebranch from tick 144,800 with `rotate_one`. D211
  selected `adjust_tax_up` for a third consecutive step; all 8 roots, native
  replay, and independent audit passed. Collections rose by 10, but treasury
  fell by 78, population by 20, coverage by 69, and health by 2. Food stocks,
  food access, and staffing held; victory remains false.
- [x] Continue the D211 rebranch from tick 145,600 with `rotate_one`. D212
  selected `adjust_tax_up` for a fifth consecutive step; all 8 roots, native
  replay, and independent audit passed. Collections rose by 12, but treasury
  fell by 76, population by 5, coverage by 30, and health by 2.
- [x] Continue D212 at tick 146,400 with `rotate_one`. D213 again selected
  `adjust_tax_up`; all 8 roots and audits passed. Health rose by 2, but food
  access fell by 18, stocks by 1,500, coverage by 55, staffing by 10, and
  treasury by 74; collections rose by 12.
- [x] Continue D213 at tick 147,200 with `rotate_one`. D214 selected
  `adjust_tax_up` for a seventh consecutive step; all gates passed. Coverage
  rose by 75, stocks by 100, health by 1, and collections by 17; population
  fell by 6, food access by 2, and treasury by 70.
- [x] Continue D214 at tick 148,000 with `rotate_one`. D215 selected `wait`;
  all 8 roots and audits passed. Coverage rose by 48 to match population,
  stocks by 100, and collections by 19; treasury fell by 68.
- [x] Continue D215 at tick 148,800 with `rotate_one`. D216 again selected
  `wait`; all gates passed. Stocks rose by 100 and collections by 18, but
  coverage fell by 49 and treasury by 70.
- [x] Continue D216 at tick 149,600 with `rotate_one`. D217 selected
  `send_modest_gift`; all gates passed. Favor rose to 3, stocks by 100, and
  collections by 15, but population fell by 5, coverage by 83, health by 1,
  and treasury by 73.
- [x] Continue D217 at tick 150,400 with `rotate_one`. D218 again selected
  `send_modest_gift`; all 8 roots, native replay, and independent audit passed.
  Favor rose by 1, coverage by 30, stocks by 100, and collections by 14;
  population and food access held, while treasury fell by 75.
- [x] Continue D218 at tick 151,200 with `rotate_one`. D219 again selected
  `send_modest_gift`; all 8 roots, native replay, and independent audit passed.
  Coverage rose by 49, stocks by 100, and collections by 17; population,
  favor, health, and food access held, while treasury fell by 72.
- [x] Continue D219 at tick 152,000 with `rotate_one`. D220 again selected
  `send_modest_gift`; all 8 roots, native replay, and independent audit passed.
  Coverage rose by 38, stocks by 100, and collections by 18; population,
  favor, health, and food access held, while treasury fell by 72.
- [x] Continue D220 at tick 152,800 with `rotate_one`. D221 selected
  `send_modest_gift`; all 7 roots, native replay, and independent audit passed.
  Coverage fell by 14, stocks by 1,500, favor by 4, and collections reset from
  160 to 0; population, food access, health, and staffing held; treasury fell
  by 73.
- [x] Continue D221 at tick 153,600 with `rotate_one`. D222 selected
  `send_modest_gift`; all 7 roots, native replay, and independent audit passed.
  Stocks recovered by 100 from 100, but coverage fell by 145, population by 5,
  and treasury by 78; food access, health, and staffing held.
- [x] Continue D222 at tick 154,400 with `rotate_one`. D223 selected
  `landscape_district_3`; all 6 roots, native replay, and independent audit
  passed. Coverage rose by 84, stocks by 100, and collections by 16, but
  population fell by 10, health by 1, and treasury by 124.
- [x] Continue D223 at tick 155,200 with `rotate_one`. D224 selected
  `send_modest_gift`; all 6 roots, native replay, and independent audit passed.
  Population fell by 115, coverage by 114, food access by 30, and stocks reached
  zero; culture rose by 4, health by 2, and treasury fell by 74.
- [x] Probe D224 at tick 156,000 with `rotate_one`. D225 selected `wait`; all
  5 roots, native replay, and independent audit passed. The city remained
  nonterminal through 800 ticks, but population fell by 50 to 361, stocks held
  at 0, coverage fell by 10, and treasury fell by 75.
- [x] Probe D225 at tick 156,800 with `rotate_one`. D226 selected `wait`; all
  6 roots, native replay, and independent audit passed. The city remained
  nonterminal, population held at 361, stocks at 0, and health rose by 2, but
  coverage fell by 130 and treasury by 77.
- [x] Probe D226 at tick 157,600 with `rotate_one`. D227 selected
  `landscape_district_3`; all 7 roots, native replay, and independent audit
  passed. Population held at 361 and stocks at 0; coverage rebounded by 130,
  health rose by 2, and treasury fell by 126.
- [x] Probe D227 at tick 158,400 with `rotate_one`. D228 selected
  `landscape_district_3`; all 7 roots, native replay, and independent audit
  passed. Stocks remained at 0 and food access at 27; coverage rose by 10, but
  population fell by 7, health by 8, and treasury by 125.
- [x] Probe D228 at tick 159,200 with `rotate_one`. D229 selected
  `landscape_district_3`; all 7 roots, native replay, and independent audit
  passed. Population fell by 10, food access by 5, and treasury by 126; stocks
  remained 0, coverage nearly held, and health rose by 2.
- [x] Probe D229 at tick 160,000 with `rotate_one`. D230 selected
  `landscape_district_3`; all 7 roots, native replay, and independent audit
  passed. Population and coverage held, health rose by 2, stocks stayed 0 and
  food access 22, while treasury fell by 126.
- [x] Probe D230 at tick 160,800 with `rotate_one`. D231 selected
  `adjust_tax_up`; all 7 roots, native replay, and independent audit passed.
  Population held and health rose by 2, but coverage fell by 123; stocks stayed
  at 0, food access at 22, and treasury fell by 83.
- [x] Probe D231 at tick 161,600 with `rotate_one`. D232 selected
  `adjust_tax_up`; all 8 roots, native replay, and independent audit passed.
  The legal menu expanded from 7 to 8 roots; population held, coverage rose by
  128, health by 2, stocks stayed 0, and treasury fell by 77.
- [x] Probe D232 at tick 162,400 with `rotate_one`. D233 selected
  `adjust_tax_up`; all 8 roots, native replay, and independent audit passed.
  Population held, coverage rebounded by 128, health rose by 2, stocks stayed
  at 0, food access at 22, collections reset to 0, and treasury fell by 76.
- [x] Probe D233 at tick 163,200 with `rotate_one`. D234 selected
  `adjust_tax_up`; all 8 roots, native replay, and independent audit passed.
  Population fell by 17, coverage by 20, and treasury by 76; stocks remained 0,
  food access 22, and health rose by 2. No terminal state yet.
- [x] Probe D234 at tick 164,000 with `rotate_one`. D235 selected
  `adjust_tax_up`; all 8 roots, native replay, and independent audit passed.
  Population fell by 27, coverage by 150, and farm workers from 10 to 0; stocks
  stayed empty and treasury fell by 79 to -4,860. No terminal message yet.
- [x] Probe D235 at tick 164,800. All eight roots forecast the same defeat at
  tick 165,133; D236 selected `adjust_tax_up` and native replay verified that
  terminal defeat after 333 of 800 planned ticks.
- [x] Rebranch from audited D234 at tick 164,000. D237 selected
  `adjust_tax_up`, completed 800 ticks, and independently audited; it exactly
  reproduced D235. All eight roots forecast defeat at tick 165,133.
- [x] Rebranch from D230's tick-160,800 endpoint using `rotate_half`. D238
  selected `landscape_district_3`; all seven roots forecast defeat at tick
  165,133. Native replay and independent audit passed through tick 161,600.
- [x] Rebranch from audited D170 at tick 142,400 using `rotate_decision`.
  D240 selected `landscape_district_3` and independently audited; it exactly
  reproduced D207 at tick 143,200.
- [x] Continue D240 from tick 143,200 with D241. After a zero-call
  model-placement guard, retrying after unload passed replay and independent
  audit. It selected `landscape_district_3` and reached tick 144,000:
  population 593, health 66, treasury -2,751, stocks 2,400, food access 81,
  and coverage 466. Victory remains false.
- [x] Continue D247 from tick 148,800 with D248. Five roots, native replay,
  and independent audit passed. `wait` held stocks at 0 and farms at 10;
  population fell to 457, food access to 73, coverage to 346, and treasury to
  -3,353. Culture and health rose to 6 and 68. Victory remains false.
- [x] Continue D248 from tick 149,600 with D249. Five roots, native replay,
  and independent audit passed. `wait` ended at population 361, culture 15,
  health 70, stocks 0, food access 22, coverage 234, farms 10, and treasury
  -3,433. Victory remains false.
- [x] Continue D249 from tick 150,400 with D250. Six roots, native replay,
  and independent audit passed. `wait` held population at 361 and culture at 15;
  health fell to 62, stocks stayed at 0, food access held at 22, coverage rose
  to 300, farms stayed at 10, and treasury fell to -3,513. Victory remains false.
- [x] Continue D250 from tick 151,200 with D251. Six roots, independent
  forecast replay, native replay, and independent audit passed. `wait` held
  population at 361, raised coverage to 349, and health to 64; food access held
  at 22, stocks stayed at 0, farms at 10, and treasury fell to -3,594. Victory
  remains false.
- [x] Continue D251 from tick 152,000 with D252. Seven roots, independent
  forecast replay, native replay, and independent audit passed. `adjust_tax_up`
  held population at 361 and raised health to 66; food access held at 22,
  stocks stayed at 0, coverage slipped to 346, farms stayed at 10, and treasury
  fell to -3,675. Victory remains false.
- [x] Continue D252 from tick 152,800 with D253. Eight roots, independent
  forecast replay, native replay, and independent audit passed. `adjust_tax_up`
  ended at population 356, health 68, food access 22, coverage 332, stocks 0,
  farms 10, and treasury -3,754. Victory remains false.
- [x] Continue D253 from tick 153,600 with D254. Eight roots, independent
  forecast replay, native replay, and independent audit passed. `wait` ended
  at population 344, health 70, food access 22, coverage 197, stocks 0, farms
  10, and treasury -3,836. Victory remains false.
- [x] Continue D254 from tick 154,400 with D255. Eight roots, independent
  forecast replay, native replay, and independent audit passed. `wait` held
  population at 344 and raised coverage to 327 and health to 72; food access
  held at 22, stocks at 0, farms at 10, and treasury fell to -3,917. Victory
  remains false.
- [x] Continue D255 from tick 155,200 with D256. Eight roots, independent
  forecast replay, native replay, and independent audit passed. `send_modest_gift`
  held population at 344 and raised coverage to 344 and health to 74; favor
  stayed at 0, food access at 22, stocks at 0, farms at 10, and treasury fell
  to -3,998. Victory remains false.
- [x] Continue D256 from tick 156,000 with D257. Eight roots, independent
  forecast replay, native replay, and independent audit passed. `send_modest_gift`
  ended at population 339, health 76, food access 22, coverage 329, stocks 0,
  farms 10, and treasury -4,080. Favor remained 0 and victory is false.
- [x] Continue D257 from tick 156,800 with D258. Seven roots, independent
  forecast replay, native replay, and independent audit passed. `send_modest_gift`
  ended at population 334, health 78, food access 22, coverage 194, stocks 0,
  farms 10, and treasury -4,164. Favor remained 0 and victory is false.
- [x] Continue D258 from tick 157,600 with D259. Seven roots, independent
  forecast replay, native replay, and independent audit passed. `send_modest_gift`
  ended at population 327, health 80, food access 22, coverage 283, stocks 0,
  farms 10, and treasury -4,248. Favor remained 0 and victory is false.
- [x] Continue D259 from tick 158,400 with D260. Six roots, independent
  forecast replay, native replay, and independent audit passed.
  `landscape_district_3` held population at 327 and raised coverage to 322 and
  health to 82; food access stayed 22, stocks 0, farms 10, and treasury fell
  to -4,380. Favor remained 0 and victory is false.
- [x] Continue D260 from tick 159,200 with D261. Seven roots, independent
  forecast replay, native replay, and independent audit passed.
  `landscape_district_3` ended at population 327, health 84, food access 22,
  coverage 307, stocks 0, farms 10, and treasury -4,513. Favor remains 0 and
  victory is false.
- [x] Continue D261 from tick 160,000 with D262. Seven roots, independent
  forecast replay, native replay, and independent audit passed.
  `adjust_tax_up` held population at 327, raised coverage to 315 and health to
  86; food access held at 22, stocks at 0, farms at 10, and treasury fell to
  -4,597. Favor remained 0 and victory is false.
- [x] Continue D262 from tick 160,800 with D263. Seven roots, independent
  forecast replay, native replay, and independent audit passed.
  `landscape_district_3` held population at 327, raised health to 88, but
  coverage fell to 187 and treasury to -4,733; food access held at 22, stocks
  at 0, farms at 10. Favor remains 0 and victory is false.
- [x] Continue D263 from tick 161,600 with D264. Seven roots, independent
  forecast replay, native replay, and independent audit passed. `wait` held
  population at 327, raised coverage to 283 and health to 90, but farm workers
  fell to 0 and treasury to -4,820; food access stayed 22, stocks 0. Favor
  remains 0 and victory is false.
- [x] Continue D264 from tick 162,400 with D265. Seven roots, independent
  forecast replay, native replay, and independent audit passed.
  `send_modest_gift` ended at population 329, health 92, food access 22,
  coverage 329, farms 10, and treasury -4,905. Favor stayed 0, stocks stayed 0,
  and victory is false.
- [x] Continue D265 from tick 163,200 with D266. Seven roots, independent
  forecast replay, native replay, and independent audit passed.
  `send_modest_gift` held population at 329, raised health to 94, but coverage
  fell to 307 and treasury to -4,993; food access remained 22, farms 10, stocks
  0. Favor stayed 0 and victory is false.
- [x] Continue D266 from tick 164,000 with D267 after the prior Ollama alias
  unloads. All six roots forecast bankruptcy at tick 164,642; the schema-valid
  `send_modest_gift` delivery reached that same terminal outcome after 642
  ticks. Independent forecast replay, native replay, and successor audit
  passed. D266's seven roots likewise forecast bankruptcy (one at 163,842,
  six at 164,642). No tested root from these two late checkpoints survives.
- [x] Rebranch from audited D252 at tick 152,800 after the D266-D269 late
  branches showed no forecast-surviving roots. D270-D275 each had eight legal
  roots with complete, independently replayed 4,800-tick nonterminal forecasts;
  all six schema-valid model deliveries, native replays, and successor audits
  passed. The model selected `adjust_tax_up` six times. At D275, population was
  334, coverage 194, health 78, treasury -4,142, food access 22, stocks 0,
  farm workers 10, and victory false. These menus establish short-horizon
  survival on this fork, not policy quality or a campaign win.
- [x] Continue the D252 rebranch from D275 at tick 157,600 with D276. All eight
  roots had independently replayed 4,800-tick nonterminal forecasts; the
  schema-valid `wait` delivery completed 800 ticks and native replay and
  independent audit passed. At tick 158,400, population was 327, coverage 283,
  health 80, treasury -4,220, food access 22, stocks 0, and farms 10. Victory
  remains false.
- [x] Continue the D252 rebranch from D276 at tick 158,400 with D277. All eight
  roots independently forecast a complete nonterminal horizon; schema-valid
  `send_modest_gift` delivery and both native replay and independent audit
  passed. At tick 159,200, population was 327, coverage 322, health 82,
  treasury -4,295, food access 22, stocks 0, farms 10, favor 3. Victory remains
  false.
- [x] Continue the D252 rebranch from D277 at tick 159,200 with D278. All eight
  roots independently forecast a complete nonterminal horizon; schema-valid
  `send_modest_gift` delivery and both native replay and independent audit
  passed. At tick 160,000, population was 327, coverage 307, health 84,
  treasury -4,372, food access 22, stocks 0, farms 10, favor 4. Victory remains
  false.
- [x] Continue the D252 rebranch from D278 at tick 160,000 with D279. All eight
  roots independently forecast a complete nonterminal horizon; schema-valid
  `send_modest_gift` delivery and both native replay and independent audit
  passed. At tick 160,800, population was 327, coverage 315, health 86,
  treasury -4,448, food access 22, stocks 0, farms 10, favor 4. Victory remains
  false.
- [x] Continue the D252 rebranch from D279 at tick 160,800 with D280. All seven
  roots independently forecast a complete nonterminal horizon; schema-valid
  `send_modest_gift` delivery and both native replay and independent audit
  passed. At tick 161,600, population was 327, coverage 187, health 88,
  treasury -4,530, food access 22, stocks 0, farms 10, favor 4. Victory remains
  false.
- [x] Continue the D252 rebranch from D280 at tick 161,600 with D281. All seven
  roots forecast native campaign defeat at tick 166,183; independent forecast
  replay verified the terminal branches. Schema-valid `send_modest_gift`
  delivery and native replay and independent audit passed. At tick 162,400,
  population was 327, coverage 283, health 90, treasury -4,612, food access 22,
  stocks 0, farms 0, favor 4. Victory remains false.
- [x] Continue the D252 rebranch from D281 at tick 162,400 with D282. All seven
  roots independently forecast native defeat at the same global tick 166,183;
  schema-valid `send_modest_gift` delivery and both native replay and audit
  passed. At tick 163,200, population was 329, coverage 329, health 92,
  treasury -4,688, food access 22, stocks 0, farms 10, favor 0. Victory remains
  false.
- [x] Continue from D282 at tick 163,200 with D283 under terminal-aware
  forecasting and independent replay. All six roots predicted defeat at the
  same global tick 166,183. Schema-valid `landscape_district_3` delivery and
  native replay and independent audit passed. At tick 164,000, population was
  329, coverage 307, health 94, treasury -4,816, food access 22, stocks 0,
  farms 10. Victory remains false.
- [x] Continue from D283 at tick 164,000 with D284 under terminal-aware
  forecasting and independent replay. One root forecast bankruptcy at 165,442;
  the other five forecast defeat at 166,183. Schema-valid
  `landscape_district_3` delivery and native replay and independent audit
  passed. At tick 164,800, population was 329, coverage 283, health 94,
  treasury -4,943, food access 22, stocks 0, farms 0. Victory remains false.
- [x] Continue from D284 at tick 164,800 with D285 under terminal-aware
  forecasting and independent replay. All seven roots forecast bankruptcy at
  tick 165,442. The schema-valid `adjust_tax_up` delivery reached that exact
  terminal endpoint after 642 ticks; independent native replay and successor
  audit passed. Population was 322, coverage 192, health 96, treasury -5,018,
  food access 22, stocks 0, farms 0. Victory remains false.
- [x] Compare candidate presentation ordering on an identical D252 checkpoint
  with D286 (`rotate_half`). All eight roots survived and independently replayed
  4,800 ticks; the schema-valid response again selected `adjust_tax_up`, as in
  D270's `rotate_one` presentation. Native replay and successor audit passed
  through tick 153,600. This one-state comparison did not change the choice.
- [x] Continue the audited D286 nonterminal branch with D287 under
  terminal-aware forecasting and replay gates. All eight roots and independent
  forecast replay passed 4,800 ticks; the schema-valid model again selected
  `adjust_tax_up`. Native replay and successor audit passed to tick 154,400,
  where population was 344 and treasury -3,835. No tracked objective improved.
- [x] Continue from D287 as D288. All eight roots and independent forecast
  replay passed 4,800 ticks; the schema-valid model selected `adjust_tax_up`
  for a third consecutive decision. Native replay and successor audit passed
  at tick 155,200. Culture stayed at 15 and treasury fell to -3,913.
- [x] Continue from D288 as D289 with terminal-aware forecast, schema, replay,
  and audit gates. All eight roots forecast and independently replayed 4,800
  ticks; the model selected `adjust_tax_up` for a fourth consecutive decision.
  Native replay and successor audit passed to tick 156,000. Yearly collections
  rose from 8 to 16 while treasury fell to -3,989; culture stayed at 15.
- [x] Continue from D289 as D290. All eight roots and independent forecast
  replay passed 4,800 ticks; `adjust_tax_up` was selected for a fifth
  consecutive decision. Native replay and successor audit passed at tick
  156,800. Collections rose to 25 while treasury fell to -4,065 and population
  to 339. Victory remains false.
- [x] Continue from D290 as D291. All eight roots and independent forecast
  replay passed 4,800 ticks; the model selected `adjust_tax_up` for a sixth
  consecutive decision. Native replay and successor audit passed at tick
  157,600. Collections rose to 34 while treasury fell to -4,142; culture stayed
  at 15 and population fell to 334.
- [x] Rebranch from D252 as D292 with `rotate_decision`. All eight roots and
  independent forecast replay passed 4,800 ticks; the schema-valid response
  selected `adjust_tax_up`, matching D270 (`rotate_one`) and D286
  (`rotate_half`). Native replay and successor audit passed to tick 153,600.
  Three order variants on this one source state did not change the selection.
- [x] Rebranch from D252 as D293 with `--omit-recent-history`. The same eight
  roots and full independent forecast replay passed; the response changed from
  `adjust_tax_up` (D270/D286/D292) to `send_generous_gift`. Native replay and
  successor audit passed at tick 153,600. Personal savings fell from 83 to 15
  with no population or culture gain. This is a one-state selector contrast.
- [x] Continue D293 as D294 with the history hint still omitted. Six legal
  roots passed independent 4,800-tick forecast replay; the model selected
  `adjust_wages_down`. Native replay and successor audit passed to tick 154,400.
  Population was 344, culture 15, treasury -3,838, and savings 23.
- [x] Continue D294 as D295 with the same evidence gates and history ablation.
  Seven roots and independent 4,800-tick forecast replay passed; the model
  selected `send_modest_gift`. Native replay and successor audit passed at tick
  155,200. Savings fell to 9, treasury to -3,920, and culture stayed at 15.
- [x] Continue D295 as D296 with recent history omitted. Six roots passed
  independent 4,800-tick forecast replay; the model again selected
  `adjust_wages_down`. Native replay and audit passed at tick 156,000. Population
  was 344, culture 15, treasury -4,002, and savings 17.
- [x] Continue D296 as D297 with recent history omitted. Six roots and
  independent 4,800-tick forecast replay passed; the model again selected
  `adjust_wages_down`. Native replay and audit passed to tick 156,800.
  Population was 339, culture 15, treasury -4,082, savings 25.
- [x] Continue D297 as D298 with recent history omitted. Seven roots and
  independent 4,800-tick forecast replay passed; the model selected
  `send_modest_gift`. Native replay and audit passed at tick 157,600. Population
  was 334, culture 15, treasury -4,163, and savings 10.
- [x] Continue D298 as D299 with recent history omitted. Six roots and
  independent 4,800-tick forecast replay passed; the model selected
  `adjust_wages_down` again. Native replay and audit passed at tick 158,400.
  Population was 327, culture 15, treasury -4,243, and savings 18.
- [x] Continue D299 as D300 with recent history omitted. Six roots and
  independent 4,800-tick forecast replay passed; the model again selected
  `adjust_wages_down`. Native replay and audit passed to tick 159,200.
  Population was 327, culture 15, treasury -4,321, and savings 26.
- [x] Continue D300 as D301. Seven roots and independent 4,800-tick forecast
  replay passed; the model selected `send_modest_gift` after two wage cuts.
  Native replay and audit passed at tick 160,000. Population was 327, culture
  15, treasury -4,400, and savings 11.
- [x] Continue D301 as D302. Six roots and independent 4,800-tick forecast
  replay passed; the model selected `adjust_wages_down` for a third consecutive
  time. Native replay and audit passed at tick 160,800. Population was 327,
  culture 15, treasury -4,478, and savings 19.
- [x] Continue D302 as D303 with recent history omitted. Six roots and
  independent 4,800-tick forecast replay passed; the model selected
  `adjust_tax_down`. Native replay and audit passed at tick 161,600. Population
  was 327, culture 15, treasury -4,558, savings 27.
- [x] Continue D303 as D304 with recent history omitted. Six roots and
  independent 4,800-tick forecast replay passed; the model selected
  `send_modest_gift`. Native replay and audit passed at tick 162,400. Population
  was 327, culture 15, treasury -4,639, and savings 12.
- [x] Continue D304 as D305 with recent history omitted. Five roots and
  independent 4,800-tick forecast replay passed; the model selected
  `adjust_wages_up`. Native replay and audit passed at tick 163,200. Population
  rose to 329; culture stayed 15 and treasury fell to -4,720.
- [x] Continue D305 as D306 with recent history omitted. Five roots and
  independent 4,800-tick forecast replay passed; the model again selected
  `adjust_wages_up`. Native replay and audit passed at tick 164,000. Population
  was 329, culture 15, treasury -4,805, and savings 28.
- [x] Continue D306 as D307 with recent history omitted. Six roots and
  independent 4,800-tick forecast replay passed; the model selected
  `send_modest_gift`. Native replay and audit passed at tick 164,800. Population
  was 329, culture 15, treasury -4,890, and savings 13.
- [x] Continue D307 as D308 with recent history omitted. Five roots and
  independent 4,800-tick forecast replay passed; the model selected
  `adjust_wages_up` again. Native replay and audit passed at tick 165,600.
  Population was 322, culture 15, treasury -4,977, and savings 21.
- [x] Continue D308 as D309 with recent history omitted. Four legal roots
  forecast and independently replayed campaign defeat at tick 166,183. The
  schema-valid `adjust_wages_down` response reached that terminal in 583 ticks;
  native replay verified it, while the successor audit correctly declined to
  certify an incomplete 800-tick delivery.
- [x] Rebranch from audited D291 as D310. Eight roots passed independent
  4,800-tick forecast replay; `landscape_district_3` delivered 800 ticks and
  passed native replay and audit at tick 158,400.
- [x] Continue D310 as D311. Eight roots passed independent 4,800-tick
  forecast replay; `adjust_tax_down` delivered 800 ticks and passed native
  replay and audit at tick 159,200.
- [x] Continue D311 as D312. Eight roots passed independent 4,800-tick
  forecast replay; `adjust_tax_down` delivered 800 ticks and passed native
  replay and audit at tick 160,000.
- [x] Continue D312 as D313. Eight roots passed independent 4,800-tick
  forecast replay; `adjust_tax_down` delivered 800 ticks and passed native
  replay and audit at tick 160,800.
- [x] Continue D313 as D314. Eight roots passed independent 4,800-tick
  forecast replay; `adjust_tax_down` delivered 800 ticks and passed native
  replay and audit at tick 161,600.
- [x] Continue D314 as D315. Eight roots passed independent 4,800-tick
  forecast replay; `adjust_tax_down` delivered 800 ticks and passed native
  replay and audit at tick 162,400.
- [x] Continue D315 as D316. Eight roots passed independent 4,800-tick
  forecast replay; `adjust_tax_down` delivered 800 ticks and passed native
  replay and audit at tick 163,200.
- [x] Continue D316 as D317. Eight roots passed independent 4,800-tick
  forecast replay; `adjust_tax_down` delivered 800 ticks and passed native
  replay and audit at tick 164,000.
- [x] Continue D317 as D318. Seven roots passed independent 4,800-tick
  forecast replay; `adjust_wages_down` delivered 800 ticks and passed native
  replay and audit at tick 164,800.
- [x] Continue D318 as D319. Seven roots forecast bankruptcy at tick 165,442;
  the schema-valid `adjust_wages_down` delivery reached the same terminal in
  642 ticks, confirmed by native replay and successor evidence audit.
- [x] Rebranch from audited D291 as D320 with recent history omitted. Eight
  roots passed independent 4,800-tick replay; `send_generous_gift` delivered
  800 ticks and passed native replay and audit at tick 158,400. The paired
  history-retained D310 choice was `landscape_district_3`.
- [x] Continue D320 as D321 with recent history omitted. Seven roots passed
  independent 4,800-tick replay; `send_modest_gift` delivered 800 ticks and
  passed native replay and audit at tick 159,200.
- [x] Continue D321 as D322 with recent history omitted. Seven roots passed
  independent 4,800-tick replay; `send_modest_gift` delivered 800 ticks and
  passed native replay and audit at tick 160,000.
- [x] Continue D322 as D323 with recent history omitted. Six roots passed
  independent 4,800-tick replay; `adjust_wages_down` delivered 800 ticks and
  passed native replay and audit at tick 160,800.
- [x] Continue D323 as D324 with recent history omitted. Seven roots passed
  independent 4,800-tick replay; `send_modest_gift` delivered 800 ticks and
  passed native replay and audit at tick 161,600.
- [x] Continue D324 as D325 with recent history omitted. Six roots passed
  independent 4,800-tick replay; `adjust_tax_up` delivered 800 ticks and
  passed native replay and audit at tick 162,400.
- [x] Continue D325 as D326 with recent history omitted. Six roots passed
  independent 4,800-tick replay; `adjust_tax_up` delivered 800 ticks and
  passed native replay and audit at tick 163,200.
- [x] Continue D326 as D327 with recent history omitted. Seven roots passed
  independent 4,800-tick replay; `send_modest_gift` delivered 800 ticks and
  passed native replay and audit at tick 164,000.
- [x] Continue D327 as D328 with recent history omitted. Six roots passed
  independent 4,800-tick replay; `adjust_tax_up` delivered 800 ticks and
  passed native replay and audit at tick 164,800.
- [x] Continue D328 as D329 with recent history omitted. Six roots passed
  independent 4,800-tick replay; `adjust_tax_up` delivered 800 ticks and
  passed native replay and audit at tick 165,600.
- [x] Continue D329 as D330 with recent history omitted. Seven roots forecast
  campaign defeat at tick 166,183; the schema-valid `send_modest_gift` choice
  reached that terminal in 583 ticks and native replay verified the defeat.
- [x] Rebranch from audited D291 as D331 with recent history retained and
  `rotate_half` presentation order. Eight roots passed independent 4,800-tick
  replay; `adjust_tax_up` delivered 800 ticks and passed native replay and
  audit. The paired native-order D310 selected `landscape_district_3`.
- [x] Continue D331 as D332 with history retained and `rotate_half` order.
  Eight roots passed independent 4,800-tick replay; the schema-valid response
  selected `adjust_tax_up` again, and 800 ticks passed native replay and audit
  to tick 159,200. Treasury fell to -4,290; savings rose to 139; victory is
  false.
- [x] Continue D332 as D333 with history retained and `rotate_half` order.
  Eight roots passed independent 4,800-tick replay; `adjust_tax_up` was chosen
  for a third consecutive decision, and 800 ticks passed native replay and
  audit to tick 160,000. Health rose to 84 while treasury fell to -4,361 and
  covered population fell to 307; victory is false.
- [x] Continue D333 as D334 with history retained and `rotate_half` order.
  Eight roots passed independent 4,800-tick replay; `adjust_tax_up` was chosen
  for a fourth consecutive decision, and 800 ticks passed native replay and
  audit to tick 160,800. Health rose to 86, treasury fell to -4,431, and
  covered population rose to 315; victory is false. The first attempt stopped
  before a model call because the preceding Ollama model was still resident;
  the retry succeeded after it unloaded.
- [x] Continue D334 as D335 with history retained and `rotate_half` order.
  Eight roots passed independent 4,800-tick replay; `adjust_tax_up` was chosen
  for a fifth consecutive decision, and 800 ticks passed native replay and
  audit to tick 161,600. Health rose to 88, treasury fell to -4,509, and
  covered population fell sharply to 187; victory is false.
- [x] Continue D335 as D336 with native candidate order and the same gates.
  Eight roots independently forecast defeat at tick 166,183. The schema-valid
  response changed from `adjust_tax_up` under `rotate_half` to
  `landscape_district_3`; 800 ticks passed native replay and audit to 162,400.
  Health rose to 90, coverage recovered to 283, and treasury fell to -4,633.
  The delivery did not reach the forecast terminal; victory is false.
- [x] Continue D336 as D337 with native order. All eight roots again
  independently forecast defeat at tick 166,183; `adjust_tax_down` delivered
  800 ticks, passed native replay and audit, and reached tick 163,200. Health
  rose to 92 and coverage reached 329 while treasury fell to -4,703. Victory
  is false.
- [x] Continue D337 as D338 with native order. All eight roots again
  independently forecast defeat at tick 166,183; `adjust_tax_down` was chosen
  again, and 800 ticks passed native replay and audit to 164,000. Health rose
  to 94 while coverage fell to 307 and treasury to -4,778. Victory is false.
- [x] Continue D338 as D339 with native order. All eight roots again
  independently forecast defeat at tick 166,183; `adjust_tax_down` was chosen
  again, and 800 ticks passed native replay and audit to 164,800. Health held
  at 94, coverage fell to 283, and treasury fell to -4,855. Victory is false.
- [x] Continue D339 as D340 with native order. All eight roots independently
  forecast defeat at tick 166,183; `adjust_tax_down` was selected again and
  800 ticks passed native replay and audit to 165,600. Population fell to 322,
  health rose to 96, coverage fell to 216, and treasury to -4,937. Victory is
  false.
- [x] Continue D340 as D341 with native order. All nine roots independently
  forecast defeat in 583 ticks; `adjust_tax_down` reached the terminal at
  166,183. Native replay reproduced the defeat, but the runner marked the
  interval as an error because it ended before 800 ticks, so no completed
  delivery or successful successor audit is claimed.
- [x] Rebranch from audited D291 at tick 157,600 with recent history retained
  and `rotate_one` presentation order. Keep the full forecast, schema,
  independent replay, and audit gates; compare its choice and horizon with
  D310, D331, and D336-D341. D342 selected `adjust_tax_up`, matching D331's
  `rotate_half` choice; D310's native order selected landscaping. All eight
  roots passed full-horizon replay, and D342 passed native replay and audit.
- [x] Continue D342 as D343 with `rotate_one`. Eight roots passed full-horizon
  replay; `adjust_tax_up` delivered 800 ticks and passed native replay and
  audit to 159,200. The final state exactly matched parallel D332 from D331
  under `rotate_half`.
- [x] Continue D343 as D344 under `rotate_one`. Eight roots passed full-horizon
  replay; `adjust_tax_up` delivered 800 ticks and passed native replay and
  audit to 160,000. Its endpoint exactly matched D333. The D331-D333 and
  D342-D344 branches now agree in three consecutive choices and states across
  `rotate_half` and `rotate_one`.
- [x] Continue D344 as D345 under `rotate_one`. Eight roots passed full-horizon
  replay; `wait` delivered 800 ticks and passed native replay and audit to
  160,800. Against D334's tax increase from the same base, wait ended with a
  10% tax rate and treasury one denarius lower; the other reported metrics
  matched.
- [x] Continue D345 as D346 under `rotate_one`. Eight roots passed full-horizon
  replay; `adjust_tax_up` delivered 800 ticks and passed native replay and
  audit to 161,600. The endpoint matches D335 under `rotate_half`, except for
  treasury being one denarius lower from D345's paired wait choice.
- [x] Continue D346 as D347 under `rotate_one`. Eight roots forecast the same
  tick-166,183 loss; `adjust_tax_up` delivered 800 ticks and passed native
  replay and audit to 162,400. Against D336's near-matched native-order
  landscape choice, population, health, and coverage matched while treasury
  finished 48 denarii higher under the rotate-one tax choice.
- [x] Continue D347 as D348 under `rotate_one`. Eight roots forecast the same
  tick-166,183 loss; `adjust_tax_up` delivered 800 ticks and passed native
  replay and audit to 163,200. Population rose to 329, coverage to 329, and
  health to 92 while treasury fell to -4,651. Victory remains false.
- [x] Continue D348 as D349 under `rotate_one`. Eight roots forecast the
  tick-166,183 loss; `adjust_tax_up` delivered 800 ticks and passed native
  replay and audit to 164,000. Population stayed at 329 and health rose to 94,
  while coverage fell to 307 and treasury to -4,719. Victory remains false.
- [x] Attempt D350 from D349 with recent history and `rotate_one`. Eight
  roots forecast the tick-166,183 loss, but the model call timed out at 170
  seconds with zero responses and no delivered ticks. Native replay verified
  the unchanged endpoint; the standard audit declined certification.
- [x] Repeat from D349 as D351 with recent-history text omitted. Eight roots
  forecast the same loss; `send_generous_gift` delivered 800 ticks and passed
  native replay and audit to 164,800. Population stayed at 329 and health at
  94; coverage fell to 283, treasury to -4,787, savings to 99, and favor rose
  to 5. This comparison shows the shorter prompt completed where D350 timed
  out, without establishing a general improvement.
- [x] Continue D351 as D352 with recent history retained. Eight roots forecast
  the tick-166,183 loss; `send_generous_gift` delivered 800 ticks and passed
  native replay and audit to 165,600. Population fell to 322 and coverage to
  216 while health rose to 96, treasury fell to -4,863, savings to 33, and
  favor rose to 8. The recent-history request completed in 15 seconds, so the
  D350 timeout does not support a prompt-length explanation.
- [x] Continue D352 as D353 with recent history retained. Seven legal roots
  forecast defeat in 583 ticks; the schema-valid `send_modest_gift` response
  reached that native defeat at tick 166,183. Native replay verified the
  terminal trace. The runner marked the early terminal as an interval error,
  so the standard successor audit declined to certify an 800-tick delivery.
- [x] Rebranch from D253 at tick 153,600 as D354 with `rotate_half`. Eight
  roots passed the 4,800-tick forecast replay; `adjust_tax_up` delivered 800
  ticks and passed native replay and audit to 154,400. Compared with D254's
  `wait` choice from the same base, D354 ended with the same population,
  health, and coverage, and treasury one denarius higher.
- [x] Continue D354 as D355 with recent history retained and `rotate_half`.
  Eight roots passed forecast replay; `adjust_tax_up` delivered 800 ticks and
  passed native replay and audit to 155,200. Population stayed at 344, health
  rose to 72, and coverage to 327; treasury reached -3,913. Against D255's
  `wait` branch from a one-denarius-nearby base, the endpoints match in those
  population and service metrics and differ by four treasury denarii.
- [x] Continue D355 as D356 with recent history retained and `rotate_half`.
  Eight roots passed forecast replay; `adjust_tax_up` delivered 800 ticks and
  passed native replay and audit to 156,000. Population stayed at 344, health
  rose to 74, and coverage to 344 while treasury fell to -3,989. Victory
  remains false.
- [x] Continue D356 as D357 with recent history retained and `rotate_half`.
  Eight roots passed forecast replay; `adjust_tax_up` delivered 800 ticks and
  passed native replay and audit to 156,800. Population fell to 339, health
  rose to 76, coverage fell to 329, and treasury to -4,065 while savings rose
  to 115. Victory remains false.
- [x] Continue D357 as D358 with recent history retained and `rotate_half`.
  Eight roots passed forecast replay; `adjust_tax_up` delivered 800 ticks and
  passed native replay and audit to 157,600. Population fell to 334, health
  rose to 78, coverage fell to 194, treasury to -4,142, and savings rose to
  123. D258 had the same population, health, and coverage, with treasury
  -4,164 after a different action sequence.
- [x] Continue D358 as D359 with recent history retained and `rotate_half`.
  Eight roots passed forecast replay; `adjust_tax_up` delivered 800 ticks and
  passed native replay and audit to 158,400. Population fell to 327, health
  rose to 80, coverage rose to 283, treasury fell to -4,218, and savings rose
  to 131. Victory remains false.
- [x] Continue D359 as D360 with recent history retained and `rotate_half`.
  Eight roots passed forecast replay; `adjust_tax_up` delivered 800 ticks and
  passed native replay and audit to 159,200. Population held at 327, health
  rose to 82, coverage rose to 322, treasury fell to -4,290, and savings rose
  to 139. Victory remains false.
- [x] Continue D360 as D361 with recent history retained and `rotate_half`.
  Eight roots passed forecast replay; `adjust_tax_up` delivered 800 ticks and
  passed native replay and audit to 160,000. Population held at 327, health
  rose to 84, coverage fell to 307, treasury to -4,361, and savings to 147.
  Victory remains false.
- [x] Continue D361 as D362 with recent history retained and `rotate_half`.
  Eight roots passed forecast replay; `adjust_tax_up` delivered 800 ticks and
  passed native replay and audit to 160,800. Population held at 327, health
  rose to 86, coverage rose to 315, treasury to -4,431, savings to 155, and
  yearly collections to 89. Victory remains false.
- [x] Continue D362 as D363 with recent history retained and `rotate_half`.
  Eight roots passed forecast replay; `adjust_tax_up` delivered 800 ticks and
  passed native replay and audit to 161,600. Population held at 327, health
  rose to 88, coverage fell to 187, treasury to -4,509, savings to 163, and
  yearly collections to 99. Victory remains false.
- [x] Continue D363 as D364 with recent history retained and `rotate_half`.
  Eight roots passed forecast replay; the audited `adjust_tax_up` response
  delivered 800 ticks and passed native replay and audit to 162,400. Population
  held at 327, health rose to 90, coverage rose to 283, treasury fell to
  -4,583, savings rose to 171, and farm workers fell to 0. Victory remains
  false. The raw actual receipt has a null selection field; audit independently
  verifies the selected root and model evidence.
- [x] Continue D364 as D365 with recent history retained and `rotate_half`.
  Eight roots passed forecast replay; the audited `adjust_tax_up` response
  delivered 800 ticks and passed native replay and audit to 163,200. Population
  rose to 329, health to 92, coverage to 329, treasury fell to -4,648, savings
  rose to 179, yearly collections read 0, and farm workers returned to 10.
  Victory remains false.
- [x] Continue D365 as D366 with recent history retained and `rotate_half`.
  Eight roots passed forecast replay; the audited `adjust_tax_up` response
  delivered 800 ticks and passed native replay and audit to 164,000. Population
  held at 329, health rose to 94, coverage fell to 307, treasury fell to
  -4,715, savings rose to 187, and farm workers held at 10. Victory remains
  false.
- [x] Continue D366 as D367 with recent history retained and `rotate_half`.
  Eight roots passed forecast replay; the audited `adjust_tax_up` response
  delivered 800 ticks and passed native replay and audit to 164,800. Population
  held at 329, health at 94, coverage fell to 283, treasury to -4,780, savings
  rose to 195, collections were 45, and farm workers returned to 0. Victory
  remains false. The raw actual receipt has a null selection field; audit
  independently verifies the selected root and model evidence.
- [x] Continue D367 as D368 with recent history retained and `rotate_half`.
  Eight roots passed forecast replay; the audited `adjust_tax_up` response
  delivered 800 ticks and passed native replay and audit to 165,600. Population
  fell to 322, health rose to 96, coverage to 216, treasury to -4,853, savings
  rose to 203, collections were 61, and farm workers stayed at 0. Victory
  remains false. The raw actual receipt has a null selection field; audit
  independently verifies the selected root and model evidence.
- [x] Continue D368 as D369 with recent history retained and `rotate_half`.
  All nine roots replayed terminal defeat at tick 166,183, 583 ticks after the
  base; rollback checks passed. The model returned a response, but native
  delivery ended before a policy decision executed. Independent native replay
  verified the terminal trace; the standard audit correctly declined to
  certify an 800-tick delivery. Victory remains false.
- [x] Rebranch from audited D365 and compare native presentation order (D370)
  with `rotate_half` (D366). Both passed eight-root forecast replay, native
  replay, and audit. Native order chose `landscape_district_3`; rotated order
  chose `adjust_tax_up`. At tick 164,000, population 329, health 94, coverage
  307, and savings 187 match; treasury differs by 50 denarii. This is a
  one-state presentation contrast, not selection stability or policy evidence.
- [x] Continue D370 as D371 under native order. Eight roots passed forecast
  replay; `landscape_district_3` delivered 800 ticks and passed native replay
  and audit to 164,800. Population held at 329, health at 94, coverage fell
  to 283, treasury to -4,882, savings rose to 195, collections were 41, and
  farm workers fell to 0. This is a second landscape choice, not evidence of
  stability or policy improvement.
- [x] Continue D371 as D372 under native order. Eight roots passed forecast
  replay; `adjust_tax_down` delivered 800 ticks and passed native replay and
  audit to 165,600. Population fell to 322, health rose to 96, coverage to 216,
  treasury to -4,959, savings rose to 203, collections were 53, and farm
  workers remained at 0. The selector changed after two landscape choices;
  no stability or action-causality claim follows.
- [x] Continue D372 as D373 under native order. All eight roots replayed
  terminal defeat at tick 166,183, 583 ticks after the base; rollback checks
  passed. The model returned a response but no policy decision executed.
  Independent native replay verified the terminal trace; the standard audit
  declined to certify an 800-tick delivery. Victory remains false.
- [x] Rebranch from D370 at tick 164,000 with `rotate_half` (D374). Eight roots
  passed forecast replay; `landscape_district_3` delivered 800 ticks and passed
  native replay and audit to 164,800. D371's native-order run from the same
  base selected the same root and reproduced the same state. This pair did not
  repeat D365's choice difference; no general order conclusion follows.
- [x] Continue D374 as D375 with `rotate_half`. Eight roots passed forecast
  replay: landscape predicted bankruptcy at 165,442 after 642 ticks; the other
  seven predicted defeat at 166,183 after 1,383 ticks. The model selected
  landscape; native replay and audit verified the forecast-matched bankruptcy,
  but the early terminal prevented an 800-tick delivery. Every root from this
  checkpoint terminates.
- [x] Rebranch from audited D365 with `rotate_one` (D376). Eight roots passed
  forecast replay; `adjust_tax_up` delivered 800 ticks and passed native replay
  and audit to 164,000. It matches D366 under `rotate_half` exactly on the
  selected root and reported endpoint, while native order D370 selected
  `landscape_district_3`. This three-way comparison is one-state evidence only.
- [x] Continue D376 as D377 with `rotate_one`. Eight roots passed forecast
  replay; `adjust_tax_up` delivered 800 ticks and passed native replay and audit
  to 164,800. The endpoint exactly matches D367's second tax-up under
  `rotate_half`; both rotated orders selected tax-up twice from D365.
- [x] Continue D377 as D378 with `rotate_one`. Eight roots passed forecast
  replay; `wait` delivered 800 ticks and passed native replay and audit to
  165,600. Compared with D368's `adjust_tax_up` from the same base, reported
  endpoints match except for one denarius of treasury and yearly collections.
  This is one matched pair, not general action-equivalence evidence.
- [x] Continue D378 as D379 with `rotate_one`. All nine roots replayed
  terminal defeat at tick 166,183, 583 ticks after the base; rollback checks
  passed. The model returned a response but no policy decision executed.
  Independent native replay verified the terminal trace; the standard audit
  declined delivery certification. The D365 branch reached a predicted
  terminal under all three tested presentation orders.
- [x] Rebranch from audited D253 at tick 153,600 with native order (D380).
  Eight roots passed forecast replay; `landscape_district_3` delivered 800
  ticks and passed native replay and audit to 154,400. Together with D254
  (`rotate_one`, `wait`) and D354 (`rotate_half`, `adjust_tax_up`), this gives
  three different choices from the same base. All endpoints have population
  344, health 70, and coverage 197; treasury ranges from -3,835 to -3,885.
- [x] Continue D380 as D381 under native order. Eight roots passed forecast
  replay; `adjust_tax_down` delivered 800 ticks and passed native replay and
  audit to 155,200. Population held at 344, health rose to 72, coverage rose
  from 197 to 327, treasury fell to -3,968, savings rose to 99, collections
  were 2, and farm workers held at 10. The coverage change is not causal
  evidence by itself.
- [x] Continue D381 as D382 under native order. Eight roots passed forecast
  replay; `adjust_tax_down` delivered 800 ticks and passed native replay and
  audit to 156,000. Population held at 344, health rose to 74, coverage rose
  to 344, treasury fell to -4,053, savings rose to 107, collections were 2,
  and farm workers held at 10. Victory remains false.
- [x] Continue D382 as D383 under native order. Seven roots passed forecast
  replay; `send_generous_gift` delivered 800 ticks and passed native replay and
  audit to 156,800. Favor rose to 5 while savings fell from 107 to 39;
  population fell to 339 and coverage to 329. Victory remains false.
- [x] Continue D383 as D384 under native order. Six roots passed forecast
  replay; `send_modest_gift` delivered 800 ticks and passed native replay and
  audit to 157,600. Favor rose to 6 while savings fell to 23; coverage fell
  to 194 and population to 334. Victory remains false.
- [x] Continue D384 as D385 under native order. Six roots passed forecast
  replay; `send_modest_gift` delivered 800 ticks and passed native replay and
  audit to 158,400. Favor held at 6; savings fell to 9, health rose to 80,
  and coverage rebounded to 283. Victory remains false.
- [x] Continue D385 as D386 under native order. Five roots passed forecast
  replay; `landscape_district_3` delivered 800 ticks and passed native replay
  and audit to 159,200. Health rose to 82, coverage to 322, and savings to
  17; population held at 327. Victory remains false.
- [x] Continue D386 as D387 under native order. Five roots passed forecast
  replay; `landscape_district_3` delivered 800 ticks and passed native replay
  and audit to 160,000. Health rose to 84, savings to 25, coverage fell to
  307, and population held at 327. Victory remains false.
- [x] Continue D387 as D388 under native order. Six roots passed forecast
  replay; `adjust_tax_up` delivered 800 ticks and passed native replay and
  audit to 160,800. Health rose to 86, coverage to 315, savings to 33, and
  yearly collections to 3; population held at 327. Victory remains false.
- [x] Continue D388 as D389 under native order. Seven roots passed forecast
  replay; `adjust_tax_up` delivered 800 ticks and passed native replay and
  audit to 161,600. Health rose to 88 and savings to 41, while coverage
  fell sharply to 187. Victory remains false.
- [x] Continue D389 as D390 under native order. Seven roots passed forecast
  replay; `adjust_tax_up` delivered 800 ticks and passed native replay and
  audit to 162,400. Coverage rebounded to 283, health rose to 90, and
  collections to 7; farm workers fell to 0. Victory remains false.
- [x] Continue D390 as D391 under native order. Seven roots passed forecast
  replay; `adjust_tax_up` delivered 800 ticks and passed native replay and
  audit to 163,200. Health rose to 92, coverage to 329, and savings to 57,
  while favor and collections fell to 0. Victory remains false.
- [x] Continue D391 as D392 under native order. Seven roots forecast bankruptcy
  after 642 ticks; native replay and audit verified the terminal, with zero
  completed decisions. The model response selected `adjust_tax_up`, but no
  action executed before bankruptcy. Do not count this as an 800 tick delivery.
- [x] Rebranch from D390 with `rotate_half` order for D394. Seven roots passed
  forecast replay; `adjust_tax_up` delivered 800 ticks and exactly matched
  D391 native order. Across three D390 orders, `rotate_one` alone changed
  candidate selection, with treasury 14 denarii lower.
- [x] Rebranch from D389 with `rotate_half` order for D395. Seven roots passed
  forecast replay; `adjust_tax_up` delivered 800 ticks and exactly matched
  D390 native order from the same base at tick 162,400.
- [x] Rebranch from D389 with `rotate_one` order for D396. Seven roots passed
  forecast replay; `landscape_district_3` delivered 800 ticks to 162,400 and
  passed native replay and audit. Across D390, D395, and D396 from the same
  base, `rotate_one` alone changed selection and lowered collections by 1.
- [x] Continue D396 as D397 under native order. Six roots passed forecast
  replay; `send_modest_gift` delivered 800 ticks and passed native replay and
  audit to 163,200. Population, health, and coverage held; savings fell to 31.
- [x] Rebranch from D388 with `rotate_decision` order for D398. Seven roots
  passed forecast replay; `adjust_tax_down` delivered 800 ticks and passed
  native replay and audit to 161,600. From the same base, native D389 chose
  `adjust_tax_up`; endpoints matched except treasury and collections by 1.
- [x] Continue D398 as D399 under native order. Six roots passed forecast
  replay; `send_modest_gift` delivered 800 ticks and passed native replay and
  audit to 162,400. Savings fell to 24 and yearly collections stayed at 3.
- [x] Continue D399 as D400 under native order. Six roots passed forecast
  replay; the second `send_modest_gift` delivered 800 ticks and passed native
  replay and audit to 163,200. Coverage rose to 329; savings fell to 9.
- [x] Check D400 as D401. Five roots forecast bankruptcy after 642 ticks;
  native replay and audit verified bankruptcy with zero completed decisions.
  The response selected `adjust_tax_up`, but no action completed.
- [x] Rebranch from D388 with `rotate_half` order for D402. Seven roots passed
  forecast replay; `adjust_tax_up` delivered 800 ticks and exactly matched
  D389 native order from the same base at tick 161,600.
- [x] Rebranch from D388 with `rotate_one` order for D403. Seven roots passed
  forecast replay; `landscape_district_3` delivered 800 ticks to 161,600 and
  passed native replay and audit. Across four D388 orders, candidate choice
  varied while the measured endpoints remained close.
- [x] Continue D403 as D404 under native order. Six roots passed forecast
  replay; `adjust_tax_up` delivered 800 ticks and passed native replay and
  audit to 162,400. Health rose to 90, coverage to 283, and collections to 5;
  farm workers remained at 0.
- [x] Continue D404 as D405 under native order. Six roots passed forecast
  replay; `adjust_tax_up` delivered 800 ticks and passed native replay and
  audit to 163,200. Savings finished at 57, 48 above D400 at the same tick.
- [x] Check D405 as D406. Six roots forecast bankruptcy after 642 ticks;
  native replay and audit verified bankruptcy with zero completed decisions.
  The response selected `adjust_tax_up`, but no action completed.
- [x] Rebranch from D387 with `rotate_decision` order for D407. Six roots
  passed forecast replay; `landscape_district_3` delivered 800 ticks and
  passed native replay and audit to 160,800.
- [x] Continue D407 with native candidate order as D408. Five roots passed
  forecast replay; `adjust_tax_up` delivered 800 ticks and passed native replay
  and audit to 161,600. The endpoint matches D389 on health, coverage, savings,
  and collections, with 14 fewer denarii in treasury.
- [x] Continue D408 with native candidate order as D409. Six roots passed
  forecast replay; `adjust_tax_up` delivered 800 ticks and passed native replay
  and audit to 162,400. The endpoint nearly matches D404 at the same tick.
- [x] Continue D409 with native candidate order as D410. Six roots forecast
  bankruptcy after 1,442 ticks; `adjust_tax_up` delivered 800 ticks and passed
  native replay and audit to 163,200. Its endpoint matches D405 except for one
  denarius less in treasury.
- [x] Continue D410 as D411. Six roots forecast bankruptcy after 642 ticks;
  native replay and audit verified bankruptcy with zero completed decisions.
  The response selected `adjust_tax_up`; no action completed.
- [x] Rebranch from D408 with `rotate_half` as D412. Six roots passed forecast
  replay; `adjust_tax_up` delivered 800 ticks and passed native replay and audit
  to 162,400, exactly matching D409's endpoint.
- [x] Continue D412 as D413. Six roots forecast bankruptcy after 1,442 ticks;
  `adjust_tax_up` delivered 800 ticks and passed native replay and audit to
  163,200, exactly matching D410's endpoint.
- [x] Continue D413 as D414. Six roots forecast bankruptcy after 642 ticks;
  native replay and audit verified the same terminal state as D411 with zero
  completed decisions.
- [x] Rebranch from D408 with `rotate_one` as D415. Six roots passed forecast
  replay; `wait` delivered 800 ticks and passed native replay and audit to
  162,400. The endpoint has one less denarius and one fewer yearly collection
  than D409 and D412, which selected `adjust_tax_up`.
- [x] Continue D415 as D416. Six roots forecast bankruptcy after 1,442 ticks;
  `wait` delivered 800 ticks and passed native replay and audit to 163,200.
  Treasury finished four denarii below D410 with other listed values matching.
- [x] Continue D416 with native candidate order as D417. All six roots forecast
  bankruptcy after 642 ticks; the `wait` response did not complete a decision.
  Native replay and audit verified bankruptcy at tick 163,842 after 642 ticks.
- [x] Rebranch from D408 with `rotate_decision` as D418. Six roots passed
  forecast replay; `adjust_tax_up` delivered 800 ticks and passed native replay
  and audit to 162,400, exactly matching D409 and D412. Across four same-state
  presentations, `rotate_one` selected `wait` and slightly reduced treasury and
  yearly collections; the other three selected `adjust_tax_up`. This remains
  one-state order-sensitivity evidence.
- [x] Continue D418 with native candidate order as D419. All six roots forecast
  bankruptcy after 1,442 ticks; `adjust_tax_down` delivered 800 ticks and passed
  native replay and audit to 163,200. The endpoint matches D410/D413 except
  treasury is three denarii lower.
- [x] Continue D419 with native candidate order as D420. All six roots forecast
  bankruptcy after 642 ticks; `adjust_tax_up` did not complete a decision.
  Native replay and audit verified bankruptcy at tick 163,842 after 642 ticks.
- [x] Rebranch from D419 with `rotate_half` as D421. Six roots forecast
  bankruptcy after 642 ticks; `adjust_tax_down` did not complete a decision.
  Native replay and audit verified bankruptcy at tick 163,842. The result exactly
  matches D417's terminal state; D420's `adjust_tax_up` differed by three
  denarii and three yearly collections.
- [x] Rebranch from D419 with `rotate_one` as D422. Six roots forecast
  bankruptcy after 642 ticks; `adjust_tax_down` did not complete a decision.
  Native replay and audit verified bankruptcy at tick 163,842. Its terminal
  exactly matches D421's `rotate_half` branch. Native order D420 selected
  `adjust_tax_up`, differing by three denarii and three yearly collections.
- [x] Rebranch from D419 with `rotate_decision` as D423. Six roots forecast
  bankruptcy after 642 ticks; `adjust_tax_down` did not complete a decision.
  Native replay and audit verified bankruptcy at tick 163,842. Together with
  D421/D422, all three rotated orders select tax-down and match exactly; D420
  native order selects tax-up and differs by three denarii and three collections.
- [x] Repeat D419 with native candidate order as D424. Six roots forecast
  bankruptcy after 642 ticks; `adjust_tax_up` again did not complete a decision.
  Native replay and audit verified the exact D420 terminal state. This repeats
  the native-order choice and endpoint once; three rotated orders selected
  tax-down and matched each other.
- [x] Repeat D419 with `rotate_half` as D425. Six roots forecast bankruptcy
  after 642 ticks; `adjust_tax_down` did not complete a decision. Native replay
  and independent audit verified the exact D421-D423 terminal state. This is
  the third matching rotated-order result; D420 and D424 native-order runs
  selected `adjust_tax_up` and matched each other.
- [x] Repeat D419 with `rotate_one` as D426. Six roots forecast bankruptcy
  after 642 ticks; `adjust_tax_down` did not complete a decision. Native replay
  and independent audit verified the exact D421-D425 terminal state. This is
  the fourth matching rotated-order result; D420 and D424 native-order runs
  selected `adjust_tax_up` and matched each other.
- [x] Repeat D419 with `rotate_decision` as D427. Six roots forecast
  bankruptcy after 642 ticks; `adjust_tax_down` did not complete a decision.
  Native replay and independent audit verified the exact rotated-order terminal
  state. This repeats D423's choice and endpoint; all four rotated orders now
  select tax-down and match exactly, while D420/D424 native order selected
  tax-up and matched each other.
- [x] Repeat D419 with native candidate order as D428. Six roots forecast
  bankruptcy after 642 ticks; `adjust_tax_down` did not complete a decision.
  Native replay and independent audit passed. Unlike D420/D424 native-order
  runs, D428 selected tax-down and matched rotated-order endpoints. Same-order
  choices now differ, so the initial presentation contrast is not repeat-stable.
- [x] Repeat D419 with native candidate order as D429. Six roots forecast
  bankruptcy after 642 ticks; `adjust_tax_down` did not complete a decision.
  Native replay and independent audit passed. D428/D429 selected tax-down and
  match exactly; D420/D424 native-order calls selected tax-up and also match.
  The four calls form two distinct repeat pairs; the source of the split is unknown.
- [x] Repeat D419 with `rotate_half` as D430. Six roots forecast bankruptcy
  after 642 ticks; `adjust_tax_down` did not complete a decision. Native replay
  and independent audit passed. D421/D425/D430 now repeat the same choice under
  `rotate_half`; all seven rotated presentations select tax-down and match.
- [x] Repeat D419 with `rotate_one` as D431. Six roots forecast bankruptcy
  after 642 ticks; `adjust_tax_down` did not complete a decision. Native replay
  and independent audit passed. D422/D426/D431 now repeat the same `rotate_one`
  choice and endpoint; all eight rotated presentations select tax-down and match.
- [x] Repeat D419 with `rotate_decision` as D432. Six roots forecast
  bankruptcy after 642 ticks; `adjust_tax_down` did not complete a decision.
  Native replay and independent audit passed. D423/D427/D432 now repeat the
  same `rotate_decision` choice and endpoint; all nine rotated presentations
  select tax-down and match.
- [x] Repeat D419 with native candidate order as D433. Six roots forecast
  bankruptcy after 642 ticks; `adjust_tax_down` did not complete a decision.
  Native replay and independent audit passed. Native order now has two tax-up
  and three tax-down results; each choice group matches internally. All nine
  rotated-order results select tax-down and match exactly.
- [x] Repeat D419 with native candidate order as D434. Six roots forecast
  bankruptcy after 642 ticks; `adjust_tax_down` did not complete a decision.
  Native replay and independent audit passed. Native order now has two tax-up
  and four tax-down results; the tax-down endpoints match. All ten rotated
  results select tax-down and match exactly.
- [x] Repeat D419 with `rotate_one` as D435. Six roots forecast bankruptcy
  after 642 ticks; `adjust_tax_down` did not complete a decision. Native replay
  and independent audit passed. This is the third matching `rotate_one` result;
  all eleven rotated-order calls select tax-down and match exactly.
- [x] Repeat D419 with `rotate_half` as D436. Six roots forecast bankruptcy
  after 642 ticks; `adjust_tax_down` did not complete a decision. Native replay
  and independent audit passed. This is the fourth matching `rotate_half`
  result; all twelve rotated-order calls select tax-down and match exactly.
- [x] Repeat D419 with `rotate_decision` as D437. Six roots forecast
  bankruptcy after 642 ticks; `adjust_tax_down` did not complete a decision.
  Native replay and independent audit passed. This is the third matching
  `rotate_decision` result; all thirteen rotated-order calls select tax-down.
- [ ] Repeat D419 with native candidate order as D438 under the same forecast,
  legality, source and native terminal-audit gates.

## Campaign Completion And Optimization

- [ ] Demonstrate sustained food delivery, useful service coverage, housing
  evolution, staffing, and solvent finances under native rules.
- [ ] Demonstrate all native Tarraco win conditions over the required annual
  updates; short population-growth prefixes are not sufficient.
- [ ] Once reliable wins exist, compare native time-to-victory across repeated
  runs with documented seeds/settings, costs, failures, and inference time.
- [ ] Extend to additional peaceful missions only when the first mission's
  validity and performance are established. Combat remains out of scope.

## Artifacts And Review

- [ ] Continue creating real native saves, six diagnostics and review notes
  for every actual campaign run, using the established directory convention.
- [ ] Render at least one final native save through graphical Julius with
  the real game assets, and retain `final.png` for manual review.
- [ ] Establish a repeatable real-asset screenshot workflow if practical;
  keep manual/pending status explicit until it actually works.
- [ ] Update this checklist and the results summary at each checkpoint,
  linking new evidence and preserving historical failed experiments.

## Constraints To Preserve

No population caps, modified victory rules, human-prescribed build order,
combat, fabricated evidence, or unvalidated future actions. Do not commit
original game assets, generated runs, environments, or trained models.
Preserve unrelated staged work. The previous DLL security block was resolved
by the user; it is not a current blocker and no security-policy changes are
part of this work.
