# Campaign Planner Results

Updated: 2026-12-26. Furthest verified forecast terminal tick: 166,183 (campaign defeat predicted by D281-D284 roots and D336-D341, D347-D353 roots, observed on D309, D330, D341, and D353); latest observed terminal: D424 bankruptcy at tick 163,842, forecast-matched and independently reproduced by native replay and audit. Latest completed successor delivery: D419 at tick 163,200 on the D418 continuation; its endpoint matches D410/D413 on listed outcomes except treasury is three denarii lower. D418 rebranches from D408 and matches the D409 endpoint at tick 162,400; D416 remains the furthest delivery on the D415 continuation; D405 remains the furthest continuation along the D253 branch. D319 bankruptcy at tick 165,442 is also forecast-matched. The standard successor audit declined to certify D353 as a completed delivery because the runner marked the forecast-matched early terminal as an interval error. D236 separately replayed an actual defeat at tick 165,133 from D235. D199-D202 are audited bankruptcy branches from the D198/D206 endpoint.
Enum-free mechanism protocol: `a4b6d236`;
Temperature-profile protocol: `b5100ee5`;
Row/enum diagnostic protocol: `36251323`;
Compact-menu protocol: `da32101e`;
Candidate-only protocol: `b537c37c`; bounded continuation: `e5ff0023`;
Receding-pilot protocol: `e298e441`;
Complete-root selection protocol: `ca6926ba`;
Channel-diagnostic source: `4f9682f1`;
Thinking-check source: `747ae57e`; frozen-order source: `56519054`;
compound-model source: `03089798`;
native-preview foundation: `3ce633ac`;
earlier single-macro model checkpoint: `936cc933`.

## Objective And Current Approach

Find fast native wins in peaceful campaign missions, starting with Tarraco
(campaign rank 3, zero-based), without changing game rules, capping population,
or prescribing a human-selected winning build order.

The current experiment uses a local LLM to choose among legal macro actions.
Deterministic code constructs and validates those actions, simulates native
forecasts, executes accepted choices, and records results. It is not a trained
DNN reinforcement-learning policy. The model is
`qwen3:4b-instruct-2507-q4_K_M`, served locally through Ollama.

**No campaign win or demonstrated fast-win strategy has been achieved.**

The D170 rebranch then reached a verified terminal defeat at tick 165,133 during D236. Population was 260, culture 15, favor 0, health 77, treasury -4,860, stocks 0, food access 22, and coverage 152. The successor wrapper reported an error because native delivery stopped at the terminal event before its planned 800-tick horizon; the saved native replay nevertheless verified the trace, final state, six diagnostics, and maps. No campaign win was achieved. The longest audited nonterminal endpoint remains D206 at tick 164,800: population 329, culture
15, prosperity 0, favor 0, health 94, treasury -4,928, food stocks 0, food
access 22, and fountain access 0. It matches D198; all five legal-root futures
from that state terminate within 1,383 ticks. The D170 rebranch reached tick 164,800 at D235 with population 300, culture 15,
health 77, treasury -4,860, food stocks 0, food access 22, and coverage 167.
Farm staffing collapsed from 10 to 0, population fell by 27, and coverage by
150; this is within about 70 denarii of the audited D198 bankruptcy state.
See [remaining work](PLANNER_TODO.md) for the next checkpoint.

## Current Experiments: Grounded Comparisons And Native JSON

The frozen-input studies below used the then-current tick-16,800 city
(population 114, fed residents 57, farm workers 10 and treasury 6,263); those
probes made no policy actions. The later native campaign continuation is
recorded at the end of this document.

A smaller two-root ToolOutput canary required the model to quote a differing
native field at a declared horizon. Qwen's first answer quoted population
correctly; its second swapped the two rows' values and was rejected. The cohort
stopped after two requests/responses, leaving stability unassessed:
`runs/planner-input-probes/2026-11-29/20261129T101047.634029Z_grounded-pair_e80cfda8/`.

An independently specified Phi-4-mini profile used the same facts and contract.
Its first response exhausted the 256-token cap with prose and no tool call;
it stopped after one request/response, without salvage. Source, native facts,
model identity and observed resource placement independently verify this failed
output gate:
`runs/planner-input-probes/2026-11-29/20261129T102232.216288Z_phi-grounded-pair_dc8655d0/`.
The installed model is `phi4-mini:3.8b-q4_K_M`, digest
`78fad5d182a7c33065e153a5f8ba210754207ba9d91973f57dffa7f487363753`.
Its tool support and size are documented by [Ollama](https://ollama.com/library/phi4-mini);
those capabilities do not establish reliable answers on this task.

The next separately committed canary uses Pydantic AI NativeOutput and quotes
keyed by candidate ID. The actual outgoing schema is checked completely, and
the host still rejects incorrect facts, malformed values and duplicate IDs.
Qwen and Phi are separate bounded cohorts, each stopping on its first failure.
Qwen passed all six calls: every quote was native-exact, both row orders agreed
and exact request repeats chose the same candidates. Independent model, source,
wire and resource auditing passes:
`runs/planner-input-probes/2026-11-29/20261129T105321.680056Z_native-keyed-qwen_01ddc4bb/`.
Phi's first reply was complete schema-valid JSON, but quoted wait's market-food
units as 628 instead of the native 728; it stopped after one request/response:
`runs/planner-input-probes/2026-11-29/20261129T105704.112828Z_native-keyed-phi_27aec44d/`.
Its factual gate failed and stability remains unassessed. Qwen's component pass
permits later full-domain work and never authorizes a native action directly. See the
[protocol](superpowers/plans/2026-11-29-native-keyed-comparison.md).

The next complete-menu study retained all 45 roots and 3,105 native values.
Its first reply was schema-valid and within context/deadline limits, but quoted
connect_farmland's 800-tick population as 114 instead of 138. It stopped after
one request/response, leaving selection stability unassessed:
`runs/planner-input-probes/2026-11-29/20261129T110444.738010Z_native-full-qwen_fd5477ec/`.
The separately specified follow-up asks for comparison coordinates; the host
supplies exact native quantities. It tests a different trust boundary, without
claiming the model understands numerical tradeoffs. See the
[host-resolved protocol](superpowers/plans/2026-11-29-host-resolved-comparisons.md).

That follow-up also stopped at its first reply: it selected food_stocks for
housing versus granary district 0 at 800 ticks, where both native values are
100. Its schema passed and its semantic comparison gate failed:
`runs/planner-input-probes/2026-11-29/20261129T111135.093964Z_native-coordinates-qwen_eb8a0a62/`.
The next [staged protocol](superpowers/plans/2026-11-29-staged-complete-selection.md)
returns to explicit absolute native values and correct keyed quotes in small
groups. A fixed hash bracket includes every legal root; only model choices
advance roots. It has row/repeat controls, no human score or prescribed sequence,
and does not establish independence from the bracket or provider enum order.

That staged study stopped at its first node after two correct native witnesses
selected different roots: actor colony district 2 with original rows, theater
district 1 with reversed rows. The third request and remaining bracket were
not run. Independent model/source/resource auditing verifies the disagreement:
`runs/planner-input-probes/2026-11-29/20261129T112338.597430Z_staged-menu_3d16bf65/`.
The next [native rollout protocol](superpowers/plans/2026-11-29-native-order-rollouts.md)
explicitly measures an order-sensitive stochastic policy in two isolated arms.
It makes no numerical or stability claim, keeps complete-domain strict action
schema/legality/binding/replay gates, and evaluates delivered native outcomes.
It does not reclassify any previous failed selector or reuse a failed reply.

## Native Win Budget And Capability Audit

The old 40,000-tick administrative limit cannot reach Tarraco's peace goal from
the frozen state. Peace is 2, the goal is 30, annual updates are 9,600 ticks apart,
and an annual gain is at most 5. Only three updates remain under that limit:
even an optimistic ceiling is 17. At least six further annual updates are
necessary, giving an optimistic earliest tick of 67,200; actual gains and
penalties can delay it. This is a lower bound, not a predicted victory.

A replay of the existing prefix under administrative max_ticks=200000 preserved
all 16,800 parsed primitive trace rows, full native base state, six diagnostics
and map hashes. No future policy ticks were executed:
`runs/tarraco/2026-11-29/20261129T103243.078437Z_native-higher-cap-prefix_f57da443/`.
Future whole-win protocols need this longer administrative budget while keeping
their separately declared decision and forecast bounds. Native victory rules
and engine defaults remain unchanged.

A further native proof regenerated the entire legal menu under that larger
limit: all 45 ordered roots, 270 complete checkpoint states and 216,000 parsed
counterfactual primitive records matched the original forecasts exactly. Full
base restoration, maps and six diagnostics passed. The original validator's
root-order comparison was strengthened after review, with an independent offline
supplement preserving both validator versions and immutable raw evidence:
`runs/tarraco/2026-11-29/20261129T111434.893529Z_long-cap-all-native-forecasts_a365cbf5/`
and `runs/long-cap-forecast-audit-20261129/audit.json`.
All 762 archived source hashes and the pinned DLL verify. This establishes
forecast invariance at one frozen state, not a long-horizon win or policy gain.

The source audit also distinguishes missing capabilities from proven blockers.
Pottery/trade are not established prerequisites for the current prosperity and
culture targets. Planner service anchors currently use only the first four
wells; coverage may need a generic extension. Neither observation establishes
that the current action vocabulary can win. See the
[native horizon proof](superpowers/plans/2026-11-29-native-win-horizon.md).

## Previous Mechanism: Enum-Free Validation Works, Selection Gates Still Fail

The provider-facing ToolOutput schema now has only a string candidate_id property
in the experimental mode, with exactly that required key and no extra properties.
The host retains the **same strict dynamic Literal domain of all 45 legal IDs**,
raw duplicate-key rejection, exact type/key checks and no retries. Every root,
forecast field, macro attribute and instruction remains in the frozen input.
The .7 sampling profile and all other serving limits stay fixed.

Actual SDK/Pydantic AI mocks prove all **45 legal IDs accepted and eight invalid
or unsafe cases rejected**, each after one synthetic request. They inspect the
emitted HTTP schema, unlike the earlier BaseModel-only feasibility check. Both
provider modes are separately validated; only the enum is removed. This changes
a provider constraint while retaining the host's accepted output set.

The subsequent six-call real study produces:

| Index | Provider enum | Rows | Legal selection |
|---|---|---|---|
| 0 | Present control | Original | `add_granary_district_2` |
| 1 | Absent | Original | `expand_housing` |
| 2 | Absent | Reversed | `add_granary_district_1` |
| 3 | Absent, exact repeat | Reversed | `add_granary_district_2` |
| 4 | Absent, exact repeat | Original | `expand_housing` |
| 5 | Present control | Reversed | `expand_housing` |

Both controls reproduce prior choices. The original-row enum-free repeat
reproduces, but the reversed-row repeat does **not**. Its request bytes are
identical, including seed and settings, with distinct dispatch metadata outside
the request. The four enum-free answers disagree, so both consistency and repeat
gates fail: **native_delivery_authorized=false**, selected_candidate=null.
No majority, preferred answer or response repair is substituted.

All **six requests/six responses** pass typed/raw schema, legal-domain, binding,
deadline and headroom checks. Enum-free prompt usage is **6933 tokens**, down
from **7218** for controls (285 fewer, 3.95%); all remain below unchanged 7808.
Completion counts are 27/23/27/27/23/23. Independent audit recovers all 3105 native
forecast values per table and full metadata, verifies internal host-domain order,
only the declared schema/row interventions, exact repeated request bytes, source
hashes, model identity and alias cleanup. Both control and enum-free requests
use the same temperature .7 and seed 20261122.

This is a failed selection-consistency experiment with verified evidence, not
a demonstrated benefit from omitting the enum. Smaller prompt size is part of
the intervention; the backend cause of the changed repeated answer is not
diagnosed. One state/seed and two row orders cannot establish general reliability
or a causal library effect. A fixed seed and identical requests do not establish
determinism in this observed run.

No native environment/action, actual save or new native replay is created; the
conditional 800-tick helper is never invoked. The actual city stays at 16800 ticks,
population 114, food coverage 57, farm workers 10 and treasury 6263. Counterfactual
six-month endpoints for the selected roots and wait are in the review artifact;
they are not delivered outcomes, a ranking or a prescribed sequence.

Real source/wire/evidence archive, independent audit and `review-mechanism.json`/CSV:
`runs/planner-input-probes/2026-11-29/20261129T090055.895558Z_enum-free_4b386c63/`.
SDK full-domain validation archive:
`runs/enum-free-sdk-validation/20261129T085833.822801Z/`.
Five focused tests, positive six-call/rejected-first-call mock audits and
temporary-environment pip check pass. Review's native source-coverage finding is
fixed by archiving/checking all 11 Gym package modules, then re-reviewed before
inference. No production code or dependency changes. See
[protocol and ledger](superpowers/plans/2026-11-29-enum-free-tooloutput.md).
The selector reliability gate remains open; neither lower temperature nor enum
removal has cleared it on these facts. Next work needs a different capability or
comparison mechanism, not promotion of a chosen answer from these failed gates.

## Previous Profile Comparison: Temperature Zero Does Not Restore Stability

A new bounded study changes the instruct model's sampling temperature from .7
to 0 on the same complete 45-root native facts, weights, seed, system text and
serving/output limits. Six temperature-zero calls cover the four row/enum
combinations plus exact AA/BB repeats. Fresh .7 AA and BB controls bracket them.
No model download, package installation or production-default change is made.

| Rows/enum | Previous .7 choice | Temperature 0 choice |
|---|---|---|
| AA | Granary, district 2 | Granary, district 2 |
| BB | Expand housing | Expand housing |
| AB | Actor colony, district 2 | Temple, district 2 |
| BA | Farm-worker housing, farm 17 | Farm-worker housing, farm 17 |

Both zero-temperature exact repeats reproduce. Both fresh .7 controls reproduce
their prior AA/BB choices. **All four zero-temperature cells still differ**;
the predeclared classification remains mixed_or_interaction. Changing decoding
temperature alters one crossed choice but does not clear presentation-consistency
on this state. The .7 crossed cells in the table are historical, not rerun here;
this is one state/seed with unrepeated crossed cells and temporal profile limits.
It does not establish general model determinism or prove a particular internal
reasoning mechanism. Timing is not a controlled profile comparison either.

All **eight requests/eight responses** pass exact typed/raw schema, root-domain,
host/request binding, deadline and headroom checks. Each uses **7218 prompt
tokens**, below unchanged 7808; completion counts are 27/27/23/26/27/23/27/23.
Independent audit checks 3105 native cells per table, full metadata and that only
temperature and the declared row/enum orders vary. Model identity, direct helper
hashes and alias cleanup pass. The result record is finished and its evidence
verified, while **gate_ready=false** and **native_delivery_authorized=false**.

The conditional 800-tick delivery is never attempted. No native environment,
new native save or replay is created for this study. The actual city remains
population 114, food coverage 57, farm workers 10 and treasury 6263 at 16800 ticks.
The prepared delivery helper is reviewed and its log-before-validation failure
path regression-tested; that is not a claim that actual delivery ran. A unique
choice, native policy improvement and a campaign win remain unestablished.

Local source/raw receipts/audit and `review-profile.json`/CSV:
`runs/planner-input-probes/2026-11-28/20261128T152244.203644Z_temperature_061655e2/`.
Five focused tests pass. Positive eight-call and rejected one-call mocks
independently audit; even a consistent positive mock cannot authorize native
delivery. Review's result-key and native-prefix logging findings are fixed and
re-reviewed before inference. Temporary environment pip check passes. See
[protocol and ledger](superpowers/plans/2026-11-28-temperature-profile.md).

### Offline Next-Mechanism Feasibility

A separate **offline-only** Pydantic check emits a string field without a
provider-facing enum while retaining strict dynamic Literal validation against
all 45 legal IDs in the host. All 45 IDs validate; seven invalid/missing/extra/type
or duplicate-key cases reject using the existing raw duplicate-key gate.
This preserves host acceptance requirements while removing the provider's ordered
enum list, leaving all candidates in the input. It changes a provider constraint
and therefore needs its own wire/behavior experiment; it does not establish
selection quality or prove Pydantic AI will transmit that schema unchanged.
No live model calls or native actions are made by this feasibility check.
Archive: `runs/enum-free-schema-spike/20261128T153140.722925Z/`.
The next useful checkpoint is an independently audited emitted-tool-schema test
followed by a separately bounded selection-mechanism comparison, not another
unchanged temperature or presentation-only probe.

## Previous Diagnostic: Both Forecast Rows And Tool Enum Affect Selection

The complete 45-root compact menu is frozen at the verified 16800-tick city.
A new six-call diagnostic varies forecast-row order independently of the legal
ID order in the Pydantic output tool's enum. A is original and B its exact
reversal. System text, facts, candidate names, model weights, serving settings,
seed and budgets stay fixed. No native environment is created or advanced.

| Forecast-row order | Original tool enum | Reversed tool enum |
|---|---|---|
| Original | `add_granary_district_2` | `add_actor_colony_district_2` |
| Reversed | `house_farm_workers_17` | `expand_housing` |

Actual sequence: AA, BB, AB, BA, BB, AA. **Both exact repeats reproduce** their
initial selections, with byte-identical request bodies and distinct dispatch
bindings. All four combinations select different roots. Holding rows fixed and
reversing only the enum changes the choice; holding the enum fixed and reversing
only rows also changes it. This observed pattern is **mixed/interaction**, not
purely row-aligned or enum-aligned. Merely fixing one of these orderings does not
establish robustness to the other on this matrix.

This tests one state, seed and two order levels; the crossed cells have no
repeats. It does not establish a general causal model, model reasoning, a
first/last-item rule, or that Pydantic AI itself causes the effect. Schema validity
and stable strategic selection remain separate questions.

All **six requests/six responses** pass strict typed/raw output, complete-domain,
binding, deadline and headroom checks. Each uses **7218 prompt tokens**, below
the unchanged 7808 allowance; completion counts are 27/23/27/27/23/27. Every call
finishes within 75 seconds of the 170-second deadline. Independent audit checks
all 3105 native forecast cells per request plus full macro metadata, exact enum
orders and equality of every non-order request field. Model identity and alias
cleanup pass. The archived host fingerprint matches the pinned prior run and is
explicitly frozen-source identity, not active native freshness.

The choices have different six-month native forecast tradeoffs:

| Root then idle, 4800 ticks | Population | Residents with food | Farm workers | Treasury | Culture |
|---|---:|---:|---:|---:|---:|
| Wait | 148 | 75 | 10 | 6126 | 0 |
| Granary, district 2 | 142 | 71 | 7 | 6022 | 0 |
| Actor colony, district 2 | 144 | 71 | 10 | 6076 | 0 |
| Farm-worker housing, farm 17 | 185 | 105 | 10 | 5902 | 0 |
| Expand housing | 186 | 73 | 10 | 5929 | 0 |

These previously independently replayed forecasts remain counterfactual. They
are not a weighted ranking or prescribed build order, and do not prove a winning
strategy or full dominance. No native action is authorized by this diagnostic;
the actual city remains population 114, food coverage 57, farm workers 10 and
treasury 6263 at 16800 ticks. No new save or native replay is claimed for this
no-action study. The existing replay remains the native-state evidence.

Local archive, raw requests/responses, frozen source, independent audit,
`review-matrix.json`/CSV and supplemental `source-host-audit.json`:
`runs/planner-input-probes/2026-11-27/20261127T174321.052918Z_row-enum_e8ed8f11/`.
Three construction/classification/preflight tests pass. Six-call and rejected
one-call mocked runs independently audit; source review findings are fixed and
re-reviewed before inference. Temporary environment `pip check` passes. No
production code or dependency changes. See
[protocol and verification ledger](superpowers/plans/2026-11-27-row-enum-isolation.md).
Next priority is a separately scoped selector-capability or mechanism comparison
on these same facts; more unchanged permutation probes would not demonstrate
strategic improvement. A stronger model is an option, not an established fix.

## Previous Pilot: Complete Menu Fits, Selection Changes With Presentation

A new lossless encoding restores headroom for the complete **45-root** successor
menu. Macro keys use a reversible legend; each forecast field stores three
absolute values, with null inheriting the corresponding wait value. Independent
decoding recovers the entire prior input and all 3105 native forecast values per
request, checked directly against the independently replayed branches. Every
root, macro attribute, goal, calendar and unavailable reason is retained.

The user prompt shrinks from 19636 to 15640 characters (20.4%). Actual prompt
usage falls from the previous encoding's **8126 to 7218 tokens** (11.2%), below
the unchanged **7808** allowance. All three new calls use 7218 prompt tokens and
pass strict typed/raw output, legal-domain, request/host binding, deadline and
headroom checks. Completion lengths are 27/23/27 tokens; no retries occur.

| Presentation | Valid selection |
|---|---|
| Original | `add_granary_district_2` |
| Reversed | `expand_housing` |
| Exact original repeat | `add_granary_district_2` |

The original request reproduces byte-for-byte, with a distinct dispatch binding.
Presentation changes the choice, while row and schema-enum order change together;
their effects are not isolated. The **agreement gate fails**: no majority vote,
fallback or actual action is allowed. The record is `finished` with
`selection_disagreement`, and independent audit reports **pilot_passed=false**.
All three calls are new; no prior rejected answer is reused.

The independently replayed six-month forecasts provide a useful review comparison:

| Root then idle, 4800 ticks | Population | Residents with food | Farm workers | Treasury | Culture |
|---|---:|---:|---:|---:|---:|
| Wait | 148 | 75 | 10 | 6126 | 0 |
| Selected granary | 142 | 71 | 7 | 6022 | 0 |
| Selected housing | 186 | 73 | 10 | 5929 | 0 |

These are counterfactual forecasts, not delivered outcomes. Granary has weaker
endpoints than wait on the displayed fields; this is not a full dominance proof
or an inference about the model's reasoning. Housing trades population growth
for lower treasury and slightly less food coverage. No weighted score, prescribed
sequence or root filtering is introduced.

The actual city remains at **16800 ticks, population 114, food coverage 57,
farm workers 10 and treasury 6263**. Independent full primitive replay and all six
diagnostics match; model identity is unchanged and the temporary alias is removed.
No repeated adaptive-control success or campaign win is established. Headroom is
verified for this state only. Selection reliability is the next checkpoint.

Local evidence:

- New pilot, raw receipts, frozen source, audit, actual save/six diagnostics and
  `progress-comparison.json`:
  `runs/tarraco/2026-11-27/20261127T122823.764332Z_compact-menu-pilot_c8346456/`.
- Full actual replay:
  `runs/tarraco/2026-11-27/20261127T123156.827077Z_candidate-only-outcome-replay_b3444457/`.
- Original/compact tables and offline equality/size measurements:
  `runs/compact-menu-preflight/20261127T122454.687736Z/`.
- Mock 34/45-root typed controls:
  `runs/compact-menu-validation/20261127T122339.420281Z/` and
  `runs/compact-menu-validation/20261127T122345.133032Z/`.

Four codec tests, eleven protocol tests and one rejected-response integration
test covering three malformed cases pass. Tests first expose missing encoding
and the inherited rejected-body parsing crash. Fresh review's archive and
rejection-report findings are fixed and re-reviewed before inference. Temporary
environment `pip check` passes. No production code/dependency change. See
[protocol and ledger](superpowers/plans/2026-11-27-compact-complete-menu.md).

## Previous Pilot: Worker Housing Delivered, Growing Menu Exceeds Context Limit

A separately specified **candidate-only** ToolOutput contract succeeds for one
actual decision. The host binds decision identity, native fingerprint, base,
prefix and forecast inventory to each outbound request and dispatch; the model
returns only candidate_id. This does not repair or accept the previous failed
two-field response. Strict raw/schema/domain validation and native freshness
checks remain required, with zero SDK/output retries.

All three original/reversed/original calls on the complete 34-root menu select
`house_farm_workers_17`. Each uses 6034 prompt/27 completion tokens. Exact repeated
request bytes, distinct host dispatch bindings and unchanged model identity pass.
The selected macro plus idle delivers 800 ticks, exactly matching its native
forecast at every primitive step and the monthly checkpoint.

| Native endpoint | Base, 16000 ticks | Wait, 16800 ticks | Delivered housing, 16800 ticks |
|---|---:|---:|---:|
| Population | 103 | 96 | 114 |
| Farm workers | 6 | 6 | 10 |
| Residents with food | 57 | 57 | 57 |
| Residents with fountain | 34 | 50 | 50 |
| Treasury | 6503 | 6485 | 6263 |
| Culture | 0 | 0 | 0 |

Wait is an independently replayed equal-time counterfactual. Housing gains 18
residents and four farm workers relative to wait, at 222 additional denarii.
Fountain coverage also improves under wait, so its gain is not attributed to
construction. House level 2, prosperity 5, peace 2 and favor 48 are unchanged.
This is a delivered staffing/population result, without new food coverage,
culture or a campaign win.

The original pilot remains **ERROR** after that valid first step. An introduced
Python variable-shadowing bug replaced the game-data path with a request dict
before the next replay subprocess. Original code and failed artifacts are
preserved. A copied continuation fixes the binding; the regression fails on the
old code and all eleven offline checks pass in the temporary model environment.
Independent full 16800-tick replay verifies the partial city, its new checkpoint
and all six diagnostics. Fresh read-only review finds no material issues.

All **45** legal roots at the successor state pass independent six-month replay,
including 270 monthly checkpoints. A separate continuation retains only the
original pilot's two remaining decisions/six remaining calls. Its first reply
uses **8126 prompt + 23 completion tokens** in 63.2 seconds. The 8192-token context
allows at most **7808 prompt tokens** after reserving 256 output plus 128 safety
tokens. Although the complete tool arguments contain a legal candidate, strict
telemetry validation rejects the response. No reverse/repeat call or new action
runs; the continuation also remains **ERROR**. No context limit is relaxed and
no output is salvaged. The unchanged 16800-tick trace and all six diagnostics
again independently replay.

Across both runs: four requests/four responses, one accepted decision and 800
new delivered ticks. The one-field contract is usable on this first state;
universal compliance, repeated adaptive control and a winning policy remain
unestablished. Complete-menu context growth is the immediate engineering limit.
A future experiment should first prove a lossless smaller encoding or separately
validate a larger context, before spending more live calls. Root filtering and
human-ranked strategy scores are not substitutes for that gate.

### Local Evidence

- Original partial pilot, actual save and audit:
  `runs/tarraco/2026-11-27/20261127T095922.321453Z_candidate-only-pilot_74f24163/`.
- Full partial-outcome replay:
  `runs/tarraco/2026-11-27/20261127T101007.612375Z_candidate-only-outcome-replay_833dfdd8/`.
- Rechecked 45-root forecasts:
  `runs/tarraco/2026-11-27/20261127T101053.712627Z_candidate-replay-recheck_8ec44024/`.
- Context-limited continuation, raw receipts, audit and `progress-comparison.json`:
  `runs/tarraco/2026-11-27/20261127T101941.040711Z_candidate-only-continuation_c33f799d/`.
- Final full-trace replay:
  `runs/tarraco/2026-11-27/20261127T102141.387678Z_candidate-only-outcome-replay_b3742207/`.

Ignored generated artifacts retain real native saves and six diagnostics;
no production dependency or normal planner change is introduced. Mock audits
recover all 2346/3105 native cells per 34/45-root table, respectively. Mock token
usage is synthetic; actual usage above establishes the context failure.
Protocols and validation details:
[candidate-only pilot](superpowers/plans/2026-11-27-candidate-only-receding-pilot.md),
[bounded continuation](superpowers/plans/2026-11-27-candidate-only-continuation.md).

## Previous Pilot: Larger State Previews Pass, Required Output Field Is Missing

The next actual city state has **34 legal roots**. Their 4800-tick previews,
sampled monthly, all restore the exact base and pass independent reset/prefix
replay: 34 branches and 204 monthly checkpoints. No candidates are ranked or
dropped. A sparse prompt stores common wait outcomes once and named absolute
overrides per root; declared field aliases map back to full native names.
Independent decoding recovers all 2346 native values per model table (34 roots,
three horizons, 23 forecast/peace/labor/capacity fields).

The bounded pilot planned up to three successive 800-tick decisions, each gated
by original/reversed/original model calls and an exact repeat. It **stops at its
first real call**. The complete raw response has one correctly named output tool
and a legal candidate argument, but omits required `decision_id=5`:

```json
{"candidate_id":"add_actor_colony_district_1"}
```

The transmitted schema requires both decision_id and candidate_id. Pydantic AI
rejects the response with `UnexpectedModelBehavior: Exceeded maximum output
retries (0)`. This means zero output retries were permitted, not that another
request occurred. Independent receipts verify **one request/one response**.
The candidate is never accepted, executed or graded as a valid policy decision.
No reversed-order or repeat call is run; stability and repeated decision-making
remain unassessed.

The response finishes with `tool_calls`, using 6044 prompt tokens and 27 output
tokens in 64.1 seconds including imports. Context headroom passes, and neither
the 256-token cap nor the 170-second deadline is exhausted. No cause for the
omission is established; changed state, domain and encoding are not isolated
causal interventions. The strict output gate works as intended, while schema
compliance by the model is not guaranteed.

### Preserved State And Evidence

Prepared native archive:
`runs/tarraco/2026-11-25/20261125T162026.256169Z_receding-root-prepare_ae1ddd2a/`.
It retains the complete root menu, primitive forecast traces, monthly diagnostics
and independent replay report. Replay takes 141.0 seconds. A/B/A mocked HTTP
requests pass schema/full-wire checks and byte-identical A repetition. Raw
rejection checks cover invented candidates, float IDs, extra fields, length
finishes, unsafe context and thinking-only output. Preparation makes no model
calls or new policy actions.

Failed actual pilot:
`runs/tarraco/2026-11-25/20261125T162817.497333Z_receding-root-pilot_6845521d/`.
Its `independent-pilot-audit.json` verifies the failed record, full native prompt
decoding, source/forecast inventory hashes, transmitted schema, raw arguments,
receipt counters and unchanged model/default identity. The temporary alias is
removed. The pilot retains **error status**, with `pilot_passed=false`; passing
evidence integrity does not promote its output or strategy gates.

Independent actual-trace replay:
`runs/tarraco/2026-11-25/20261125T163245.071332Z_receding-outcome-replay_47b4344c/`.
All 16000 primitive results, six final diagnostic payloads and the base map/state
match. The replay explicitly records that its source experiment failed. There
are **zero new policy ticks and zero completed new decisions**. Population 103,
fed residents 57, housing level 2 and treasury 6503 remain exactly the previously
verified state. Final save/diagnostics are retained; no new screenshot is claimed.

No failed response is repaired, retried, re-encoded or given a larger budget.
No production code, training dependency or historical artifact changes; no new
broad training-test result is claimed. See
[the failed pilot protocol](superpowers/plans/2026-11-25-receding-root-forecast-pilot.md).

Next, separately test a candidate-only output schema with decision identity owned
by the host. Bind the accepted candidate to the exact request hash, decision
context and native state fingerprint before execution. This removes a redundant
metadata echo from a new protocol without filling missing fields in this failed
response. Keep strict candidate-domain validation, order/repeat checks, deadlines
and native forecast/replay gates. The old pilot remains failed; no next action
is authorized merely from the unaccepted candidate above.

## Previous Model Result: Food Supply Chosen And Delivered

With all 20 legal roots and their compact native forecasts available, the pinned
instruct model selects **`establish_wheat_supply` in all eight calls**. Short
forecasts expose 800/1600 ticks; long forecasts add 4800/9600. Each profile uses
original and reversed row/tool-enum orders with exact ABBA repeats, interleaved
across profiles. All four repeated controls agree, and both profiles choose the
same root in both orders. Every call passes strict ToolOutput, raw argument,
identity, receipt, deadline and context-headroom checks without retries.

| Profile | Original Order | Reversed Order | Both Exact Repeats |
| --- | --- | --- | --- |
| 800/1600-tick outcomes | Wheat supply | Wheat supply | Agree |
| Same plus 4800/9600 outcomes | Wheat supply | Wheat supply | Agree |

The compact tables retain all roots and every recorded forecast metric except
redundant ticks/status, plus native peace. All values are bound to the audited
native archive; no desired root, weighted score or winning sequence is supplied.
Raw diagnostics and geometry remain archived, rather than all being fed to the
model. This is one state and two extreme orders, not all 20 positions or a general
solution to the earlier presentation failures. Those historical failures remain.

**Adding late outcomes does not change the observed choice here.** This does not
show that longer horizons are generally irrelevant, or isolate breadth against
the old narrow compound selection: state, domain and prompt protocol also differ
from those old decisions. No reasoning behind the ID-only tool result is verified.

### Delivered Native Continuation

The predeclared gate requires eight accepted calls, matching exact repeats and
one unique long-profile choice across orders. It passes. The native executor
replays the original 6400-tick prefix, regenerates the complete legal root menu
and checks its actions against the forecast, then executes the selected macro
once followed by the fixed idle continuation. No later builds are selected or
inferred. This delivers **9600 new ticks**, with a 16000-tick full trace.

Every primitive action/message/reward/terminal flag and all twelve monthly
scalar/forecast/six-diagnostic/map checkpoints match the selected prediction.
A separate reset replay of the entire actual trace also matches all 16000
messages/rewards and all six final diagnostics.

| Endpoint | Starting Base | Delivered Selection | Equal-Time Native Wait Control |
| --- | --- | --- | --- |
| Population | 49 | 103 | 42 |
| Residents with food | 0 | 57 | 0 |
| Maximum occupied house level | 1 | 2 | 1 |
| Fountain residents | 49 | 34 | 42 |
| Treasury | 7458 | 6503 | 7308 |
| Culture | 0 | 0 | 0 |
| Prosperity | 0 | 5 | 5 |
| Peace | 0 | 2 | 2 |
| Favor | 50 | 48 | 48 |

Food is first observed at the month-5 sample; by year end there are six farm
workers, 100 granary food units and 328 market food units. This is actual delivery
of a model-selected food/housing continuation, with explicit finance and water
tradeoffs. The wait control is a previously replay-verified counterfactual, not
a second executed model policy. Annual prosperity/peace gains also occur under
wait, so they are not action-specific improvement. No campaign victory or
reliable adaptive whole-policy strategy is demonstrated.

### Evidence And Next Step

Selection archive:
`runs/planner-input-probes/2026-11-25/20261125T111348.987952Z_root-selection_5863d69d/`.
Its independent audit verifies every table cell, source inventory, full outbound
request/schema, raw/typed answer, telemetry, counters, exact repeat body and
model/default identity. The temporary alias is removed. Prompt counts are 3954
(short) and 5900 (long), completions 31 tokens. Calls take 17.3..50.6 seconds
including worker imports, 322.8 seconds total; whole selection takes 331.7
seconds. Cache/runtime effects prevent a general latency conclusion.

Actual native run:
`runs/tarraco/2026-11-25/20261125T112004.055833Z_root-forecast-model_788e63c6/`.
Independent replay:
`runs/tarraco/2026-11-25/20261125T112044.328953Z_replay_b43ec0b3/`.
The native execution and replay take 10.5 and 4.1 seconds respectively, with no
additional model calls. The actual run contains full primitive trace, twelve
monthly diagnostics/maps, real `final.sav`, six final payloads, selection evidence
and `independent-delivery-audit.json` with retained audit source. Plot/CSV files
`delivered-vs-wait.*` compare delivered samples with the native wait control.
The plot is not a real-asset screenshot; in-game screenshot review remains pending.

Eight mock scheduled requests, separate invalid/extra/thinking-output rejection
cases and strict typed-ID checks pass before inference. The mock gate refuses
native execution. No production code or training dependency changes, and no new
broad unittest-suite result is claimed. See
[the experiment protocol](superpowers/plans/2026-11-25-complete-root-forecast-selection.md).

Next, regenerate complete native forecasts at the newly reached state and test
bounded repeated decision-making. Keep the actual decision interval distinct
from the long preview horizon: this one-year idle continuation validates delayed
effects, but does not establish an efficient decision cadence. Recheck context
headroom as the legal domain grows, preserve every legal choice, and continue
separating selector stability, forecast delivery, service/finance tradeoffs and
native victory progress.

## Previous Native Diagnostic: Food Benefits Need Months, Culture Is Visible Early

From the verified compound run's 6400-tick end state, all **20 legal roots in the
existing radius-14 macro menu** are simulated once, followed only by idling for
9600 additional ticks (one native year). Every branch uses the same base and
equal charged time, including macro construction. Twelve monthly checkpoints
retain all scalar observations, forecasts, six raw diagnostics and map hashes.
No model selects or executes a policy in this diagnostic.

All 20 branches complete; every snapshot restores the exact base. A separate
replay resets and replays the original prefix for each branch, then follows
only its recorded primitives without speculative candidate generation. **All
20 replays and 240 monthly checkpoints match**, including primitive messages,
rewards, terminal flags, maps and all six diagnostics. The DLL hash is identical
to the historical verified run. The administrative episode cap is raised from
8000 to 20000 to accommodate 6400+9600 ticks; native rules are unchanged.

### Food And Housing Timing

The existing `establish_wheat_supply` macro takes 50 primitive ticks. Its
counterfactual continuation shows:

| Additional Ticks | Native Months | Population | Farm Workers | Residents With Food | Maximum House Level |
| --- | --- | --- | --- | --- | --- |
| 800 | 1 | 49 | 0 | 0 | 1 |
| 1600 | 2 | 73 | 0 | 0 | 1 |
| 2400 | 3 | 95 | 6 | 0 | 1 |
| 4000 | 5 | 95 | 6 | 28 | 2 |
| 4800 | 6 | 103 | 6 | 36 | 2 |
| 9600 | 12 | 103 | 6 | 57 | 2 |

Food delivery is first **observed at the month-5 sample**, after zero at samples
1..4. Monthly resolution does not establish the exact first delivery tick or
exclude transient changes between samples. At year end the granary holds 100
food units and markets 328. This demonstrates that the existing food macro can
support delivery and house evolution in native simulation without additional
construction. It does not show that the model would choose it, or that this
one-root continuation is a winning policy.

The old 800/1600-tick forecasts would show no fed residents for this branch,
although the 1600-tick population increase is already visible. A longer horizon
adds meaningful food evidence here. Standalone `add_wheat_farm` is unavailable
at the base (no connected footprint); the composed food macro performs its
existing connection/worker-housing/storage/market steps legally. No new tool or
human-specified winning sequence is introduced.

### Breadth And Equal-Time Tradeoffs

School, library and theater roots reach native culture 15, 20 and 25 respectively
by the first 800-tick checkpoint, retaining those values through the year. Their
benefits were visible within the existing short horizon at this base; longer
waiting is not necessary to expose every neglected cultural option.

Selected year-end endpoints are shown for explanation; `monthly.csv` and
`primary-horizons.csv` retain **every** root, not a ranked shortlist:

| Root Macro Then Idle | Population | Residents With Food | Culture | House Level | Fountain Residents | Treasury |
| --- | --- | --- | --- | --- | --- | --- |
| Wait control | 42 | 0 | 0 | 1 | 42 | 7308 |
| Expand housing | 89 | 0 | 0 | 1 | 62 | 7085 |
| Establish wheat supply | 103 | 57 | 0 | 2 | 34 | 6503 |
| Add school | 42 | 0 | 15 | 1 | 28 | 7258 |
| Add library | 42 | 0 | 20 | 1 | 28 | 7233 |
| Add theater | 42 | 0 | 25 | 1 | 42 | 7258 |

Food/population gains carry treasury and water-coverage tradeoffs; no weighted
strategy score or global dominance claim is made. The wait control itself reaches
prosperity 5 and peace 2 at the first annual rollover, observed four months after
the base; annual gains alone are not evidence of a useful selected construction.
Its favor falls to 48. The modest-gift branch ends at favor 51, funded from
personal savings. No branch wins Tarraco. A bridge-only root has no food when
followed only by idling; this does not establish its value with a later farm.

### Evidence And Next Experiment

Archive:
`runs/tarraco/2026-11-24/20261124T112429.900813Z_root-horizons_c39b0324/`.
It retains the pinned source log/diagnostics, root menu and unavailable reasons,
runner/helper snapshots, 20 primitive traces, monthly diagnostics, real final
branch saves and manual-review notes. `independent-replay/audit.json` and retained
replay source document all checks. `independent-audit.json` summarizes integrity;
`root-horizons.png`/`.svg` plot selected trajectories, while the CSVs cover all
240 monthly rows and 80 primary-horizon rows. The plot is a scientific summary,
not a real-asset game screenshot; in-game screenshot review remains pending.

Enumeration takes 54.8 seconds and independent replay 75.9 seconds. The branches
contain 192000 speculative ticks; replay checks 320000 ticks including reset
prefixes. There are **zero new model calls and zero delivered policy ticks**.
No production code or training dependency changes. These native replay checks
are new evidence; no new broad unittest-suite result is claimed. See
[the diagnostic protocol](superpowers/plans/2026-11-24-native-root-horizons.md).

Next, test whether supplying the model a compact, complete set of equal-time
root forecasts, including the delayed food outcomes, changes its actual choices
and delivered service/rating progress. Keep all legal choices, context headroom,
presentation controls and per-step legality/replay gates. The current result
establishes useful forecast information and horizon differences; selector
reliability and whole-policy improvement remain unresolved.

## Previous Follow-up: ToolOutput Choices Change With Presentation

The instruct ToolOutput follow-up completes **eight accepted calls/eight received
responses**, with no retry, timeout, malformed tool arguments or native action.
Three cyclic orders are tested on each of the same two frozen comparisons,
then original-order requests are repeated exactly. Each alternative occupies
every position once per state in the six-call balanced block. The three reverse
orders from the earlier fourteen-call diagnostic are not tested here.

| Comparison Row And Output Enum Order | ToolOutput Decision 2 | ToolOutput Decision 3 | Historical ID-only Decision 2 | Historical ID-only Decision 3 |
| --- | --- | --- | --- | --- |
| compound, single, wait | compound | compound | compound | compound |
| single, wait, compound | single | wait | wait | wait |
| wait, compound, single | wait | wait | wait | wait |
| Exact original-order repeat | compound | compound | compound | compound |

**Both exact repeats agree. Both states change choices across presentations.**
Decision 2 selects all three alternatives; decision 3 selects compound or wait.
Five of the six balanced choices match their corresponding historical ID-only
choices. Single is selected once here, compared with none in that matched old
subset. Five choices occupy the first position and one the second, so this is
not an always-pick-first rule. The two repeats are excluded from those counts.

All native facts, labels and system instructions are unchanged. Row and enum
order change together, so their effects are not isolated. The model/digest,
sampling and seed are pinned; ToolOutput adds chat formatting and a tool schema
through the compatibility endpoint. Historical answers are not fresh interleaved
controls. These targeted states, one seed and three orders cannot establish a
general library effect or optimality. Repeat agreement supports the observed
presentation sensitivity without proving universal determinism.

For example, decision 2's compound and single forecasts both report population
49, fountain coverage 49 and zero food/culture/prosperity, with treasury 7499
versus 7516. Waiting forecasts population 45 and treasury 7566. Which plan is
chosen changes with presentation; no reason for the choice is verified. These
are historical native predictions, not new delivered outcomes, and differences
in future capacity prevent declaring global dominance from named endpoints alone.

Evidence:
`runs/planner-input-probes/2026-11-23/20261123T145332.122978Z_tooloutput-order_d6cf7852/`.
The independent audit verifies all raw/typed outputs, complete usage/finish
telemetry, dynamic schemas, pinned reference/helper/source snapshots, actual
request bodies and byte-identical repeated controls. Original model/default
identity is unchanged and the temporary alias is confirmed removed. There are
zero game ticks, executed choices, proposal calls, saves or screenshots.

Input counts are 5816 or 6002 tokens; every completion is 28 tokens. Worker wall
times, including imports, range 46.1..67.0 seconds and total 401.3 seconds; whole
probe time is 424.9 seconds. Cache/runtime differences and the changed protocol
prevent attributing latency differences to Pydantic AI. Eight synthetic scheduled
calls plus three separate rejection checks pass before inference; no production
code or dependency changed, and no new broad training-suite result is claimed.
See [the committed follow-up protocol](superpowers/plans/2026-11-23-tooloutput-order-followup.md).

ToolOutput provides usable schema validation on this run. Selection reliability
and strategic improvement remain unmet gates. The next native planning experiment
should measure broader root previews or appropriate service/rating horizons as
separate questions, retaining presentation sensitivity as an unresolved selector
property and requiring delivered native progress before policy promotion.

## Previous Spike: Pydantic AI ToolOutput

The user-requested throwaway spike uses Pydantic AI slim 2.71.0, Pydantic 2.14.4,
OpenAI SDK 3.57.0 and httpx2 2.16.2 in an ignored temporary environment. Its
`pip check` passes; the canonical training environment remains unchanged.
Four mock HTTP cases accept valid tool arguments and reject thinking-only
output, an invented candidate and extra fields, with one request each and no
retry. These are mock checks, not four additional model calls.

The real instruct control **passes**. On frozen decision 3 it returns one
`select_candidate` tool call with exactly `decision_id=3` and
`candidate_id=compound`. The raw arguments pass the existing selection validator
and match Pydantic AI's typed result. Usage is 5816 prompt tokens and 28
completion tokens; total worker wall time is 128.8 seconds, including imports.
No thinking text is promoted to an answer. The thinking request then receives
HTTP 400 before generation: this installed Thinking-2507 model rejects
`reasoning_effort=medium`. That failed request remains failed.

Initial two-call archive:
`runs/planner-input-probes/2026-11-23/20261123T083010.246508Z_pydantic-tooloutput_af7ddb97/`.
Its retained independent audit verifies two requests/two received responses,
one accepted typed result, unchanged native facts, model identity and alias
settings. A separate compatibility follow-up omits the unsupported effort field
and uses the thinking model's default mode, with one request maximum and the
same 1536-token/170-second limits. Its outcome is recorded below.

The corrected single-call follow-up **times out after 170.0 seconds**, with no
HTTP receipt or raw response body. The worker is killed; its last in-flight
record is retained alongside the parent's deadline marker and terminal stopped
manifest. There is no accepted thinking result, and no evidence of its token use
or eventual completion. Follow-up archive:
`runs/planner-input-probes/2026-11-23/20261123T083421.127626Z_pydantic-tooloutput_c4fcfe68/`.
Its retained independent audit verifies the omitted effort field, exact tool
schema/native facts, one request/zero responses, deadline and unchanged identity.
Across the real spike and follow-up there are **three request attempts, two
received responses, one accepted instruct result, one HTTP 400 and one timeout**.
There are no automatic retries or further follow-ups.

### Protocol And Interpretation

Pydantic AI exposes exactly one output tool and forbids extra fields. Both the
agent and SDK have retries disabled, a one-request usage limit, a transport guard
against second requests and a killable 170-second worker. All native alternatives,
their original order and the frozen system/prompt are retained. The chat endpoint,
tool schema and reasoning controls differ from previous generate requests; this
is protocol feasibility, not an isolated library effect or strategy comparison.

Ollama 0.16.2's compatibility endpoint cannot set context, top_k or min_p per
request. Unique temporary aliases reuse the exact installed weight blobs and
templates with only num_ctx=8192, top_k=20 and min_p=0 overrides. The instruct
request uses effort=none. The server does not enforce the client's tool-choice
request; returned arguments are validated independently. Do not claim schema
compliance is guaranteed by the decoder. Pydantic AI's successful typed result
shows a usable integration path for instruct, not improved strategic judgment
or reliable thinking-model completion.

All temporary aliases are confirmed absent afterward through `/api/tags`, and
the original model digests remain unchanged. The throwaway cleanup code logs a
JSON parse error for successful empty-body DELETE responses; the independent
tag check verifies actual removal. A separate earlier setup record has zero
inference attempts: the initial alias guard rejected the expected parent-model
metadata before a local regression corrected that check. Neither setup nor
cleanup quirks are model-output failures or grounds to rewrite failed records.

Recommendation: Pydantic AI is a plausible replacement for handwritten typed
output plumbing on the working instruct profile. Before integration, compare
that protocol on balanced frozen presentations and repeated controls while
preserving raw audit evidence. This single successful call cannot establish
selection reliability, a latency improvement, or improved native strategy. Do
not migrate the live planner or treat the thinking problem as fixed from this
spike. The existing validation already prevented malformed output from executing.

The throwaway runner `runs/pydantic_tooloutput_spike.py`, copied source/hashes,
dependency versions, original pinned native reference, wire requests, raw
responses and Pydantic messages/results remain local. No production command or
training dependency is changed. No game actions or saves are produced. See
[the spike plan](superpowers/plans/2026-11-23-pydantic-tooloutput-spike.md).

## Previous Diagnostic: Removing Schema Hits The Deadline

The separate channel diagnostic varies only provider `format` presence on frozen
decision 3. Model/digest, thinking mode, original comparison order, native facts,
system/prompt, seed, sampling, 8192 context, 1536-token cap and 170-second hard
deadline remain fixed. Client-side validation still requires exact final-channel
JSON. The predeclared schedule is schema/omitted/omitted/schema, with transport
or deadline failure stopping remaining conditions.

Only **two attempts and one received response** occur before the stop:

| Condition | Observed result | Elapsed |
| --- | --- | --- |
| Schema present | Complete stop, 19 generated tokens; empty final response, 50 characters of answer-shaped thinking; rejected | 73.5 s |
| Schema omitted | Process deadline; no saved HTTP response or final body; rejected | 170.0 s |

The repeated controls are **not run**. There are no accepted final answers,
retries, increased budgets, game actions or new saves. Whole diagnostic time is
260.3 seconds. No token usage, reasoning content or completion state can be
inferred for the timed-out request from the absent response. Its counter records
one attempted call and zero received responses, not proof of no server work.

The schema control reproduces the prior wrong-channel failure, but omitting the
schema does not establish a usable completion under these bounds. The incomplete
ABBA experiment cannot establish a causal schema effect or repeatability of the
omitted-schema condition. Model quality and strategic improvement are unassessed.
The previous failed capability archive remains unchanged.

Evidence:
`runs/planner-input-probes/2026-11-23/20261123T072451.276953Z_thinking-channel_2e8774df/`.
The retained independent audit verifies exact request intervention, committed
source bytes, original native reference, stable model/default metadata, strict
raw output and both terminal attempt records. Evidence integrity passes; the
experiment status is stopped and complete-schedule acceptance remains unset.
All **214 unittest cases pass**, including five new intervention/lifecycle tests;
fresh source review finds no material issues. See
[the diagnostic plan](superpowers/plans/2026-11-23-thinking-channel-diagnostic.md).

This thinking profile is not ready for a balanced selection-quality comparison
under current operational limits. The next useful direction is a separately
bounded selection-mechanism comparison using the working instruct profile,
keeping all native alternatives available and testing consistency rather than
putting a desired choice first. Larger budgets or another model would be new
experiments, not repairs or retroactive acceptance of these records.

## Previous Diagnostic: Thinking Canary Has No Final Answer

The bounded installed-profile check stops after **three calls and three HTTP
responses: two accepted instruct controls and one rejected thinking canary**.
Both instruct controls reproduce the historical original-order compound choices
on saved decisions 2 and 3. There are no retries, native actions or new saves.

The installed `qwen3:4b-thinking` canary returns HTTP 200, complete generation
and stop telemetry after 19 generated tokens, taking 72.1 seconds. Its final
`response` field is empty. The separate `thinking` field contains 50 characters
of answer-shaped JSON with `candidate_id` and `decision_id` keys. That field is
unverified output, never accepted as the final answer or executed. Strict final
JSON parsing correctly rejects the empty response. Neither the 1536-token cap
nor the 170-second deadline was exhausted; context headroom remains valid.

The conditional fourteen-call thinking sweep and repeat controls are **not run**.
Selection reliability and model quality remain unassessed for this profile.
Weights, template, thinking mode and token allowance differ from instruct, so
this also cannot isolate a thinking effect. A schema/template/channel interaction
is a hypothesis requiring a separate controlled diagnostic, not an established
cause. Increasing the generation budget does not address this observed failure.

The original metadata guard also reports a change because `/api/show` reorders
parameter groups and generated Modelfile parameter lines. Independent audit
finds unchanged digests, templates and effective defaults. The archived run
remains failed, including its withdrawn identity and success gates; observed
control agreement is not a retrospective promotion of those gates. A regression
fix for future runs compares parameter groups by name, preserving actual values
and repeated-value order, and retains the original raw metadata. No inference
is repeated after this fix.

Evidence:
`runs/planner-input-probes/2026-11-22/20261122T214852.589224Z_thinking-capability_0f329319/`.
Its retained `independent-audit.json` and audit source verify the failed record,
three receipts, reference/source integrity, wrong-channel output and metadata
presentation diagnosis. All **209 unittest cases pass**, including regressions
for parameter-order normalization and rejecting answer-shaped thinking as a final
answer. Generated evidence remains local. See
[the check plan](superpowers/plans/2026-11-22-thinking-selection-capability.md).

## Previous Diagnostic: Frozen Choices Change With Presentation

Input-only archive:
`runs/planner-input-probes/2026-11-22/20261122T151628.185019Z_compound-order_4af8da6b/`.
This uses only saved decisions 2 and 3 from the native compound run below.
There are **zero new game ticks, executed choices, proposal/query calls, saves
or screenshots**. Historical native forecasts remain predictions from that
source; they are not relabelled as delivered outcomes of this diagnostic.

Each state receives all six permutations of the same three native comparison
rows and response enum, followed by a byte-identical repeat of the original
order. State order alternates within adjacent pairs. Every alternative occupies
every position twice in the twelve-call balanced block. Seed 20261122 is added
to every request in this separate profile; other sampling/model/digest/context
and token/deadline settings remain unchanged. Historical unseeded answers are
not paired controls. Labels and system instructions stay fixed.

All fourteen calls pass inference, schema, headroom, HTTP, deadline, immutable
source and audit checks, with no retries or fallback. **Both exact repeated
controls reproduce their first choice.** Nevertheless, each frozen state changes
between compound and wait under different presentations of unchanged facts.

| Comparison Row And Schema Order | Decision 2 Choice | Decision 3 Choice |
| --- | --- | --- |
| compound, single, wait | compound | compound |
| single, wait, compound | wait | wait |
| wait, compound, single | wait | wait |
| compound, wait, single | compound | wait |
| wait, single, compound | wait | wait |
| single, compound, wait | wait | wait |
| Original-order repeat (separate controls) | compound | compound |

In the balanced block, decision 2 selects compound twice and wait four times;
decision 3 selects compound once and wait five times. Single is never selected.
Seven choices occupy the first position, three the second and two the third:
this is not a literal always-pick-first rule. The two repeated controls are
excluded from these balanced counts.

On decision 3, compound and wait report the same population (49), food, ratings,
fountain coverage, blocked-house count and maximum housing level, but treasury
7443 versus 7473. Presentation changes which is selected. Other diagnostic or
future-capacity effects can differ; this is not a proof of global strategic
dominance. On decision 2, compound forecasts population 49 versus wait's 45,
with treasury 7499 versus 7566: presentation also changes that explicit
population/finance tradeoff. No weighted strategy score is introduced.

### Interpretation And Evidence

The current fixed-seed selector is sensitive to combined row/schema presentation
on these two states. Do not treat a single accepted response as evidence of a
stable strategic preference, or fix the policy by placing a desired answer
first. The intervention does not separate visible row order from schema enum
order; fixed system-label order, one seed, two targeted states, and uncontrolled
cache/runtime behavior limit generalization. The matching repeats support the
observed sensitivity but do not prove determinism for every future request.
Root selection, search breadth, horizon and model capability remain unisolated.
There is no new campaign result or demonstrated fast-win strategy.

Input counts are 5680..5866 tokens and all outputs are 15 tokens. Calls take
22.2..52.5 seconds, 445.7 seconds total; whole probe time is 452.4 seconds.
Ollama version is recorded as 0.16.2. The archive pins the exact old manifest,
requests, raw responses and accepted audits, and copies the original records and
source so the historical inputs can be audited without the original directory.

`independent-audit.json` and its retained audit source verify every allowed
transformation, preserved value/type, exact schedule, strict raw response,
accepted answer, call count, source hash, condition proof and byte-identical
control request. The audit makes no model calls or native actions. All 193
unittest cases pass, including eleven new order/provenance/lifecycle tests.
Existing live command behavior and historical evidence are unchanged. See
[the diagnostic plan](superpowers/plans/2026-11-22-compound-order-diagnostic.md).

### Native Timescales Before Further Campaign Evaluation

Source inspection establishes 50 ticks/day, 16 days/month and 12 months/year:
800 ticks/month and 9600/year. Actual prosperity and peace update on annual
rollover. From zero peace and zero peace-years, an illustrative clean sequence
is 2, 4, 9, 14, 19, 24, 29, 34 across eight annual updates; crime, riots and
destruction can reduce progress. This is not a guaranteed trajectory. The native
eight-month prefix cannot assess annual rating progression. See
[calendar code](../src/game/time.c), [update dispatch](../src/game/tick.c) and
[ratings](../src/city/ratings.c).

Farm production instead requires labor coverage and workers, advancing daily
worker-based work toward 200 raw-resource points, with an extra eligible
non-northern wheat update. There is no annual harvest gate in that production
path. Staffing, carts and delivery still require actual native time; source
inspection does not guarantee delivery within a chosen horizon. The source
policy never built a farm, so its zero food should not be excused solely as an
annual-harvest delay. See [industry code](../src/building/industry.c).

## Latest Native Model Run: Verified Compound Execution, No Strategic Fix

Run directory, relative to the checkout:
`runs/tarraco/2026-11-22/20261122T101738.483176Z_compound-model_11fb32a7/`.

The separate experimental command makes three model calls per decision: select
a first macro from the whole legal menu, select a continuation from its native
simulated successor menu, then select the compound, the same first macro plus
waiting, or waiting alone. All final alternatives last 1600 native ticks. One
root and one continuation are proposed per decision; this is not broad tree
search or a comparison with an independently optimized single-step policy.

All twelve calls pass exact schema, model identity, native provenance, complete
inference, token/headroom and deadline checks. Four decisions deliver 6400 actual
ticks with no retries, repairs, fallback, validation failure or timeout. The
pinned model/digest and .7/.8/20/0 sampling are unchanged. Input sizes are
2581..5866 tokens, outputs 15..34; calls take 46.6..68.3 seconds, 730.7 seconds
total. The whole model run takes 988.2 seconds, including native previews and
execution. It stops at the decision budget, not victory or episode truncation.

| Decision | Model-Proposed First / Second Macro | Selected Execution | End Population | Fountain Residents | Treasury |
| --- | --- | --- | --- | --- | --- |
| 0 | Housing / Water supply | Both | 42 | 42 | 7,708 |
| 1 | Landscaping / Market | Both | 52 | 52 | 7,592 |
| 2 | Landscaping / Water supply | Both | 49 | 49 | 7,499 |
| 3 | Water supply / Water supply | First, then wait | 49 | 49 | 7,458 |

The final city has health 50, favor 50, personal savings 64, maximum housing
level 1 and native cached prosperity cap 10. Actual prosperity, culture and peace
remain zero. Food stocks, granary/market inventory, household food delivery, farm
workers, tax coverage and collected tax denarii remain zero. No farm or cultural
service is selected. The complete wheat-supply macro is legal in all eight
proposal menus; cultural services are legal in seven (all after the initial
empty-city menu). A market is food-related, so this is not evidence that the
model ignored every food tool.

### What The Equal-Time Comparisons Establish

- At decision 0, housing plus water delivers 42 fountain-covered residents;
  housing alone forecasts the same population with no fountain coverage.
- At decision 1, landscaping plus market delivers population 52, compared with
  forecast 48 for landscaping alone and 44 for waiting. This is a local native
  endpoint difference, not evidence of sustained food delivery or campaign wins.
- At decision 2, the selected compound forecasts the same population, fountain
  coverage, blocked-house count, housing level, food and ratings as its single
  control, but 17 fewer treasury denarii. Other diagnostics/future capacity can
  differ; no general optimality claim or weighted score is assigned.
- At decision 3, the model declines its second water build, retaining 15 more
  denarii than the compound. Waiting alone forecasts another 15 denarii with the
  same population, food, coverage, blocked-house count, level and ratings. The
  ID-only answer does not establish the model's reasoning for its choice.

The final menus report equivalent action-trace groups explicitly; none of this
run's alternatives has an identical action trace. Three compound selections and
one single selection therefore demonstrate working selection access, not a
strategic advantage of planning depth. Final menu order is fixed, sampling is
unseeded, and there is only one sequential run. Root selection, limited search
breadth, horizon, model capability and presentation effects are not isolated.
Compared with earlier single-macro experiments, protocol and decision cadence
also differ. **Better campaign play remains unproven.** Do not extend this policy
unchanged and describe it as a fast-win strategy.

### Audit And Replay

Every accepted proposal matches its original raw model response. Both preview
prefixes match the actions, full native scalars and six diagnostics of the exact
successor shown to the model. Every selected macro is regenerated and validated
again in the actual successor. All four actual traces and stage/final endpoints
match their forecasts. `independent-protocol-audit.json` and its retained audit
source independently reconstruct requests, schemas, choices, provenance, API
accounting, source hashes, actual trace and final artifacts from the archive.
This audit makes no new model calls or native actions.

Fresh-process strict native replay matches all 6400 messages/rewards, population,
victory state and all six final diagnostic payloads:
`runs/tarraco/2026-11-22/20261122T103511.549786Z_replay_081a68e5/`.
The source archive retains its actual `final.sav`, six diagnostics, per-decision
requests/raw bodies/HTTP status, full successor/proposal/preview/comparison/actual
payloads, before/after model digests and source/library hashes. Screenshot capture
is still manual/pending; no `final.png` has been fabricated.

Source verification passes all 182 unittest cases (40 compound-related), native
forecast health and previous rollback controls. A fixture-only orchestration
control also passes independent replay; it is labelled separately and contributes
zero model calls to this experiment. Source-review findings about prefix binding,
real process deadlines, completion telemetry and damaged-audit finalization are
fixed with regression coverage. See
[the experiment plan](superpowers/plans/2026-11-22-compound-model-evaluation.md).

## Native Compound Preview Checkpoint: 2026-11-21

An additive `julius_gym.compound` interface now previews one or two named macro
steps, regenerating native-tested legal candidates in each successor state.
Plans carry no future candidate objects or action arrays. Initial state and
native observation freshness are checked; unavailable successors, construction
failures, terminal outcomes and exhausted budgets stop the plan immediately.
Construction and observation ticks share the actual remaining budget.

An outer snapshot restores the base on success, invalid successor or exception.
Each preview includes a wait control from that same base for the plan's actual
charged ticks. `plan.valid` and `equal_time` are separate gates: an invalid prefix
is not a valid plan and a control that ends early cannot support an equal-time
comparison. Raw per-stage actions, messages, rewards, tick counts, net treasury
changes, full scalar observations (including peace), staffing/food diagnostics
and all six final native diagnostic payloads are retained.

The following are fixed engineering fixtures, **not model proposals or strategy
evidence**. Both completed plans ran for 1,600 ticks, including an 800-tick
minimum cycle per step. The invalid plan stopped at 800 ticks; each wait control
used exactly its corresponding duration.

| Fixture | Status | Population | Fountain Residents | Treasury | Food / Culture |
| --- | --- | --- | --- | --- | --- |
| Housing, then successor water supply | completed | 42 | 42 | 7,708 | 0 / 0 |
| Wheat supply, then successor school | completed | 24 | 0 | 7,182 | 0 / 0 |
| Housing, then nonexistent successor | invalid_successor | 13 | 0 | 7,818 | 0 / 0 |
| Wait control, 1,600 ticks | completed | 0 | 0 | 7,984 | 0 / 0 |
| Wait control, 800 ticks | completed | 0 | 0 | 7,992 | 0 / 0 |

The wheat/school fixture still has zero farm workers, food inventory, food
delivery and culture at this horizon. Successful construction is not successful
staffing or service delivery. No native victory or strategic improvement is
claimed, and the live model command has not changed.

All corrected previews restore the native fingerprint, freshly read native
scalars and all six diagnostics. The plan's raw-action continuation then runs
directly from the restored base, without resetting or regenerating candidates;
this checks hidden-state rollback effects. Stage endpoints and final diagnostics
match predictions. Separate fresh-process `examples/replay_run.py` invocations
also match every action message/reward and all six final diagnostics for all six
archives. That is 8,000 independently replayed ticks across controls and prefixes.

Source-pinned evidence under `runs/tarraco/2026-11-21/`:

- Housing/water: `20261121T183154.823269Z_compound-control_d63f5bba/`;
  wait: `20261121T183155.415341Z_compound-control_a7c75678/`.
- Wheat/school: `20261121T183204.879826Z_compound-control_f3511cb6/`;
  wait: `20261121T183205.438715Z_compound-control_0caf8df1/`.
- Invalid successor prefix: `20261121T183215.374656Z_compound-control_925d4b0b/`;
  wait: `20261121T183215.731156Z_compound-control_a8f76d93/`.

Each archive contains `preview.json`, source snapshots/source and library hashes,
the actual trace, real `final.sav`, six final diagnostics, `REVIEW.md` and
`independent-replay.log`. Earlier dirty-source controls are retained as preliminary
evidence; the directories above pin committed source `3ce633ac`.

All 161 unittest cases pass, including 19 compound cases, 110 planner cases and
seven replay cases. Native forecast health and the compound controls pass;
`python -m pip check` reports no broken requirements. Full wildcard unittest
discovery was also attempted: seven existing CLI scripts fail importing without
their required path arguments and `test_import` fails printing Unicode under
Windows cp1252. The complete set of actual unittest-class modules passes. Exact
script names and fresh-review corrections are in
[the implementation plan](superpowers/plans/2026-11-21-compound-previews.md).

## Previous Single-Macro Native Run: 2026-11-19

Run directory, relative to the checkout:
`runs/tarraco/2026-11-19/20261119T105542.706780Z_planner-local_d54f5084/`.

- Eight accepted decisions, 6,400 native ticks, sixteen API calls.
- No retries, fallbacks, timeouts, or validation failures.
- Selected two housing expansions, three markets, one water-supply macro,
  and two landscaping macros.
- End state: population 56, fountain coverage 42 residents, health 50,
  treasury 7,234, favor 50.
- Culture, prosperity, peace, food stocks, food delivery, and tax income
  remained zero; maximum occupied housing level was 1.
- Stopped at the decision budget, not at a native victory.

Independent strict replay matched all 6,400 action messages and rewards and
all six final diagnostic payloads:
`runs/tarraco/2026-11-19/20261119T110723.972040Z_replay_a909eb19/`.
The full-prefix review and native save are in
`runs/tarraco/2026-11-19/20261119T110726.136443Z_planner-prefix-review_0a31f0cf/`.

The complete wheat-supply macro was legal at every decision but never queried.
Cultural-service macros were legal from decision 1 but never queried. Markets
are food-related, so this does not mean the model ignored every food tool.
These observations motivated the frozen full-domain experiment below.

## Latest Frozen Experiment

The final selection stage was allowed to choose any currently legal candidate,
not only candidates in its earlier two-item query. Four saved states were
tested under narrow and full-domain profiles, twice each: sixteen final API
calls, no new query calls, and no game actions.

| Saved Decision | Original Query | Narrow Choice, Both Repeats | Full Choice, Both Repeats |
| --- | --- | --- | --- |
| 1 | Water, Market | Market | Water |
| 3 | Water, Granary | Water | Water |
| 5 | Water, Market | Market | Water |
| 7 | Housing, Farmland | Housing | Housing |

All sixteen responses passed validation. None of the eight full-domain
responses selected an action outside its original query. Broader final access
works technically, but did not demonstrate broader exploration or better play.
This is a small, unseeded, frozen-context experiment, not a strategy benchmark
or a causal isolation of model capability, lookup anchoring, or planning depth.

Evidence:
`runs/planner-input-probes/2026-11-19/20261119T173520.971552Z_full-domain_ab0ae6bc/`.
Detailed protocol, audits, limits, and source validation are recorded in
[the completed experiment plan](superpowers/plans/2026-11-19-full-domain-selection.md).
The full-domain helpers have not been promoted into the live command.

## Crowded-Map Housing Recovery And Campaign Continuation: 2026-12-01–02

The audited Tarraco campaign continued from decision 69 (61,600 ticks). A
bounded fallback now keeps `expand_housing` available when the original wide
starter strip cannot fit: it places up to six one-tile homes beside roads
connected to the mission entry, using native previews inside a restoring
snapshot. The existing starter block remains preferred. Focused tests cover
geometry, fallback selection and explicit snapshot restoration; 25 focused
planner tests pass. Implementation design and task plan:
[design](superpowers/specs/2026-12-01-compact-housing-recovery-design.md),
[plan](superpowers/plans/2026-12-01-compact-housing-recovery.md).

Fresh decision-70 forecasts independently verified all 57 roots and 4,800
future ticks. The new housing root built six homes and forecast population 215
from 205, ahead of the next candidate at 191; no root won. One indexed Qwen
choice selected `add_temple_district_3`. Its 800-tick delivery passed the
independent model and native replay audit, ending at tick 62,400 with
population 205, culture 0, prosperity 0, favor 38 and treasury 1,116:
`runs/tarraco/2026-12-01/20261201T225603.794980Z_native-order-successor_038242c7/`.

Decision 71's independently replayed forecasts showed that the housing
advantage did not persist: population remained 205, while peace reached 28
and favor fell to 36. Theater branches reached culture 25. The one indexed
model choice selected `add_forum_district_3`; its audited 800-tick delivery
ended at tick 63,200 with population 205, culture 0, prosperity 0, favor 38,
treasury 1,021 and covered population 110. Only 9 residents had food and none
had fountain access:
`runs/tarraco/2026-12-01/20261201T232958.774675Z_native-order-successor_135e16a6/`.

At decision 72, all 57 roots again passed independent native forecast replay.
The `add_market_district_3` forecast improved residents with food from zero to
21 and population to 193, versus 189 for wait. Theater branches forecast
culture 25, while peace reached 28. The planner reported no accessible
farmland or valid bridge, no bounded water-supply plan, and no connected clear
strip for farm-worker housing. Housing diagnostics recorded 14 homes failing
next-level goods and service requirements. The hinted model selected
`add_forum_district_3`; its audited 800-tick delivery ended at tick 64,000 with
population 189, culture 0 and residents with food 0:
`runs/tarraco/2026-12-02/20261202T001120.800335Z_native-order-successor_5c317023/`.

A one-state prompt ablation then removed only the system sentence naming the
last accepted root, retaining the same 57 candidates, forecasts, indexed
schema, presentation rotation and native rules. On the same decision-72 base,
the no-hint model selected `add_theater_district_1`. Its independently
replayed and audited delivery reached culture 25 at tick 64,000, but population
remained 189 and residents with food remained zero:
`runs/tarraco/2026-12-02/20261202T002424.111210Z_native-order-successor_eee0156e/`.
This changed choice and advanced culture on that fork; it is evidence that the
hint affected this observed selection, not a general causal or reliability
claim.

Decision 73 continued from the no-hint fork with the same ablation. All 57
forecasts had been independently verified; the market candidate again
forecast population 193 and 21 residents with food versus 189 and zero for
wait. The model selected `add_theater_district_2`. Independent native replay
matched the 800 delivered ticks and the successor audit passed, including
reconstruction of the no-hint request. At tick 64,800 the city remained at
population 189 and culture 25, with food and fountain access both zero,
prosperity 0, favor 38 and treasury 877. No win or further progress resulted:
`runs/tarraco/2026-12-02/20261202T005125.955873Z_native-order-successor_8dc95b7d/`.

Across the two no-hint selections, theater was chosen twice despite the
forecasted market food-access gain. This motivated a presentation-only,
host-computed goal-delta view. For each of the five victory goals, it displays
the candidate's unweighted 4,800-tick forecast delta against wait. The full
legal domain, original forecast facts, ordering and indexed output schema stay
unchanged; the view does not score, sort or filter roots. A focused local test
checks the deltas and preserves the user prompt and candidate order. The
helper, wrapper, test and replay integration are ignored under `runs/`; the
archived run source closure and successor audit pin the exact implementation.

On the same frozen decision-73 state and candidate order, the compact prompt
selected theater district 2, while the expanded goal-delta prompt selected
school district 1. The latter's independently replayed 800-tick delivery
raised culture from 25 to 40, with population unchanged at 189. Prompt input
grew from 4,837 to 6,309 tokens. This is a single-state presentation contrast,
not a general causal or reliability result:
`runs/tarraco/2026-12-02/20261202T011135.423761Z_native-order-successor_d5d8f36c/`.

Decisions 74–79 continued with the same goal-delta view and no recent-root
hint. The model selected housing expansion at D74, D75, D77 and D79; audited
native deliveries increased population by 30, 30, 20 and 28 respectively,
ending D79 at 307. At D76 it selected a market district: population did not
change, favor fell from 38 to 36, and residents with food remained zero. At
D78 it selected a lavish gift: population rose from 269 to 279 and favor from
36 to 41, while personal savings fell to 9. Every listed delivery passed its
independent native replay and successor audit. The repeated housing gains are
real on these observed states, but do not establish sustained growth or a
winning policy. Run archives, in decision order:

- D74: `runs/tarraco/2026-12-02/20261202T014251.529709Z_native-order-successor_9cedbb0f/`
- D75: `runs/tarraco/2026-12-02/20261202T021118.572504Z_native-order-successor_b9e5613b/`
- D76: `runs/tarraco/2026-12-02/20261202T023847.538032Z_native-order-successor_233abc3a/`
- D77: `runs/tarraco/2026-12-02/20261202T030612.796360Z_native-order-successor_967fec9a/`
- D78: `runs/tarraco/2026-12-02/20261202T033554.095522Z_native-order-successor_6390d617/`
- D79: `runs/tarraco/2026-12-02/20261202T040434.592984Z_native-order-successor_68236aec/`

D80's 53 legal roots and 4,800-tick forecasts passed independent replay before
selection. The model selected `protect_farm_40_prefecture`. Its audited 800-tick
delivery ended at tick 70,400 with population 307, culture 40, prosperity 0,
favor 38, personal savings 25, and no residents with food or fountain access.
Model evidence, resource placement, source closure and native replay all
independently verified. This is a completed native action,
but it made no victory-metric progress in the delivered interval:
`runs/tarraco/2026-12-02/20261202T043317.142907Z_native-order-successor_aef5262d/`;
replay: `runs/tarraco/2026-12-02/20261202T043721.649456Z_native-successor-replay_c1c66c09/`.

The same D80 forecast package also compares all roots at 4,800 ticks. Wait
forecasts population 295 and 36 residents with food.
`protect_farm_40_prefecture` forecasts population 315 with the same 36
residents fed; `add_market_district_3` forecasts population 299 and 57
residents fed. All three forecast zero fountain-served residents, culture 40,
prosperity 0 and peace 28. The market root therefore offers a separate
forecast tradeoff: 21 more fed residents than wait, alongside four more
residents, while the selected farm root forecasts 20 more residents without
increasing food coverage. These are counterfactual forecasts, not delivered
outcomes. D80 base diagnostics record 57 homes, all passing current
goods/services, 22 passing next-level goods/services, only 10 passing cached
desirability for an upgrade, no fountain access and no food types checked.
Max occupied house level is 1 and the cached prosperity cap is 5. These
distinct service and housing constraints support displaying their deltas
independently instead of collapsing them into a score.

The `establish_water_supply_district_3` branch likewise forecasts no
fountain-served residents at 4,800 ticks. Its diagnostics contain four
fountains, two both staffed and water-connected, but no housing fountain flags
and no aqueduct tiles. This shows that a connected water structure in the
candidate area does not by itself establish useful resident coverage; the
remaining question is whether a legal proposal can reach the actual homes.

A first service/housing prompt extension emitted separate 53-row tables for
access and housing diagnostics. That duplicated root identities and filled the
8,192-token model context; the host rejected its 8,192-token input against the
unchanged 7,808-token safe limit. The response named index 0, but no action was
delivered. Since no native replay bundle was produced for this rejected run,
the normal successor auditor could not complete its replay gate. The exact
request and response remain archived:
`runs/tarraco/2026-12-02/20261202T050631.752469Z_native-order-successor_f519fa1c/`.

The compact v2 view keeps one combined row per legal root, with all five goal
deltas followed by food, fountain, covered-population and three housing
diagnostics. It keeps the original full forecast table and output schema, and
does not score, rank or filter roots. Its focused tests pass, and a check built
from the real D80 request verifies all 53 roots and the separate market/farm
tradeoffs. On the identical D80 frozen state and rotated order, the compact
view used 7,185 prompt tokens and selected `add_granary_district_2`; the
goal-only view had selected `protect_farm_40_prefecture`. The compact fork's
independent native replay and successor audit passed. Its 800-tick delivery
raised population from 307 to 311, while culture stayed 40, prosperity stayed
0, and food and fountain coverage stayed at zero. The comparison changes the
observed choice on one state; selection stability and whole-policy improvement
remain unestablished:
`runs/tarraco/2026-12-02/20261202T051725.731646Z_native-order-successor_ca4a53f5/`;
replay: `runs/tarraco/2026-12-02/20261202T052127.653580Z_native-successor-replay_ce7f17c5/`.

Decision 81 continued from the compact fork after independently replaying all
54 legal-root forecasts. The compact prompt used 7,339 tokens and selected
`adjust_wages_up`. Its audited 800-tick delivery traded eight residents
(311 to 303) for food access to 28 residents (up from zero), a maximum house
level increase from 1 to 2, and personal savings from 25 to 33. Culture stayed
40, prosperity 0 and fountain access 0. This is a delivered service change
alongside a population loss; it does not establish that the prompt caused the
outcome or that the choice will reproduce:
`runs/tarraco/2026-12-02/20261202T054709.441614Z_native-order-successor_c0bd8d07/`;
replay: `runs/tarraco/2026-12-02/20261202T055122.526182Z_native-successor-replay_600af2ee/`.

Decision 82 again passed full independent forecast replay for 54 roots. At
7,447 prompt tokens, the compact view selected `add_doctor_district_2`. Its
audited 800-tick delivery raised population from 303 to 311 and savings from
33 to 41. Food access stayed at 28 residents, fountain access stayed zero,
culture stayed 40 and prosperity stayed 0; health fell from 34 to 32 and the
treasury ended at 208. The successor audit and delivered native checkpoint
passed:
`runs/tarraco/2026-12-02/20261202T061537.563494Z_native-order-successor_c27bd0be/`;
replay: `runs/tarraco/2026-12-02/20261202T061945.181404Z_native-successor-replay_f053a8d4/`.

Decision 83 passed full independent forecast replay for 54 roots. The compact
prompt used 7,696 tokens and selected `add_school_district_2`. Its audited
800-tick delivery raised population from 311 to 319 and food access from 28 to
36 residents. Culture remained 40, prosperity 0, favor 38, and fountain access
0; health fell to 30, the treasury to 128, and personal savings rose to 49.
The request, source closure, model evidence and tick-72,800 native checkpoint
all passed the successor audit and replay:
`runs/tarraco/2026-12-02/20261202T064605.342862Z_native-order-successor_442fb8cb/`;
replay: `runs/tarraco/2026-12-02/20261202T065028.007582Z_native-successor-replay_dd18c3c2/`.

Across the four compact-view calls from the D80 frozen state onward, prompt
usage rose from 7,185 to 7,696 tokens and all four choices differed. Two
deliveries increased food access, from 0 to 28 at D81 and then to 36 at D83;
D82 held at 28. The four audited deliveries net population 307 to 319, while
culture and prosperity did not change. This is one path and four choices, not
a stability or policy-improvement result. Continue tracking service, staffing,
housing and finance, and preserve safe prompt headroom.

Decision 84 exposed that the compact v2 prompt had outgrown its unchanged
headroom gate: its complete, schema-valid indexed reply used 7,970 prompt
tokens against the 7,808 limit, so no action ran. Versioned compact v3 removes
the repeated root ID from each appended diagnostic row while retaining the
unchanged complete legal-root menu, IDs, order and forecast payload. On the
same D84 state it reduced measured prompt use to 7,623 tokens (185 below the
gate) and again selected `expand_housing`. The one-step native delivery and
independent replay/audit passed. Population fell 319 to 309; food access held
at 36, fountain access at 0, culture at 40 and prosperity at 0. Savings rose
49 to 57, while treasury fell 128 to 42. This is an audited tradeoff, not
victory-metric progress or evidence of a better policy:
`runs/tarraco/2026-12-02/20261202T072028.506555Z_native-order-successor_b278da90/`
(v2 rejected prompt); v3 run:
`runs/tarraco/2026-12-02/20261202T073127.517934Z_native-order-successor_43ed244a/`;
independent replay:
`runs/tarraco/2026-12-02/20261202T073954.308390Z_native-successor-replay_8383a118/`.
All 54 legal-root forecasts were independently checked before D84. V3 focused
view tests and the prior D83 v2 audit also pass.

Decision 85 passed the same complete 54-root forecast replay. The compact v3
request used 6,815 tokens (993 below the unchanged 7,808 limit) and selected
`adjust_tax_down`. Its 800-tick delivery passed independent native replay and
audit. Population fell 309 to 293; food access held at 36, fountain access at
0, culture at 40, prosperity at 0 and max house level at 2. Favor fell 38 to
33 and treasury 42 to 12; savings rose 57 to 65, health 32 to 34 and covered
population fell 214 to 130. This is another delivered tradeoff, with no
victory-metric gain and no established policy improvement:
`runs/tarraco/2026-12-02/prepare-indexed-decision-85-compact-v3/case-00/`;
run: `runs/tarraco/2026-12-02/20261202T081719.435046Z_native-order-successor_32c0dedf/`;
replay: `runs/tarraco/2026-12-02/20261202T082145.317542Z_native-successor-replay_b2dbc1e6/`.

Decision 86 also passed full independent replay for 54 roots. Its v3 prompt
used 6,936 tokens and selected `add_market_district_3`. The audited 800-tick
delivery raised population 293 to 319 and savings 65 to 73. Food access held
at 36, fountain access at 0, culture at 40, prosperity at 0 and favor at 33.
Treasury rose from 12 to 5,939 while food stocks fell from 2,700 to 1,300;
the selected branch's 800-tick native forecast predicted that exact endpoint,
and replay/audit confirmed it. The longer branch forecast projects food access
at 71 residents by 1,600 ticks and 113 by 4,800 ticks; these remain forecasts,
not delivered service. This is population and forecasted service progress with
a large cash/stock swing, not victory or proven policy improvement:
`runs/tarraco/2026-12-02/prepare-indexed-decision-86-compact-v3/case-00/`;
run: `runs/tarraco/2026-12-02/20261202T084712.039298Z_native-order-successor_08e004b4/`;
replay: `runs/tarraco/2026-12-02/20261202T085143.883395Z_native-successor-replay_809fe24c/`.

Decision 87 covered 55 legal roots, all independently forecast-replayed, and
used 6,914 prompt tokens. The model selected `adjust_tax_down`; its audited
800-tick delivery raised population 319 to 329 and food access 36 to 71.
Food stocks fell 1,300 to 600, treasury 5,939 to 5,910, and savings rose 73
to 81. Fountain access stayed 0, culture 40, prosperity 0 and favor 33.
Replay and the independent audit passed. This is delivered food-service and
population progress with a stock drawdown, not a victory or causal policy
finding:
`runs/tarraco/2026-12-02/prepare-indexed-decision-87-compact-v3/case-00/`;
run: `runs/tarraco/2026-12-02/20261202T092046.080299Z_native-order-successor_60219b83/`;
replay: `runs/tarraco/2026-12-02/20261202T092509.535601Z_native-successor-replay_0de78cc7/`.

Decision 88 passed full independent forecasts for 55 roots and used 6,861
prompt tokens. `expand_housing` passed delivery, replay and audit. Population
rose 329 to 343, food access 71 to 92, and native prosperity 0 to 4. Culture
stayed 40; fountain access stayed 0. Favor fell 33 to 31 and treasury fell
5,910 to 4,522, while savings rose 81 to 89. This is the first verified
delivered prosperity gain in this compact-v3 branch, alongside population and
food-service progress. It does not establish a causal prompt effect, a stable
policy, or a win:
`runs/tarraco/2026-12-02/prepare-indexed-decision-88-compact-v3/case-00/`;
run: `runs/tarraco/2026-12-02/20261202T095326.336642Z_native-order-successor_e42b7e0c/`;
replay: `runs/tarraco/2026-12-02/20261202T095754.241583Z_native-successor-replay_61f49e8b/`.

Decision 89 covered 56 legal roots, passed their independent 4,800-tick
forecast replay, and used 7,100 prompt tokens. The selected `expand_housing`
passed native delivery, replay and audit. Population rose 343 to 386; food
access rose 92 to 94; prosperity held at 4. Fountain access stayed 0. Treasury
fell 4,522 to 4,431, and blocked houses rose 52 to 57; savings rose 89 to 97.
This is a verified population increase with little service change and a larger
blocked-house count, not a win or stable-policy finding:
`runs/tarraco/2026-12-02/prepare-indexed-decision-89-compact-v3/case-00/`;
run: `runs/tarraco/2026-12-02/20261202T102629.465222Z_native-order-successor_cce77773/`;
replay: `runs/tarraco/2026-12-02/20261202T103058.249512Z_native-successor-replay_da38cec1/`.

Decision 90 prepared and independently forecast-replayed all 56 legal roots
from tick 77,600 (population 386). The compact-v3 indexed request used 7,461
prompt tokens and returned a schema-valid candidate index. `expand_housing`
passed delivery, independent replay and audit. Population rose 386 to 427 and
food access 94 to 122; prosperity held at 4 and culture at 40. Fountain access
remained 0, treasury fell 4,431 to 4,331, and savings rose 97 to 105. This is
delivered population and food-service progress with financial cost, not a win
or stable-policy finding:
`runs/tarraco/2026-12-02/prepare-indexed-decision-90-compact-v3/case-00/`;
run: `runs/tarraco/2026-12-02/20261202T110008.291713Z_native-order-successor_992c8c78/`;
replay: `runs/tarraco/2026-12-02/20261202T110507.321774Z_native-successor-replay_dfd64413/`.

Decision 91 prepared and independently replayed all 56 legal roots from tick
78,400 (population 427). The compact-v3 indexed request used 7,130 prompt
tokens and returned a schema-valid candidate index. `expand_housing` passed
native delivery, independent replay and audit. Population rose 427 to 465 and
food access 122 to 126; prosperity held at 4 and culture at 40. Fountain
access remained 0, treasury fell 4,331 to 4,229, and savings rose 105 to 113.
This is modest food-service progress with a treasury cost, not a win or
stable-policy finding:
`runs/tarraco/2026-12-02/prepare-indexed-decision-91-compact-v3/case-00/`;
run: `runs/tarraco/2026-12-02/20261202T113505.065370Z_native-order-successor_8af6263d/`;
replay: `runs/tarraco/2026-12-02/20261202T113930.393094Z_native-successor-replay_bdb12817/`.

Decision 92 prepared and independently replayed all 56 legal roots from tick
79,200 (population 465). The compact-v3 indexed request used 7,174 prompt
tokens and returned a schema-valid candidate index. `establish_water_supply_district_2`
passed native delivery, independent replay and audit. Fountain access rose from
0 to 52 residents; food access held at 126. Population fell 465 to 449, culture
held at 40 and prosperity at 4. Treasury fell 4,229 to 4,096, while savings
rose 113 to 121. This is the first delivered fountain coverage in this
continuation branch, with population and treasury costs; it is not a win or
stable-policy finding:
`runs/tarraco/2026-12-02/prepare-indexed-decision-92-compact-v3/case-00/`;
run: `runs/tarraco/2026-12-02/20261202T120906.699727Z_native-order-successor_5d3e6fa9/`;
replay: `runs/tarraco/2026-12-02/20261202T121336.650155Z_native-successor-replay_5f663661/`.

Decision 93 prepared and independently replayed all 56 legal roots from tick
80,000 (population 449). The compact-v3 indexed request used 7,127 prompt
tokens and returned a schema-valid candidate index. `send_modest_gift` passed
native delivery, independent replay and audit. Favor rose 31 to 34 while
population stayed 449, food access 126 and fountain access 52. Culture held at
40 and prosperity at 4. Treasury fell 4,096 to 4,060 and savings fell 121 to
94. This is delivered favor progress at a fiscal and personal-savings cost,
not a win or stable-policy finding:
`runs/tarraco/2026-12-02/prepare-indexed-decision-93-compact-v3/case-00/`;
run: `runs/tarraco/2026-12-02/20261202T124238.738711Z_native-order-successor_8745fd16/`;
replay: `runs/tarraco/2026-12-02/20261202T124714.888825Z_native-successor-replay_bc4c92fe/`.

Decision 94 prepared and independently replayed all 56 legal roots from tick
80,800 (population 449). The compact-v3 indexed request used 7,225 prompt
tokens and returned a schema-valid candidate index. `send_generous_gift` passed
native delivery, independent replay and audit. Favor rose 34 to 37 while
population stayed 449, food access 126 and fountain access 52. Culture held at
40 and prosperity at 4. Treasury fell 4,060 to 4,024, savings fell 94 to 29,
and food stocks fell 1,900 to 900. This is delivered favor progress with
substantial personal-savings and food-stock costs, not a win or stable-policy
finding:
`runs/tarraco/2026-12-02/prepare-indexed-decision-94-compact-v3/case-00/`;
run: `runs/tarraco/2026-12-02/20261202T131740.498698Z_native-order-successor_1ad28acb/`;
replay: `runs/tarraco/2026-12-02/20261202T132216.602881Z_native-successor-replay_5388fe0b/`.

Decision 95 prepared and independently replayed all 55 legal roots from tick
81,600 (population 449). The compact-v3 indexed request used 7,106 prompt
tokens and returned a schema-valid candidate index. `add_doctor_district_2`
passed native delivery, independent replay and audit. Health rose 42 to 44;
population stayed 449, food access 126, fountain access 52, favor 37, culture
40 and prosperity 4. Treasury fell 4,024 to 3,955, food stocks rose 900 to
2,100, and savings rose 29 to 37. This is delivered health progress with a
treasury cost, not a win or stable-policy finding:
`runs/tarraco/2026-12-02/prepare-indexed-decision-95-compact-v3/case-00/`;
run: `runs/tarraco/2026-12-02/20261202T135258.448237Z_native-order-successor_af4328d4/`;
replay: `runs/tarraco/2026-12-02/20261202T135736.091071Z_native-successor-replay_6343a92b/`.

Decision 96 prepared and independently replayed all 55 legal roots from tick
82,400 (population 449). The compact-v3 indexed request used 7,174 prompt
tokens and returned a schema-valid candidate index. `add_library_district_2`
passed native delivery, independent replay and audit. Health rose 44 to 46;
population stayed 449, food access 126, fountain access 52, favor 37, culture
40 and prosperity 4. Treasury fell 3,955 to 3,837, food stocks rose 2,100 to
2,200, and savings rose 37 to 45. This is delivered health progress with a
treasury cost, not a win or stable-policy finding:
`runs/tarraco/2026-12-02/prepare-indexed-decision-96-compact-v3/case-00/`;
run: `runs/tarraco/2026-12-02/20261202T142825.557964Z_native-order-successor_d2c37080/`;
replay: `runs/tarraco/2026-12-02/20261202T143249.797200Z_native-successor-replay_1956bcb8/`.

Decision 97 prepared and independently replayed all 55 legal roots from tick
83,200 (population 449). The compact-v3 indexed request used 6,982 prompt
tokens and returned a schema-valid candidate index. `add_forum_district_2`
passed native delivery, independent replay and audit. Culture rose 40 to 60,
clearing Tarraco's culture target of 45. Health rose 46 to 48; population
stayed 449, food access 126, fountain access 52, favor 37 and prosperity 4.
Treasury fell 3,837 to 3,724, food stocks fell 2,200 to 1,300, and savings
rose 45 to 53. This is a verified victory-condition milestone, but the
campaign remains un-won and other targets remain unmet:
`runs/tarraco/2026-12-02/prepare-indexed-decision-97-compact-v3/case-00/`;
run: `runs/tarraco/2026-12-02/20261202T150324.766874Z_native-order-successor_9e07aeaa/`;
replay: `runs/tarraco/2026-12-02/20261202T150853.093341Z_native-successor-replay_3837a55a/`.

Decision 98 prepared and independently replayed all 55 legal roots from tick
84,000 (population 449). The compact-v3 indexed request used 6,894 prompt
tokens and returned a schema-valid candidate index. `landscape_district_1`
passed native delivery, independent replay and audit. Culture held at 60,
above its target of 45, and health rose 48 to 50. Blocked houses fell 66 to 58.
Population fell 449 to 419; food access stayed 126, fountain access 52, favor
37 and prosperity 4. Treasury fell 3,724 to 3,641, while food stocks rose
1,300 to 1,400 and savings rose 53 to 61. The culture milestone held, but the
population loss is a material setback and the campaign remains un-won:
`runs/tarraco/2026-12-02/prepare-indexed-decision-98-compact-v3/case-00/`;
run: `runs/tarraco/2026-12-02/20261202T165219.822329Z_native-order-successor_10d2d87b/`;
replay: `runs/tarraco/2026-12-02/20261202T165704.432189Z_native-successor-replay_d31034a3/`.

Decision 99 prepared and independently replayed all 55 legal roots from tick
84,800 (population 419). The compact-v3 indexed request used 6,956 prompt
tokens and returned a schema-valid candidate index. `protect_farm_40_prefecture`
passed native delivery, independent replay and audit. However, farm workers
fell 20 to 14 and population fell 419 to 415. Health rose 50 to 52, food stocks
rose 1,400 to 2,400, and savings rose 61 to 69; treasury fell 3,641 to 3,577.
Culture held at 60; food access held at 126 and fountain access at 52. This
delivery did not preserve staffing, and the campaign remains un-won:
`runs/tarraco/2026-12-02/prepare-indexed-decision-99-compact-v3/case-00/`;
run: `runs/tarraco/2026-12-02/20261202T172813.265895Z_native-order-successor_70698cca/`;
replay: `runs/tarraco/2026-12-02/20261202T173247.864853Z_native-successor-replay_20756b43/`.

Decision 100 prepared and independently replayed all 56 legal roots from tick
85,600 (population 415). The compact-v3 indexed request used 6,928 prompt
tokens and returned a schema-valid candidate index. `landscape_district_1`
passed native delivery, independent replay and audit. Population rose 415 to
427, farm workers recovered 14 to 20, and fountain access rose 52 to 60.
Culture held at 60. Prosperity fell 4 to 2, favor 37 to 35, and health 52 to
50. Food access held at 126, treasury fell 3,577 to 3,513, and food stocks
rose 2,400 to 2,600. The farm-staffing and fountain gains came with rating and
treasury costs; the campaign remains un-won:
`runs/tarraco/2026-12-02/prepare-indexed-decision-100-compact-v3/case-00/`;
run: `runs/tarraco/2026-12-02/20261202T180518.073888Z_native-order-successor_bd156b60/`;
replay: `runs/tarraco/2026-12-02/20261202T181004.261391Z_native-successor-replay_091de986/`.

Decision 101 prepared and independently replayed all 55 legal roots from tick
86,400 (population 427). The compact-v3 indexed request used 6,813 prompt
tokens and returned schema-valid candidate index 48. `add_actor_colony_district_0`
passed native delivery, independent replay and audit. Population, culture,
prosperity, favor, food access and fountain access held; health fell 50 to 48.
Covered population rose 252 to 291, while treasury fell 3,513 to 3,415 and food
stocks fell 2,600 to 1,600. Personal savings rose 77 to 85. This service
coverage gain came with health and resource costs; the campaign remains un-won:
`runs/tarraco/2026-12-02/prepare-indexed-decision-101-compact-v3/case-00/`;
run: `runs/tarraco/2026-12-02/20261202T184137.582574Z_native-order-successor_71ef6d41/`;
replay: `runs/tarraco/2026-12-02/20261202T184617.586913Z_native-successor-replay_355dca93/`.

Decision 102 prepared and independently replayed all 55 legal roots from tick
87,200 (population 427). The compact-v3 indexed request used 6,875 prompt
tokens and returned schema-valid candidate index 25. `landscape_district_3`
passed native delivery, independent replay and audit. Population, culture,
prosperity, favor, health, food access and fountain access held. Covered
population fell 291 to 268, while treasury fell 3,415 to 3,329. Food stocks
rose 1,600 to 1,800 and personal savings rose 85 to 93. This landscape choice
reduced covered population despite stable headline metrics; the campaign
remains un-won:
`runs/tarraco/2026-12-02/prepare-indexed-decision-102-compact-v3/case-00/`;
run: `runs/tarraco/2026-12-02/20261202T191906.685115Z_native-order-successor_8d4108ef/`;
replay: `runs/tarraco/2026-12-02/20261202T192348.011665Z_native-successor-replay_fc2e21f1/`.

Decision 103 prepared and independently replayed all 55 legal roots from tick
88,000 (population 427). The compact-v3 indexed request used 6,818 prompt
tokens and returned schema-valid candidate index 10. `adjust_wages_down`
passed native delivery, independent replay and audit. Population, culture,
prosperity, health, and fountain access held. Food access rose 126 to 140,
covered population rose 268 to 318, and food stocks rose 1,800 to 1,900.
Personal savings rose 93 to 101. Favor fell 35 to 30 and treasury fell 3,329
to 3,296. The delivered service and coverage gains came with lower favor and
treasury; the campaign remains un-won:
`runs/tarraco/2026-12-02/prepare-indexed-decision-103-compact-v3/case-00/`;
run: `runs/tarraco/2026-12-02/20261202T195553.817327Z_native-order-successor_6be45df1/`;
replay: `runs/tarraco/2026-12-02/20261202T200039.948282Z_native-successor-replay_9bb026dd/`.

Decision 104 prepared and independently replayed all 55 legal roots from tick
88,800 (population 427). The compact-v3 indexed request used 7,062 prompt
tokens and returned schema-valid candidate index 10. `adjust_wages_up` passed
native delivery, independent replay and audit. Population, culture,
prosperity, favor, food access and fountain access held; health rose 48 to 50.
Covered population held at 318. Food stocks rose 1,900 to 2,100 and personal
savings rose 101 to 109, while treasury fell 3,296 to 3,262. This recovered
health after D103's wage adjustment, with a treasury cost; the campaign
remains un-won:
`runs/tarraco/2026-12-02/prepare-indexed-decision-104-compact-v3/case-00/`;
run: `runs/tarraco/2026-12-02/20261202T203322.087426Z_native-order-successor_5a94f275/`;
replay: `runs/tarraco/2026-12-02/20261202T203810.256458Z_native-successor-replay_38c62882/`.

Decision 105 prepared and independently replayed all 55 legal roots from tick
89,600 (population 427). The compact-v3 indexed request used 7,008 prompt
tokens and returned schema-valid candidate index 30. `add_granary_district_2`
passed native delivery, independent replay and audit. Health rose 50 to 52 and
food stocks rose 2,100 to 2,200; food access held at 140. Population fell 427
to 422, farm workers fell 20 to 14, and covered population fell 318 to 247.
Favor fell 30 to 27 and treasury fell 3,262 to 3,119; savings rose 109 to 117.
The health and stock gains came with staffing, coverage, population and finance
losses; the campaign remains un-won:
`runs/tarraco/2026-12-02/prepare-indexed-decision-105-compact-v3/case-00/`;
run: `runs/tarraco/2026-12-02/20261202T210850.106142Z_native-order-successor_eb16fbbf/`;
replay: `runs/tarraco/2026-12-02/20261202T211328.521359Z_native-successor-replay_255ee28e/`.

Decision 106 prepared and independently replayed all 55 legal roots from tick
90,400 (population 422). The compact-v3 indexed request used 7,411 prompt
tokens and returned schema-valid candidate index 22. `add_actor_colony_district_2`
passed native delivery, independent replay and audit. Population, culture,
prosperity, favor, food access, fountain access and farm workers held. Health
rose 52 to 54 and food stocks rose 2,200 to 2,400; savings rose 117 to 125.
Covered population fell 247 to 169 and treasury fell 3,119 to 3,012. This
health and stock gain came with a large coverage and treasury loss; no victory
metric advanced and the campaign remains un-won:
`runs/tarraco/2026-12-02/prepare-indexed-decision-106-compact-v3/case-00/`;
run: `runs/tarraco/2026-12-02/20261202T214613.361998Z_native-order-successor_87f737ea/`;
replay: `runs/tarraco/2026-12-02/20261202T215057.574290Z_native-successor-replay_8b154090/`.

Decision 107 prepared and independently replayed all 55 legal roots from tick
91,200 (population 422). The compact-v3 indexed request used 7,381 prompt
tokens and returned schema-valid candidate index 4. `send_generous_gift` passed
native delivery, independent replay and audit. Population, culture, prosperity,
food access, fountain access and farm workers held. Favor rose 27 to 32, health
rose 54 to 56, and covered population rose 169 to 233. Personal savings fell
125 to 52, food stocks fell 2,400 to 2,300, and treasury fell 3,012 to 2,975.
The favor and service gains came with a large savings cost; the campaign
remains un-won:
`runs/tarraco/2026-12-02/prepare-indexed-decision-107-compact-v3/case-00/`;
run: `runs/tarraco/2026-12-02/20261202T222351.570858Z_native-order-successor_ddae27ae/`;
replay: `runs/tarraco/2026-12-02/20261202T222845.930903Z_native-successor-replay_61b74ecf/`.

Decision 108 prepared and independently replayed all 54 legal roots from tick
92,000 (population 422). The compact-v3 indexed request used 7,178 prompt
tokens and returned schema-valid candidate index 18. `add_theater_district_2`
passed native delivery, independent replay and audit. Population, culture,
prosperity, favor, food access, fountain access and farm workers held. Health
rose 56 to 58 and covered population rose 233 to 313. Savings rose 52 to 60,
while treasury fell 2,975 to 2,868. Culture was already above target and did
not advance; the coverage and health gains came with a treasury cost, and the
campaign remains un-won:
`runs/tarraco/2026-12-02/prepare-indexed-decision-108-compact-v3/case-00/`;
run: `runs/tarraco/2026-12-02/20261202T230135.556019Z_native-order-successor_ffd798b2/`;
replay: `runs/tarraco/2026-12-02/20261202T230641.598737Z_native-successor-replay_a111ea6f/`.

Decision 109 prepared and independently replayed all 54 legal roots from tick
92,800 (population 422). The compact-v3 indexed request used 6,536 prompt
tokens and returned schema-valid candidate index 1. `adjust_wages_down` passed
native delivery, independent replay and audit. Health rose 58 to 60, food
stocks rose 2,300 to 2,400, savings rose 60 to 68, and farm workers rose 14
to 16. Population fell 422 to 415, food access fell 140 to 133, and covered
population fell 313 to 306. Treasury fell 2,868 to 2,835; favor and fountain
access held. This mixed service and staffing outcome includes population and
food-coverage losses; the campaign remains un-won:
`runs/tarraco/2026-12-02/prepare-indexed-decision-109-compact-v3/case-00/`;
run: `runs/tarraco/2026-12-02/20261202T233805.631706Z_native-order-successor_506a0224/`;
replay: `runs/tarraco/2026-12-02/20261202T234247.820601Z_native-successor-replay_84c638cc/`.

Decision 110 prepared and independently replayed all 55 legal roots from tick
93,600 (population 415). The compact-v3 indexed request used 6,624 prompt
tokens and returned schema-valid candidate index 4. `adjust_wages_up` passed
native delivery, independent replay and audit. Population, culture, prosperity,
favor, food access, fountain access and farm workers held. Health rose 60 to
62 and food stocks rose 2,400 to 2,600. Covered population fell 306 to 190,
treasury fell 2,835 to 2,797, and personal savings rose 68 to 76. This wage
adjustment kept staffing and food access stable while coverage fell; the
campaign remains un-won:
`runs/tarraco/2026-12-02/prepare-indexed-decision-110-compact-v3/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T001626.792702Z_native-order-successor_a508b1a8/`;
replay: `runs/tarraco/2026-12-03/20261203T002137.653644Z_native-successor-replay_08a0f5c3/`.

Decision 111 prepared and independently replayed all 55 legal roots from tick
94,400 (population 415); all forecast branches verified and rollback checks
passed. The compact-v3 indexed request used 6,629 prompt tokens and returned
schema-valid candidate index 21, `add_temple_district_2`. Native delivery,
independent replay and audit passed. Population, culture, prosperity, favor,
food access, fountain access and farm workers held. Covered population rose
190 to 279, while health fell 62 to 60, food stocks fell 2,600 to 1,900,
treasury fell 2,797 to 2,708, and savings rose 76 to 84. This improved service
coverage while drawing down food stocks and treasury; the campaign remains
un-won:
`runs/tarraco/2026-12-03/prepare-indexed-decision-111-compact-v3/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T005546.548421Z_native-order-successor_2c5706ee/`;
replay: `runs/tarraco/2026-12-03/20261203T010033.072991Z_native-successor-replay_641afea5/`.

Decision 112 prepared and independently replayed all 55 legal roots from tick
95,200 (population 415); all 4,800-tick forecast branches and rollback checks
passed. The compact-v3 indexed request used 6,435 prompt tokens and returned
schema-valid candidate index 54, `send_generous_gift`. Native delivery,
independent replay through tick 96,000 and audit passed. Covered population
rose 279 to 301 and food stocks rose 1,900 to 2,100. Population fell 415 to
410, prosperity 2 to 0, favor 32 to 31, health 60 to 58, savings 84 to 21,
and treasury 2,708 to 2,675; food access, fountain access and culture held.
This service increase coincided with losses in population, prosperity, health,
favor and savings; the campaign remains un-won. The first launch stopped before
model dispatch because the canonical environment lacked the pinned client
packages; after restoring the exact D111-recorded versions, the single-call
run completed:
`runs/tarraco/2026-12-03/20261203T011555.270148Z_native-order-successor_d5d4a007/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T011555.270148Z_native-order-successor_d5d4a007/`;
replay: `runs/tarraco/2026-12-03/20261203T015004.005667Z_native-successor-replay_dbd10aef/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T011749.023856Z_native-order-forecast-replay_335d9442/`.

Decision 113 prepared and independently replayed all 53 legal roots from tick
96,000 (population 410); all 4,800-tick forecast branches and rollback checks
passed. The compact-v3 indexed request used 6,250 prompt tokens and returned
schema-valid candidate index 47, `adjust_wages_down`. Native delivery,
independent replay through tick 96,800 and audit passed. Food stocks rose
2,100 to 2,900 and personal savings rose 21 to 29. Population fell 410 to 405,
covered population fell 301 to 201, health fell 58 to 56, farm workers fell
15 to 14, and treasury fell 2,675 to 2,639. Culture, prosperity, favor, food
access and fountain access held. The wage adjustment replenished food stocks
and savings while coverage and population declined; the campaign remains
un-won:
`runs/tarraco/2026-12-03/20261203T015542.224190Z_native-order-successor_e3e5bbe1/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T015542.224190Z_native-order-successor_e3e5bbe1/`;
replay: `runs/tarraco/2026-12-03/20261203T022843.168917Z_native-successor-replay_b638d9f4/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T015735.459293Z_native-order-forecast-replay_18714d16/`.

Decision 114 prepared and independently replayed all 54 legal roots from tick
96,800 (population 405); all 4,800-tick forecast branches and rollback checks
passed. The compact-v3 indexed request used 6,341 prompt tokens and returned
schema-valid candidate index 51, `expand_housing`. Native delivery,
independent replay through tick 97,600 and audit passed. Population, culture,
prosperity, favor, food access, fountain access, coverage and farm workers
held. Savings rose 29 to 37, while treasury fell 2,639 to 2,544, food stocks
fell 2,900 to 1,500, and health fell 56 to 54. The housing expansion kept
population and coverage steady over this interval while drawing down food
stocks and treasury; the campaign remains un-won:
`runs/tarraco/2026-12-03/20261203T023328.879793Z_native-order-successor_e89c7c10/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T023328.879793Z_native-order-successor_e89c7c10/`;
replay: `runs/tarraco/2026-12-03/20261203T030651.993503Z_native-successor-replay_cbdcdbd1/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T023521.574282Z_native-order-forecast-replay_13f14333/`.

Decision 115 prepared and independently replayed all 53 legal roots from tick
97,600 (population 405); all 4,800-tick forecast branches and rollback checks
passed. The compact-v3 indexed request used 6,697 prompt tokens and returned
schema-valid candidate index 34, `add_forum_district_0`. Native delivery,
independent replay through tick 98,400 and audit passed. Food stocks rose 1,500
to 1,600 and personal savings rose 37 to 45. Population fell 405 to 390,
covered population fell 201 to 141, health fell 54 to 42, and treasury fell
2,544 to 2,421; farm workers, culture, prosperity, favor, food access and
fountain access held. The forum action increased food stocks slightly while
population, coverage and health dropped; the campaign remains un-won:
`runs/tarraco/2026-12-03/20261203T031145.880500Z_native-order-successor_e1355ee4/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T031145.880500Z_native-order-successor_e1355ee4/`;
replay: `runs/tarraco/2026-12-03/20261203T034322.458592Z_native-successor-replay_b47429e8/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T031333.110969Z_native-order-forecast-replay_5b0f1bb3/`.

Decision 116 prepared and independently replayed all 55 legal roots from tick
98,400 (population 390); all 4,800-tick forecast branches and rollback checks
passed. The compact-v3 indexed request used 7,127 prompt tokens and returned
schema-valid candidate index 44, `house_farm_workers_98`. Native delivery,
independent replay through tick 99,200 and audit passed. Covered population
rose 141 to 229 and health rose 42 to 44. Population fell 390 to 342, farm
workers fell 14 to 13, food stocks fell 1,600 to 1,100, and treasury fell
2,421 to 2,128; savings rose 45 to 53. Culture, prosperity, favor, food access
and fountain access held. The farm-worker housing action restored some service
coverage and health while population fell sharply and stocks and treasury were
spent; the campaign remains un-won:
`runs/tarraco/2026-12-03/20261203T034809.769266Z_native-order-successor_f764d10a/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T034809.769266Z_native-order-successor_f764d10a/`;
replay: `runs/tarraco/2026-12-03/20261203T042132.614802Z_native-successor-replay_a5fe1c24/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T035004.718499Z_native-order-forecast-replay_45ae1f15/`.

Decision 117 prepared and independently replayed all 53 legal roots from tick
99,200 (population 342); all 4,800-tick forecast branches and rollback checks
passed. The compact-v3 indexed request used 7,034 prompt tokens and returned
schema-valid candidate index 45, `adjust_wages_up`. Native delivery,
independent replay through tick 100,000 and audit passed. Health rose 44 to 46,
food stocks rose 1,100 to 1,200, savings rose 53 to 61, and treasury fell
2,128 to 2,102. Population fell 342 to 294, farm workers fell 13 to 10, and
covered population fell 229 to 225; culture, prosperity, favor, food access
and fountain access held. The wage adjustment improved health and stocks
slightly while population and farm staffing fell sharply; the campaign remains
un-won:
`runs/tarraco/2026-12-03/20261203T042615.739176Z_native-order-successor_4d64b395/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T042615.739176Z_native-order-successor_4d64b395/`;
replay: `runs/tarraco/2026-12-03/20261203T050015.998251Z_native-successor-replay_fcadee25/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T042811.996575Z_native-order-forecast-replay_4a29ae65/`.

Decision 118 prepared and independently replayed all 53 legal roots from tick
100,000 (population 294); all 4,800-tick forecast branches and rollback checks
passed. The compact-v3 indexed request used 7,086 prompt tokens and returned
schema-valid candidate index 40, `expand_housing`. Native delivery,
independent replay through tick 100,800 and audit passed. Health rose 46 to 48,
food stocks rose 1,200 to 1,300, and savings rose 61 to 69. Population fell
294 to 288, covered population fell 225 to 201, farm workers fell 10 to 9, and
treasury fell 2,102 to 2,013; culture, prosperity, favor, food access and
fountain access held. The housing action improved health slightly but did not
reverse population or coverage losses; the campaign remains un-won:
`runs/tarraco/2026-12-03/20261203T050503.758465Z_native-order-successor_becb1a6f/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T050503.758465Z_native-order-successor_becb1a6f/`;
replay: `runs/tarraco/2026-12-03/20261203T053908.958254Z_native-successor-replay_9c3d2fb4/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T050700.811691Z_native-order-forecast-replay_c93235db/`.

Decision 119 prepared and independently replayed all 54 legal roots from tick
100,800 (population 288); all 4,800-tick forecast branches and rollback checks
passed. The compact-v3 indexed request used 7,502 prompt tokens and returned
schema-valid candidate index 6, `add_actor_colony_district_2`. Native delivery,
independent replay through tick 101,600 and audit passed. Population rose 288
to 322, residents with food 133 to 138, covered population 201 to 236, health
48 to 50, food stocks 1,300 to 1,500, savings 69 to 77, and farm workers 9 to
10. Treasury fell 2,013 to 1,929; culture, prosperity, favor and fountain
access held. This is a broad service and population recovery over one delivery,
with a treasury cost; the campaign remains un-won:
`runs/tarraco/2026-12-03/20261203T054401.553554Z_native-order-successor_c306bd87/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T054401.553554Z_native-order-successor_c306bd87/`;
replay: `runs/tarraco/2026-12-03/20261203T061909.280319Z_native-successor-replay_5accfa31/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T054601.638028Z_native-order-forecast-replay_517b264f/`.

Decision 120 prepared and independently replayed all 54 legal roots from tick
101,600 (population 322); every 4,800-tick branch and rollback check passed.
The compact-v3 request used 7,330 prompt tokens, below the strict 7,808-token
gate, and returned schema-valid candidate index 41, `expand_housing`. Native
delivery of 800 ticks, independent replay through tick 102,400 and the audit
passed. Population rose 322 to 392, food access 138 to 142, fountain access 60
to 69, health 50 to 52, savings 77 to 85, and food stocks 1,500 to 1,700.
Covered population fell 236 to 148, treasury fell 1,929 to 1,824, and farm
workers rose 10 to 17. Culture 60, prosperity 0 and favor 31 held; the campaign
remains un-won. This is a large short-term population gain with mixed service,
staffing and finance movement; selection stability and whole-policy
improvement remain unestablished. Prepared case:
`runs/tarraco/2026-12-03/20261203T062407.659973Z_native-order-successor_d11f7ede/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T062407.659973Z_native-order-successor_d11f7ede/`;
replay: `runs/tarraco/2026-12-03/20261203T065940.162262Z_native-successor-replay_f51d97c6/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T062605.956935Z_native-order-forecast-replay_5dcaf6c2/`.

Decision 121 prepared and independently replayed all 46 legal roots from tick
102,400 (population 392); every 4,800-tick branch and rollback check passed.
The compact-v3 request used 6,473 prompt tokens and returned schema-valid
candidate index 16, `expand_housing`. Native delivery of 800 ticks, independent
replay through tick 103,200 and the audit passed. Population rose 392 to 471,
food access 142 to 147, health 52 to 54, savings 85 to 93, food stocks 1,700 to
2,500, and farm workers 17 to 20. Fountain access held at 69; covered population
fell 148 to 146, and treasury fell 1,824 to 1,716. Culture 60, prosperity 0 and
favor 31 held; the campaign remains un-won. This is a second consecutive
large population gain from housing expansion, with food stocks rising but
service coverage and treasury slipping. It does not establish selector
stability or whole-policy improvement. Prepared case:
`runs/tarraco/2026-12-03/20261203T070647.299063Z_native-order-successor_2e944a1f/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T070647.299063Z_native-order-successor_2e944a1f/`;
replay: `runs/tarraco/2026-12-03/20261203T073741.847767Z_native-successor-replay_06e2cf4b/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T070837.032747Z_native-order-forecast-replay_671cc54a/`.

Decision 122 prepared and independently replayed all 54 legal roots from tick
103,200 (population 471); every 4,800-tick branch and rollback check passed.
Two compact-v3 requests, with rotated and native root presentation, each used
7,819 prompt tokens and were rejected by the unchanged 7,808-token gate; neither
delivered an action. Reusing the certified forecast package, the base indexed
request with all 54 roots and no presentation delta tables used 5,714 tokens
and returned schema-valid candidate index 1, `send_generous_gift`. Its 800-tick
delivery, matching independent replay through tick 104,000 and full evidence
audit passed. Population rose 471 to 528, covered population 146 to 222, and
favor 31 to 32. Residents with food fell 147 to 134, savings 93 to 28, treasury
1,716 to 1,666, and health 54 to 52; food stocks 2,500, fountain access 69 and
farm workers 20 held. Culture 60 and prosperity 0 held; the campaign remains
un-won. This is a mixed one-decision result. The presentation delta view caused
a real headroom limit at this state; the base indexed schema retained the full
legal domain and cleared the gate, without establishing selector stability or
whole-policy improvement. Failed requests and successful prepared case:
`runs/tarraco/2026-12-03/20261203T074227.128847Z_native-order-successor_cde94354/case-00/`;
first rejected run: `runs/tarraco/2026-12-03/20261203T074227.128847Z_native-order-successor_cde94354/`;
native-order retry (rejected before dispatch because the prior model placement
had not unloaded): `runs/tarraco/2026-12-03/20261203T081857.389136Z_native-order-successor_24a31b5f/`;
successful run: `runs/tarraco/2026-12-03/20261203T083534.763794Z_native-order-successor_dc5d9983/`;
replay: `runs/tarraco/2026-12-03/20261203T084235.608491Z_native-successor-replay_41140ffd/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T074424.977556Z_native-order-forecast-replay_aa3f9d90/`.

Decision 123 prepared and independently replayed all 53 legal roots from tick
104,000 (population 528); every 4,800-tick branch and rollback check passed.
The base indexed request used 5,944 prompt tokens and returned schema-valid
candidate index 1, `send_modest_gift`. Native delivery of 800 ticks, matching
independent replay through tick 104,800 and the audit passed. Population rose
528 to 557; residents with food rose 134 to 188; covered population rose 222 to
279; and max house level advanced from 2 to 3. Food stocks fell 2,500 to 2,400,
health 52 to 50, savings 28 to 13 and treasury 1,666 to 1,613. Favor remained
32, fountain access 69 and farm workers 20. Culture 60 and prosperity 0 held;
the campaign remains un-won. This is notable service and housing evolution in
one delivery with financial, stock and health costs; stability and whole-policy
improvement remain unestablished. Prepared case:
`runs/tarraco/2026-12-03/20261203T085353.708888Z_native-order-successor_8f80815d/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T085353.708888Z_native-order-successor_8f80815d/`;
replay: `runs/tarraco/2026-12-03/20261203T092914.834643Z_native-successor-replay_6a9d3591/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T085549.701445Z_native-order-forecast-replay_6bc40dc0/`.

Decision 124 prepared and independently replayed all 52 legal roots from tick
104,800 (population 557); every 4,800-tick branch and rollback check passed.
The base indexed request used 5,457 prompt tokens and returned schema-valid
candidate index 12, `add_granary_district_3`. Native delivery of 800 ticks,
matching independent replay through tick 105,600 and audit passed. Population
rose 557 to 585, residents with food 188 to 211, and covered population 279 to
352. Food stocks fell 2,400 to 1,000, treasury 1,613 to 1,458, favor 32 to 30,
and health 50 to 49. Savings rose 13 to 21; fountain access 69, farm workers
20, and max house level 3 held. Culture 60 and prosperity 0 held; the campaign
remains un-won. The improved food and service counts came with a sharp stock
and fiscal decrease. This single step does not establish selector stability or
whole-policy improvement. Prepared case:
`runs/tarraco/2026-12-03/20261203T093411.529476Z_native-order-successor_564290fa/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T093411.529476Z_native-order-successor_564290fa/`;
replay: `runs/tarraco/2026-12-03/20261203T100855.662088Z_native-successor-replay_97f6ecaa/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T093607.633333Z_native-order-forecast-replay_c9577d9b/`.

Decision 125 prepared and independently replayed all 52 legal roots from tick
105,600 (population 585); every 4,800-tick branch and rollback check passed.
The base indexed request used 5,540 prompt tokens and returned schema-valid
candidate index 12, `add_granary_district_3`, repeating D124's root. Native
delivery of 800 ticks, matching independent replay through tick 106,400 and
audit passed. Population rose 585 to 593, residents with food 211 to 219, food
stocks 1,000 to 1,700, and savings 21 to 29. Covered population fell 352 to 305,
treasury 1,458 to 1,305, health 49 to 47 and farm workers 20 to 17. Favor 30,
fountain access 69, max house level 3, culture 60 and prosperity 0 held; the
campaign remains un-won. The repeat action restored some stocks and food access
but lost service coverage, staffing and treasury. Stability and whole-policy
improvement remain unestablished. Prepared case:
`runs/tarraco/2026-12-03/20261203T101351.289710Z_native-order-successor_e5a3f8e9/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T101351.289710Z_native-order-successor_e5a3f8e9/`;
replay: `runs/tarraco/2026-12-03/20261203T104856.058209Z_native-successor-replay_b030318e/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T101545.983352Z_native-order-forecast-replay_58eaae10/`.

Decision 126 prepared and independently replayed all 53 legal roots from tick
106,400 (population 593); every 4,800-tick branch and rollback check passed.
The base indexed request used 5,781 prompt tokens and returned schema-valid
candidate index 1, `send_modest_gift`. Native delivery of 800 ticks, matching
independent replay through tick 107,200 and audit passed. Population rose 593
to 597 and farm workers 17 to 18, while residents with food fell 219 to 209,
covered population 305 to 291, food stocks 1,700 to 1,600, savings 29 to 14,
treasury 1,305 to 1,251 and health 47 to 45. Favor 30, fountain access 69 and
max house level 3 held. Culture 60 and prosperity 0 held; the campaign remains
un-won. The repeated modest gift preserved favor but did not stop the service,
stock and finance declines. Stability and whole-policy improvement remain
unestablished. Prepared case:
`runs/tarraco/2026-12-03/20261203T105415.165022Z_native-order-successor_4c00b11a/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T105415.165022Z_native-order-successor_4c00b11a/`;
replay: `runs/tarraco/2026-12-03/20261203T113006.820519Z_native-successor-replay_08a090a4/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T105611.190459Z_native-order-forecast-replay_95540126/`.

Decision 127 prepared and independently replayed all 52 legal roots from tick
107,200 (population 597); every 4,800-tick branch and rollback check passed.
The base indexed request used 5,852 prompt tokens and returned schema-valid
candidate index 12, `add_granary_district_3`, repeating the D125 root. Native
delivery of 800 ticks, matching independent replay through tick 108,000 and
audit passed. Population fell 597 to 593 and covered population 291 to 261;
treasury fell 1,251 to 1,090. Residents with food held at 209, while food stocks
rose 1,600 to 1,700, savings 14 to 22, health 45 to 47, and farm workers 18 to
19. Favor 30, fountain access 69 and max house level 3 held. Culture 60 and
prosperity 0 held; the campaign remains un-won. This is a repeat-root service
tradeoff with no population gain and a large treasury cost. Stability and
whole-policy improvement remain unestablished. Prepared case:
`runs/tarraco/2026-12-03/20261203T113533.309312Z_native-order-successor_d9b217b3/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T113533.309312Z_native-order-successor_d9b217b3/`;
replay: `runs/tarraco/2026-12-03/20261203T121134.241111Z_native-successor-replay_d67505b5/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T113730.243323Z_native-order-forecast-replay_375a01f4/`.

Decision 128 prepared and independently replayed all 53 legal roots from tick
108,000 (population 593); every 4,800-tick branch and rollback check passed.
The base indexed request used 6,011 prompt tokens and returned schema-valid
candidate index 1, `send_modest_gift`. Native delivery of 800 ticks, matching
independent replay through tick 108,800 and audit passed. Population held at
593; residents with food rose 209 to 223, covered population 261 to 266, health
47 to 48, and farm workers 19 to 20. Food stocks fell 1,700 to 800, savings 22
to 8 and treasury 1,090 to 1,035. Favor 30, fountain access 69, and max house
level 3 held. Culture 60 and prosperity 0 held; the campaign remains un-won.
Service counts improved slightly alongside a large food-stock drawdown; this
does not establish selector stability or whole-policy improvement. Prepared
case: `runs/tarraco/2026-12-03/20261203T121619.541855Z_native-order-successor_d772d9c8/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T121619.541855Z_native-order-successor_d772d9c8/`;
replay: `runs/tarraco/2026-12-03/20261203T125323.017977Z_native-successor-replay_ce67a0f9/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T121816.015776Z_native-order-forecast-replay_7a4b7068/`.

Decision 129 prepared and independently replayed all 52 legal roots from tick
108,800 (population 593); every 4,800-tick branch and rollback check passed.
The base indexed request used 5,738 prompt tokens and returned schema-valid
candidate index 1, `adjust_wages_down`. Native delivery of 800 ticks, matching
independent replay through tick 109,600 and audit passed. Population 593,
residents with food 223, health 48 and fountain access 69 held. Covered
population rose 266 to 352 and food stocks 800 to 1,100; savings rose 8 to 16.
Farm workers fell 20 to 17, favor 30 to 25, and treasury 1,035 to 986. Culture
60, prosperity 0 and max house level 3 held; the campaign remains un-won. The
large coverage change is notable but does not by itself establish durable
service improvement or a winning policy. Prepared case:
`runs/tarraco/2026-12-03/20261203T125829.008764Z_native-order-successor_b2230bad/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T125829.008764Z_native-order-successor_b2230bad/`;
replay: `runs/tarraco/2026-12-03/20261203T133408.046894Z_native-successor-replay_131993f3/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T130022.675201Z_native-order-forecast-replay_a289a006/`.

Decision 130 prepared and independently replayed all 52 legal roots from tick
109,600 (population 593); every 4,800-tick branch and rollback check passed.
The base indexed request used 5,826 prompt tokens and returned schema-valid
candidate index 1, `adjust_wages_down`. Native delivery of 800 ticks, matching
independent replay through tick 110,400 and audit passed. Population rose 593
to 595 and residents with food 223 to 225; covered population rose 352 to 387
and food stocks 1,100 to 1,300. Savings rose 16 to 24 while treasury fell 986
to 940; farm workers fell 17 to 15. Health 48, favor 25, fountain access 69,
culture 60, prosperity 0 and max house level 3 held. The campaign remains
un-won. Coverage and food stocks rose again while farm staffing and treasury
declined; two checkpoints do not establish durable service improvement or
selector stability. Prepared case:
`runs/tarraco/2026-12-03/20261203T133852.510094Z_native-order-successor_b23eb76a/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T133852.510094Z_native-order-successor_b23eb76a/`;
replay: `runs/tarraco/2026-12-03/20261203T141527.997717Z_native-successor-replay_9cdca297/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T134049.434225Z_native-order-forecast-replay_ac723f2c/`.

Decision 131 prepared and independently replayed all 53 legal roots from tick
110,400 (population 595); every 4,800-tick branch and rollback check passed.
The base indexed request used 5,896 prompt tokens and returned schema-valid
candidate index 1, `send_modest_gift`. Native delivery of 800 ticks, matching
independent replay through tick 111,200 and audit passed. Population rose 595
to 597 and residents with food 225 to 227; farm workers rose 15 to 18.
Covered population fell 387 to 375, food stocks 1,300 to 900, savings 24 to 9,
and treasury 940 to 893. Health 48, favor 25, fountain access 69, culture 60,
prosperity 0 and max house level 3 held. The campaign remains un-won. The
coverage and stock increases at D129-D130 did not persist through this gift
step; population and food access rose slightly while coverage, reserves and
treasury declined. No durable service or whole-policy improvement is
established. Prepared case:
`runs/tarraco/2026-12-03/20261203T142218.422554Z_native-order-successor_d0c81d50/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T142218.422554Z_native-order-successor_d0c81d50/`;
replay: `runs/tarraco/2026-12-03/20261203T145931.688664Z_native-successor-replay_4a01f558/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T142418.592248Z_native-order-forecast-replay_51ad2b25/`.

Decision 132 prepared and independently replayed all 52 legal roots from tick
111,200 (population 597); every 4,800-tick branch and rollback check passed.
The base indexed request used 5,900 prompt tokens and returned schema-valid
candidate index 1, `adjust_wages_down`. Native delivery of 800 ticks, matching
independent replay through tick 112,000 and audit passed. Population 597,
residents with food 227, health 48 and fountain access 69 held. Covered
population rose 375 to 409 and food stocks 900 to 1,400; savings rose 9 to 17.
Farm workers fell 18 to 15 and treasury fell 893 to 850. Favor 25, culture 60,
prosperity 0 and max house level 3 held. The campaign remains un-won. This
reverses D131's coverage and stock declines, but also continues the decline in
farm staffing and treasury; repeated one-step reversals do not establish a
durable service gain or whole-policy improvement. Prepared case:
`runs/tarraco/2026-12-03/20261203T150432.970061Z_native-order-successor_01a2e457/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T150432.970061Z_native-order-successor_01a2e457/`;
replay: `runs/tarraco/2026-12-03/20261203T154123.929251Z_native-successor-replay_d542fc6f/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T150631.606296Z_native-order-forecast-replay_72a526b2/`.

Decision 133 prepared and independently replayed all 52 legal roots from tick
112,000 (population 597); every 4,800-tick branch and rollback check passed.
The base indexed request used 5,600 prompt tokens and returned schema-valid
candidate index 1, `adjust_wages_down`. Native delivery of 800 ticks, matching
independent replay through tick 112,800 and audit passed. Population 597 and
residents with food 227 held. Covered population fell 409 to 402, food stocks
1,400 to 1,300 and treasury 850 to 810; savings rose 17 to 25. Farm workers
fell 15 to 14, favor 25 to 22 and health 48 to 46. Fountain access 69, culture
60, prosperity 0 and max house level 3 held. The campaign remains un-won.
Coverage and stocks declined after D132's rebound, while population and food
access held; finances, staffing, favor and health also weakened. No durable
service gain or policy improvement is established. Prepared case:
`runs/tarraco/2026-12-03/20261203T154601.189905Z_native-order-successor_b8cd4cdd/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T154601.189905Z_native-order-successor_b8cd4cdd/`;
replay: `runs/tarraco/2026-12-03/20261203T162322.053732Z_native-successor-replay_9e634710/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T154758.749340Z_native-order-forecast-replay_424dcd97/`.

Decision 134 prepared and independently replayed all 53 legal roots from tick
112,800 (population 597); every 4,800-tick branch and rollback check passed.
The base indexed request used 5,578 prompt tokens and returned schema-valid
candidate index 1, `send_modest_gift`. Native delivery of 800 ticks, matching
independent replay through tick 113,600 and audit passed. Population fell 597
to 593; residents with food 227 held and covered population fell 402 to 353.
Food stocks fell 1,300 to 1,100, savings 25 to 10 and treasury 810 to 767.
Farm workers rose 14 to 17, while health fell 46 to 45. Favor 22, fountain
access 69, culture 60, prosperity 0 and max house level 3 held. The campaign
remains un-won. Service coverage and reserves fell further despite unchanged
food-access count and higher farm staffing; no durable improvement is
established. Prepared case:
`runs/tarraco/2026-12-03/20261203T162810.441749Z_native-order-successor_6a86a888/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T162810.441749Z_native-order-successor_6a86a888/`;
replay: `runs/tarraco/2026-12-03/20261203T170605.618351Z_native-successor-replay_b4899c61/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T163008.712462Z_native-order-forecast-replay_08f2c4af/`.

Decision 135 prepared and independently replayed all 52 legal roots from tick
113,600 (population 593); every 4,800-tick branch and rollback check passed.
The base indexed request used 5,819 prompt tokens and returned schema-valid
candidate index 1, `adjust_wages_down`. Native delivery of 800 ticks, matching
independent replay through tick 114,400 and audit passed. Population fell 593
to 577 and residents with food 227 to 217, while covered population rose 353
to 369 and food stocks rose 1,100 to 1,200. Savings rose 10 to 18; treasury
fell 767 to 727. Farm workers fell 17 to 13, while health rose 45 to 47.
Favor 22, fountain access 69, culture 60, prosperity 0 and max house level 3
held. The campaign remains un-won. Coverage and stocks rose while population,
food access, staffing and treasury fell; these mixed outcomes do not establish
durable service improvement. Prepared case:
`runs/tarraco/2026-12-03/20261203T171054.972487Z_native-order-successor_ba8ca425/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T171054.972487Z_native-order-successor_ba8ca425/`;
replay: `runs/tarraco/2026-12-03/20261203T174611.891843Z_native-successor-replay_65f01892/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T171246.671376Z_native-order-forecast-replay_46902095/`.

Decision 136 prepared and independently replayed all 52 legal roots from tick
114,400 (population 577); every 4,800-tick branch and rollback check passed.
The base indexed request used 7,185 prompt tokens and returned schema-valid
candidate index 1, `adjust_tax_down`, within the strict 7,808-token ceiling.
Native delivery of 800 ticks, matching independent replay through tick 115,200
and audit passed. Population fell 577 to 556; residents with food held at 217.
Covered population rose 369 to 454 and food stocks 1,200 to 1,700. Savings
rose 18 to 26 while treasury fell 727 to 688. Farm workers rose 13 to 14,
health 47 to 48, and favor fell 22 to 20. Fountain access 69, culture 60,
prosperity 0 and max house level 3 held. The campaign remains un-won. The
coverage and food-stock gains coincided with a large population decline, held
food access, lower favor and treasury; this does not establish durable service
or policy improvement. Prepared case:
`runs/tarraco/2026-12-03/20261203T175041.972619Z_native-order-successor_0fa73963/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T175041.972619Z_native-order-successor_0fa73963/`;
replay: `runs/tarraco/2026-12-03/20261203T182849.160109Z_native-successor-replay_09918ac7/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T175241.538575Z_native-order-forecast-replay_2d5bf4e3/`.

Decision 137 prepared and independently replayed all 53 legal roots from tick
115,200 (population 556); every 4,800-tick branch and rollback check passed.
The base indexed request used 6,730 prompt tokens and returned schema-valid
candidate index 1, `send_modest_gift`. Native delivery of 800 ticks, matching
independent replay through tick 116,000 and audit passed. Population fell 556
to 508; residents with food 217 and fountain access 69 held. Covered population
fell 454 to 442 and food stocks 1,700 to 1,400. Savings fell 26 to 11 and
treasury 688 to 655. Farm workers rose 14 to 16 and health 48 to 50; favor 20,
culture 60, prosperity 0 and max house level 3 held. The campaign remains
un-won. Population, coverage, stocks and finances declined while food access
held and health and staffing rose; these mixed changes do not establish a
durable service gain. Prepared case:
`runs/tarraco/2026-12-03/20261203T183419.732543Z_native-order-successor_559365b8/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T183419.732543Z_native-order-successor_559365b8/`;
replay: `runs/tarraco/2026-12-03/20261203T191330.344999Z_native-successor-replay_b5673423/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T183618.838987Z_native-order-forecast-replay_1eb5adaf/`.

Decision 149 prepared and independently replayed all 53 legal roots from tick
124,800 (population 337); every 4,800-tick branch and rollback check passed.
The indexed request used 5,984 prompt tokens and returned schema-valid candidate
index 1, `send_modest_gift`, within the strict 7,808-token ceiling. Native
delivery of 800 ticks, matching independent replay through tick 125,600, and
the independent successor audit passed. Population fell 337 to 252; residents
with food fell 156 to 144, while fountain access rose 9 to 11. Coverage fell
102 to 53 and food stocks rose 1,400 to 1,500. Savings fell 28 to 13; treasury
fell 196 to 173. Farm workers fell 9 to 6, while health rose 39 to 41. Favor
held 18; culture fell 60 to 40, prosperity 0 and max house level 3 held. The
campaign remains un-won; this delivery does not establish policy improvement
or durable service gains. Prepared case:
`runs/tarraco/2026-12-04/20261204T033009.370405Z_native-order-successor_55d31e93/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T033009.370405Z_native-order-successor_55d31e93/`;
replay: `runs/tarraco/2026-12-04/20261204T041105.723400Z_native-successor-replay_2c009d97/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T033207.745839Z_native-order-forecast-replay_aa67d1a1/`.

The goal-delta view coincided with useful culture progress at D73's fork and
four delivered population gains, but it can still select roots with no
immediate victory-metric gain. At D161 the campaign is un-won, with population
380 against 2,500, culture 60 (target 45), prosperity 0 against 25, favor 0
against 70, food access for 124 residents and fountain access for 0. Keep the
legal domain, strict output checks and replay gates intact; do not claim a
weighted policy improvement.


Decision 150 prepared and independently replayed all 52 legal roots from tick
125,600 (population 252); every 4,800-tick branch and rollback check passed.
The indexed request used 5,461 prompt tokens and returned schema-valid candidate
index 1, `add_actor_colony_district_2`, within the strict 7,808-token ceiling.
Native delivery of 800 ticks, matching independent replay through tick 126,400,
and the independent successor audit passed. Population rose 252 to 273, culture
rose 40 to 60, and health rose 41 to 43; yearly collections rose 2 to 3 and farm
workers rose 6 to 7. Coverage rose 53 to 60, while blocked houses rose 15 to 20.
Savings rose 13 to 21; treasury fell 173 to 96 and market food units fell 3,388
to 3,372. Food access held at 144, fountain access at 11, food stocks at 1,500,
granary units at 2,000, favor at 18, prosperity at 0 and max house level at 3.
The campaign remains un-won. This mixed result does not establish policy
improvement or durable service gains. Prepared case:
`runs/tarraco/2026-12-04/20261204T041609.422136Z_native-order-successor_1a56fc8b/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T041609.422136Z_native-order-successor_1a56fc8b/`;
replay: `runs/tarraco/2026-12-04/20261204T045620.981112Z_native-successor-replay_a3771176/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T041807.460175Z_native-order-forecast-replay_09a6d0b8/`.
Decision 151 prepared and independently replayed all 49 legal roots from tick
126,400 (population 273); every 4,800-tick branch and rollback check passed.
The indexed request used 5,519 prompt tokens and returned schema-valid candidate
index 16, `add_theater_district_2`, within the strict 7,808-token ceiling.
Native delivery of 800 ticks, matching independent replay through tick 127,200,
and the independent successor audit passed. Population rose 273 to 374; food
access rose 144 to 149 and fountain access 11 to 16. Coverage rose 60 to 66;
food stocks rose 1,500 to 1,600, yearly collections 3 to 5, farm workers 7 to
10, and health 43 to 45. Savings rose 21 to 29, while treasury fell 96 to 12 and
favor fell 18 to 15. Blocked houses rose 20 to 39. Culture 60, prosperity 0,
granary units 2,000, market food units 3,372 and max house level 3 held. The
campaign remains un-won. This mixed outcome does not establish policy
improvement or durable service gains. Prepared case:
`runs/tarraco/2026-12-04/20261204T050415.754017Z_native-order-successor_74540afc/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T050415.754017Z_native-order-successor_74540afc/`;
replay: `runs/tarraco/2026-12-04/20261204T054249.489611Z_native-successor-replay_e07602f8/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T050610.647156Z_native-order-forecast-replay_a9035e1e/`.

Decision 152 prepared and independently replayed all 50 legal roots from tick
127,200 (population 374); every 4,800-tick branch and rollback check passed.
The indexed request used 6,127 prompt tokens and returned schema-valid candidate
index 1, `send_modest_gift`, within the strict 7,808-token ceiling. Native
delivery of 800 ticks, matching independent replay through tick 128,000, and
the independent successor audit passed. Population rose 374 to 421; fountain
access rose 16 to 28, but food access fell 149 to 141. Coverage rose 66 to 180,
yearly collections 5 to 10, and farm workers 10 to 12; health rose 45 to 47.
Food stocks rose 1,600 to 1,800 and granary units 2,000 to 2,200. Savings fell
29 to 14, treasury fell 12 to -19, and favor fell 15 to 10. Blocked houses rose
39 to 49. Culture 60, prosperity 0, market food units 3,372 and max house level
3 held. The campaign remains un-won; this mixed outcome does not establish
policy improvement or durable service gains. Prepared case:
`runs/tarraco/2026-12-04/20261204T054757.177531Z_native-order-successor_aaa2633a/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T054757.177531Z_native-order-successor_aaa2633a/`;
replay: `runs/tarraco/2026-12-04/20261204T062732.412686Z_native-successor-replay_2f85f08d/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T054956.192479Z_native-order-forecast-replay_aabde857/`.

Decision 153 prepared and independently replayed all 49 legal roots from tick
128,000 (population 421); every 4,800-tick branch and rollback check passed.
The indexed request used 6,791 prompt tokens and returned schema-valid candidate
index 14, `establish_water_supply_district_3`, within the strict 7,808-token
ceiling. Native delivery of 800 ticks, matching independent replay through tick
128,800, and the independent successor audit passed. Population fell 421 to 420;
food and fountain access held at 141 and 28. Coverage fell 180 to 146; stocks
rose 1,800 to 2,300 and granary units 2,200 to 2,300. Yearly collections rose
10 to 15, savings 14 to 22, while treasury fell -19 to -153. Health fell 47 to
45; farm workers held at 12. Blocked houses rose 49 to 51. Culture 60, favor 10,
prosperity 0, market units 3,372 and max house level 3 held. The campaign remains
un-won; this mixed outcome does not establish policy improvement or durable
service gains. Prepared case:
`runs/tarraco/2026-12-04/20261204T063312.490584Z_native-order-successor_56e29e56/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T063312.490584Z_native-order-successor_56e29e56/`;
replay: `runs/tarraco/2026-12-04/20261204T071210.165136Z_native-successor-replay_bbe90992/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T063507.654160Z_native-order-forecast-replay_be9d150d/`.

Decision 154 prepared and independently replayed all 47 legal roots from tick
128,800 (population 420); every 4,800-tick branch and rollback check passed.
The indexed request used 6,573 prompt tokens and returned schema-valid candidate
index 1, `send_modest_gift`, within the strict 7,808-token ceiling. Native
delivery of 800 ticks, matching independent replay through tick 129,600, and the
independent successor audit passed. Population fell 420 to 398; food access held
at 141, while fountain access rose 28 to 37. Coverage rose 146 to 194; yearly
collections rose 15 to 21. Stocks fell 2,300 to 2,100, while granary units rose
2,300 to 2,500 and market units fell 3,372 to 3,284. Savings fell 22 to 8 and
treasury fell -153 to -184; favor held at 10. Health fell 45 to 43 and farm
workers 12 to 11; blocked houses fell 51 to 47. Culture 60, prosperity 0 and
max house level 3 held. The campaign remains un-won; this mixed outcome does not
establish policy improvement or durable service gains. Prepared case:
`runs/tarraco/2026-12-04/20261204T071718.944687Z_native-order-successor_f9f13a21/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T071718.944687Z_native-order-successor_f9f13a21/`;
replay: `runs/tarraco/2026-12-04/20261204T075512.310992Z_native-successor-replay_0c1af49f/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T071912.526085Z_native-order-forecast-replay_1124925a/`.

Decision 155 prepared and independently replayed all 49 legal roots from tick
129,600 (population 398); every 4,800-tick branch and rollback check passed.
The indexed request used 6,724 prompt tokens and returned schema-valid candidate
index 14, `establish_water_supply_district_3`, within the strict 7,808-token
ceiling. Native delivery of 800 ticks, matching independent replay through tick
130,400, and the independent successor audit passed. Population fell 398 to 341;
food access fell 141 to 127 and fountain access 37 to 34. Coverage fell 194 to
128; yearly collections rose 21 to 26 and food stocks 2,100 to 2,200. Granary
units rose 2,500 to 2,600, while market units held 3,284. Savings rose 8 to 16,
while treasury fell -184 to -227. Health rose 43 to 45; farm workers fell 11 to
8 and blocked houses fell 47 to 33. Culture 60, favor 10, prosperity 0 and max
house level 3 held. The campaign remains un-won; this does not establish policy
improvement or durable service gains. Prepared case:
`runs/tarraco/2026-12-04/20261204T080016.420254Z_native-order-successor_1ff33c89/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T080016.420254Z_native-order-successor_1ff33c89/`;
replay: `runs/tarraco/2026-12-04/20261204T083915.433845Z_native-successor-replay_8c6c5dc3/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T080212.980949Z_native-order-forecast-replay_f3033223/`.

Decision 156 prepared and independently replayed all 48 legal roots from tick
130,400 (population 341); every 4,800-tick branch and rollback check passed.
The indexed request used 6,991 prompt tokens and returned schema-valid candidate
index 17, `add_school_district_2`, within the strict 7,808-token ceiling. Native
delivery of 800 ticks, matching independent replay through tick 131,200, and
the independent successor audit passed. Population fell 341 to 256; food access
fell 127 to 123 and fountain access 34 to 26. Coverage fell 128 to 49; yearly
collections rose 26 to 27. Stocks rose 2,200 to 2,400 and granary units 2,600
to 2,800, while market units fell 3,284 to 2,680. Savings rose 16 to 24, while
treasury fell -227 to -313. Health fell 45 to 43 and farm workers 8 to 7;
blocked houses fell 33 to 25. Culture 60, favor 10, prosperity 0 and max house
level 3 held. The campaign remains un-won; this does not establish policy
improvement or durable service gains. Prepared case:
`runs/tarraco/2026-12-04/20261204T084450.339270Z_native-order-successor_27d358df/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T084450.339270Z_native-order-successor_27d358df/`;
replay: `runs/tarraco/2026-12-04/20261204T092320.990655Z_native-successor-replay_52be2f45/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T084643.341666Z_native-order-forecast-replay_58f0791b/`.

Decision 157 prepared and independently replayed all 49 legal roots from tick
131,200 (population 256); every 4,800-tick branch and rollback check passed.
The indexed request used 5,534 prompt tokens and returned schema-valid candidate
index 1, `send_modest_gift`, within the strict 7,808-token ceiling. Native
delivery of 800 ticks, matching independent replay through tick 132,000, and the
independent successor audit passed. Population rose 256 to 273, but food access
fell 123 to 114 and fountain access fell 26 to 0. Coverage rose 49 to 59; yearly
collections 27 to 28. Food stocks fell 2,400 to 2,300 and granary units 2,800 to
2,700, while market units rose 2,680 to 2,836. Savings fell 24 to 9 and treasury
fell -313 to -342; favor fell 10 to 5. Health fell 43 to 42, while farm workers
rose 7 to 9. Blocked houses rose 25 to 30. Culture 60, prosperity 0 and max
house level 3 held. The campaign remains un-won. This is a single poor outcome,
not evidence of a general policy effect. Prepared case:
`runs/tarraco/2026-12-04/20261204T092836.593374Z_native-order-successor_23e86f25/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T092836.593374Z_native-order-successor_23e86f25/`;
replay: `runs/tarraco/2026-12-04/20261204T100737.491516Z_native-successor-replay_c2062954/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T093033.313437Z_native-order-forecast-replay_7b3f50fb/`.

Decision 158 prepared and independently replayed all 48 legal roots from tick
132,000 (population 273); every 4,800-tick branch and rollback check passed.
The indexed request used 5,105 prompt tokens and returned schema-valid candidate
index 1, `adjust_wages_down`, within the strict 7,808-token ceiling. Native
delivery of 800 ticks, matching independent replay through tick 132,800, and the
independent successor audit passed. Population rose 273 to 384; food access rose
114 to 121 and fountain access recovered 0 to 37. Coverage rose 59 to 124; yearly
collections 28 to 31. Stocks rose 2,300 to 2,500 and granary units 2,700 to 2,900,
while market units fell 2,836 to 2,800. Savings rose 9 to 17, but treasury fell
-342 to -375; favor held at 5. Farm workers rose 9 to 16 and blocked houses 30
to 46; health held at 42. Culture 60, prosperity 0 and max house level 3 held.
The campaign remains un-won, and solvent finances are not established. This
single recovery does not establish durable service or policy improvement.
Prepared case:
`runs/tarraco/2026-12-04/20261204T101352.220375Z_native-order-successor_a97b4fd9/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T101352.220375Z_native-order-successor_a97b4fd9/`;
replay: `runs/tarraco/2026-12-04/20261204T105245.797606Z_native-successor-replay_b50142dd/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T101546.569006Z_native-order-forecast-replay_fcc08baf/`.

Decision 159 prepared and independently replayed all 48 legal roots from tick
132,800 (population 384); every 4,800-tick branch and rollback check passed.
The indexed request used 5,914 prompt tokens and returned schema-valid candidate
index 1, `adjust_wages_down`, within the strict 7,808-token ceiling. Native
delivery of 800 ticks, matching independent replay through tick 133,600, and the
independent successor audit passed. Population rose 384 to 428; food access rose
121 to 123 and fountain access 37 to 38. Coverage rose 124 to 147; yearly
collections rose 31 to 36. Stocks rose 2,500 to 2,900, granary units 2,900 to
3,000, while market units fell 2,800 to 2,728. Savings rose 17 to 25, while
treasury fell -375 to -408; favor held at 5. Health rose 42 to 44, farm workers
16 to 17, and blocked houses 46 to 53. Culture 60, prosperity 0 and max house
level 3 held. The campaign remains un-won and finances remain insolvent. This
single checkpoint does not establish durable service or policy improvement.
Prepared case:
`runs/tarraco/2026-12-04/20261204T105805.280516Z_native-order-successor_7b24842c/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T105805.280516Z_native-order-successor_7b24842c/`;
replay: `runs/tarraco/2026-12-04/20261204T113710.122395Z_native-successor-replay_1dee3690/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T105959.757945Z_native-order-forecast-replay_366c467f/`.

Decision 160 prepared and independently replayed all 49 legal roots from tick
133,600 (population 428); every 4,800-tick branch and rollback check passed.
The indexed request used 6,807 prompt tokens and returned schema-valid candidate
index 1, `send_modest_gift`, within the strict 7,808-token ceiling. Native
delivery of 800 ticks, matching independent replay through tick 134,400, and the
independent successor audit passed. Population rose 428 to 434 and food access
123 to 129, but fountain access fell 38 to 0. Coverage fell 147 to 126; yearly
collections fell 36 to 0. Stocks held at 2,900, while granary units fell 3,000
to 2,900 and market units rose 2,728 to 2,928. Savings fell 25 to 10; treasury
fell -408 to -443 and favor fell 5 to 0. Health rose 44 to 46; farm workers fell
17 to 15 and blocked houses 53 to 49. Culture 60, prosperity 0 and max house
level 3 held. The campaign remains un-won with no fountain access, no current
yearly collections, and insolvent finances. This single outcome does not
establish a general policy effect. Prepared case:
`runs/tarraco/2026-12-04/20261204T114235.180982Z_native-order-successor_5cf458f3/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T114235.180982Z_native-order-successor_5cf458f3/`;
replay: `runs/tarraco/2026-12-04/20261204T122542.319423Z_native-successor-replay_349fb84b/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T114432.112710Z_native-order-forecast-replay_4173f6e0/`.

Decision 161 prepared and independently replayed all 48 legal roots from tick
134,400 (population 434); every 4,800-tick branch and rollback check passed.
The indexed request used 6,333 prompt tokens and returned schema-valid candidate
index 12, `add_granary_district_3`, within the strict 7,808-token ceiling. Native
delivery of 800 ticks, matching independent replay through tick 135,200, and the
independent successor audit passed. Population fell 434 to 380; food access fell
129 to 124 and fountain access remained 0. Coverage rose 126 to 131; yearly
collections rose 0 to 4. Stocks fell 2,900 to 900, granary units 2,900 to 1,400,
while market units fell 2,928 to 2,884. Savings rose 10 to 18, but treasury fell
-443 to -581; favor remained 0. Health rose 46 to 48, while farm workers fell 15
to 13 and blocked houses fell 49 to 35. Culture 60, prosperity 0 and max house
level 3 held. The campaign remains un-won, with zero fountain access, favor and
insolvent finances. This is one poor outcome, not evidence of a general policy
effect. Prepared case:
`runs/tarraco/2026-12-04/20261204T123058.554290Z_native-order-successor_b006a9b4/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T123058.554290Z_native-order-successor_b006a9b4/`;
replay: `runs/tarraco/2026-12-04/20261204T130839.844485Z_native-successor-replay_d26b643b/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T123251.679049Z_native-order-forecast-replay_a9b86ccf/`.

Decision 162 prepared and independently replayed all 48 legal roots from tick
135,200 (population 380); every 4,800-tick branch and rollback check passed.
The indexed request used 7,706 prompt tokens and returned schema-valid candidate
index 11, `add_school_district_0`, within the strict 7,808-token ceiling. Native
delivery of 800 ticks, matching independent replay through tick 136,000, and the
independent successor audit passed. Population fell 380 to 295; food access fell
124 to 117, while fountain access rose from 0 to 9. Coverage fell 131 to 52;
yearly collections rose 4 to 7. Stocks rose 900 to 1,000, granary units 1,400
to 1,600, while market units held at 2,884. Savings rose 18 to 26, but treasury
fell -581 to -688; favor remained 0. Health rose 48 to 50, while farm workers
fell 13 to 10 and blocked houses fell 35 to 29. Culture 60, prosperity 0 and
max house level 3 held. The campaign remains un-won and insolvent, with low
fountain access. This is one poor outcome, not evidence of a general policy
effect. Prepared case:
`runs/tarraco/2026-12-04/20261204T131349.852348Z_native-order-successor_75789a9a/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T131349.852348Z_native-order-successor_75789a9a/`;
replay: `runs/tarraco/2026-12-04/20261204T135347.920816Z_native-successor-replay_88542a80/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T131544.139260Z_native-order-forecast-replay_7627d7b4/`.

Decision 163 prepared and independently replayed all 50 legal roots from tick
136,000 (population 295); every 4,800-tick branch and rollback check passed.
The indexed request used 6,334 prompt tokens and returned schema-valid candidate
index 1, `send_modest_gift`, within the strict 7,808-token ceiling. Native
delivery of 800 ticks, matching independent replay through tick 136,800, and the
independent successor audit passed. Population rose 295 to 312; food access held
at 117, while fountain access rose from 9 to 40. Coverage rose 52 to 59; yearly
collections rose 7 to 8. Stocks rose 1,000 to 1,100, granary units 1,600 to
1,700, while market units held at 2,884. Savings fell 26 to 11 and treasury
fell -688 to -719; favor remained 0. Health rose 50 to 52, farm workers rose
10 to 12, and blocked houses rose 29 to 34. Culture 60, prosperity 0 and max
house level 3 held. The campaign remains un-won and insolvent. This single
outcome does not establish a general policy effect. Prepared case:
`runs/tarraco/2026-12-04/20261204T140021.017398Z_native-order-successor_0e2d7657/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T140021.017398Z_native-order-successor_0e2d7657/`;
replay: `runs/tarraco/2026-12-04/20261204T143959.791630Z_native-successor-replay_87ba832f/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T140219.886876Z_native-order-forecast-replay_20196937/`.

Decision 164 prepared and independently replayed all 49 legal roots from tick
136,800 (population 312); every 4,800-tick branch and rollback check passed.
The indexed request used 6,706 prompt tokens and returned schema-valid candidate
index 1, `adjust_wages_down`, within the strict 7,808-token ceiling. Native
delivery of 800 ticks, matching independent replay through tick 137,600, and the
independent successor audit passed. Population rose 312 to 349; food access rose
117 to 122, while fountain access held at 40. Coverage rose 59 to 137; yearly
collections rose 8 to 11. Stocks held at 1,100, granary units at 1,700, while
market units rose 2,884 to 3,040. Savings rose 11 to 19, but treasury fell
-719 to -750; favor remained 0. Health fell 52 to 44, farm workers held at 12,
and blocked houses rose 34 to 43. Culture 60, prosperity 0 and max house level
3 held. The campaign remains un-won and insolvent. This single outcome does not
establish a general policy effect. Prepared case:
`runs/tarraco/2026-12-04/20261204T144710.042328Z_native-order-successor_26bdb80c/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T144710.042328Z_native-order-successor_26bdb80c/`;
replay: `runs/tarraco/2026-12-04/20261204T152833.411554Z_native-successor-replay_4b8c70d5/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T144917.540634Z_native-order-forecast-replay_0959677c/`.

Decision 165 prepared and independently replayed all 48 legal roots from tick
137,600 (population 349); every 4,800-tick branch and rollback check passed.
The indexed request used 6,420 prompt tokens and returned schema-valid candidate
index 12, `add_granary_district_3`, within the strict 7,808-token ceiling. Native
delivery of 800 ticks, matching independent replay through tick 138,400, and the
independent successor audit passed. Population fell 349 to 280 and culture fell
60 to 40; food access fell 122 to 108 and fountain access from 40 to 0. Coverage
fell 137 to 103; yearly collections rose 11 to 15. Stocks fell 1,100 to 1,000,
granary units 1,700 to 1,600, and market units 3,040 to 2,288. Savings rose 19
to 27, but treasury fell -750 to -890; favor remained 0. Health rose 44 to 46,
farm workers rose 12 to 14, and blocked houses fell 43 to 27. Prosperity 0 and
max house level 3 held. The campaign remains un-won and insolvent. This poor
single outcome is not evidence of a general policy effect. Prepared case:
`runs/tarraco/2026-12-04/20261204T153516.988750Z_native-order-successor_613559ee/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T153516.988750Z_native-order-successor_613559ee/`;
replay: `runs/tarraco/2026-12-04/20261204T161510.218327Z_native-successor-replay_126128a1/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T153711.803017Z_native-order-forecast-replay_4b028b71/`.

D166 preparation from tick 138,400 generated 34 legal roots but did not reach
model dispatch. The first two roots completed 4,800-tick forecasts and rollback
checks. The third root, `add_market_district_0`, ended in native scenario defeat
after 4,533 ticks; the runner rejected this short forecast and stopped before
requesting a model choice. Run: `runs/tarraco/2026-12-04/20261204T162158.535239Z_native-order-successor_9c3e126c/`.

D166 retry from tick 138,400 retained all 34 legal roots and the shared
800/1,600/4,800 comparison horizons. Two market roots reached native defeat at
tick 4,533; their exact terminal states and five reached checkpoints were
independently replayed, and later horizon values carry the terminal metrics.
The indexed request used 4,926 prompt tokens and returned schema-valid candidate
index 32, `send_modest_gift`, within the 7,808-token ceiling. Native delivery of
800 ticks, exact successor replay through tick 139,200, and independent audit
passed. Population fell 280 to 230; culture held at 40. Food access fell 108 to
56; fountain access remained 0. Coverage fell 103 to 78 and yearly collections
rose 15 to 17. Stocks rose 1,000 to 1,100, granary units fell 1,600 to 1,100,
and market units held at 2,288. Savings fell 27 to 12 and treasury fell -890 to
-916. Health rose 46 to 48, farm workers fell 14 to 9, blocked houses rose 27
to 31, and maximum house level fell 3 to 2. Prosperity and favor remained 0.
The campaign remains un-won and insolvent; this single result does not establish
a general policy effect. Prepared case:
`runs/tarraco/2026-12-04/20261204T170246.589471Z_native-order-successor_2c8cd21a/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T170246.589471Z_native-order-successor_2c8cd21a/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T170246.589471Z_native-order-successor_2c8cd21a/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-04/20261204T173207.473880Z_native-successor-replay_f41e8932/`.

D167 continued from audited D166 at tick 139,200. All 48 legal-root forecasts
and rollback checks passed, including the two market roots terminating in
defeat at tick 4,533. The indexed request used 5,299 prompt tokens and returned
schema-valid `add_school_district_0`; 800 native ticks, independent replay
through tick 140,000, and the successor audit passed. Population stayed at 230,
culture at 40, and food access at 56; fountain access remained 0. Coverage fell
78 to 64 and yearly collections rose 17 to 19. Stocks rose 1,100 to 1,200 and
granary units 1,100 to 1,200; market units held at 2,288. Savings rose 12 to
20, while treasury fell -916 to -997. Health rose 48 to 50; staffing stayed at
9 farm workers and maximum house level stayed at 2. Prosperity and favor remain
0. The campaign is un-won and insolvent; this single result does not establish
a general policy effect. Prepared case:
`runs/tarraco/2026-12-04/20261204T173854.201792Z_native-order-successor_70c23437/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T173854.201792Z_native-order-successor_70c23437/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T173854.201792Z_native-order-successor_70c23437/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-04/20261204T181839.281107Z_native-successor-replay_2808d026/`.

D168 continued from audited D167 at tick 140,000. All 51 legal-root forecasts
and rollback checks passed; none reached an early terminal state. The indexed
request used 4,941 prompt tokens and returned schema-valid `adjust_tax_down`.
Native delivery of 800 ticks, independent replay through tick 140,800, and the
successor audit passed. Population fell by 1 to 229; culture stayed 40 and food
access stayed 56, with fountain access still 0. Coverage fell 64 to 55 and
yearly collections rose 19 to 20. Stocks and granary units rose 1,200 to 1,300,
while market units fell 2,288 to 2,216. Savings rose 20 to 28, treasury fell
-997 to -1,025, health fell 50 to 48, and farm workers fell 9 to 8. Blocked
houses fell 31 to 29; maximum house level stayed 2. Prosperity and favor remain
0. The campaign remains un-won and insolvent; this single result does not
establish a general policy effect. Prepared case:
`runs/tarraco/2026-12-04/20261204T182356.224950Z_native-order-successor_5bde23fe/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T182356.224950Z_native-order-successor_5bde23fe/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T182356.224950Z_native-order-successor_5bde23fe/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-04/20261204T190529.931304Z_native-successor-replay_f73b8e2c/`.

D169 continued from audited D168 at tick 140,800. All 52 legal-root forecasts
and rollback checks passed; every branch completed its full horizon. The
indexed request used 5,064 prompt tokens and returned schema-valid
`adjust_wages_up`. Native delivery of 800 ticks, independent replay through tick
141,600, and the successor audit passed. Population fell 229 to 216; culture
stayed at 40. Food access fell 56 to 49 and fountain access remained 0. Coverage
fell 55 to 19 and yearly collections rose 20 to 21. Stocks and granary units
rose 1,300 to 1,500; market units held at 2,216. Savings rose 28 to 36 while
treasury fell -1,025 to -1,054. Health fell 48 to 46, farm workers rose 8 to
9, blocked houses fell 29 to 28, and maximum house level stayed 2. Prosperity
and favor remain 0. The campaign remains un-won and insolvent; this single
result does not establish a general policy effect. Prepared case:
`runs/tarraco/2026-12-04/20261204T191050.782333Z_native-order-successor_331969e3/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T191050.782333Z_native-order-successor_331969e3/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T191050.782333Z_native-order-successor_331969e3/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-04/20261204T195327.403664Z_native-successor-replay_9ec71e1c/`.

D170 continued from audited D169 at tick 141,600. All 52 legal-root forecasts
and rollback checks passed; the indexed request used 5,075 prompt tokens and
returned schema-valid `adjust_wages_up`. Native delivery of 800 ticks,
independent replay through tick 142,400, and the successor audit passed.
Population held at 216 and culture at 40; food access held at 49 and fountain
access at 0. Coverage rose 19 to 84 and yearly collections rose 21 to 22. Stocks
and granary units rose 1,500 to 1,600; market units held at 2,216. Savings rose
36 to 44 while treasury fell -1,054 to -1,083. Health fell 46 to 44; farm
workers stayed at 9, blocked houses stayed at 28, and maximum house level
stayed at 2. Prosperity and favor remain 0. The campaign remains un-won and
insolvent; this single result does not establish a general policy effect.
Prepared case:
`runs/tarraco/2026-12-04/20261204T195850.537193Z_native-order-successor_9ab9f5d1/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T195850.537193Z_native-order-successor_9ab9f5d1/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T195850.537193Z_native-order-successor_9ab9f5d1/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-04/20261204T204132.014471Z_native-successor-replay_e5051307/`.

D171 continued from audited D170 at tick 142,400. All 52 legal-root forecasts
and rollback checks passed; the indexed request used 5,123 prompt tokens and
returned schema-valid `adjust_wages_up`. Native delivery of 800 ticks,
independent replay through tick 143,200, and the successor audit passed.
Population held at 216 and culture at 40; food access held at 49 and fountain
access at 0. Coverage rose 84 to 178 and yearly collections rose 22 to 27.
Stocks and granary units held at 1,600; market units held at 2,216. Savings rose
44 to 52 while treasury fell -1,083 to -1,110. Health fell 44 to 42; farm
workers fell 9 to 8, blocked houses stayed at 28, and maximum house level
stayed at 2. Prosperity and favor remain 0. The campaign remains un-won and
insolvent; this single result does not establish a general policy effect.
Prepared case:
`runs/tarraco/2026-12-04/20261204T204640.519893Z_native-order-successor_58b99f8d/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T204640.519893Z_native-order-successor_58b99f8d/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T204640.519893Z_native-order-successor_58b99f8d/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-04/20261204T212941.742645Z_native-successor-replay_34ee4eb3/`.

D172 continued from audited D171 at tick 143,200. All 52 legal-root forecasts
and rollback checks passed; the indexed request used 5,183 prompt tokens and
returned schema-valid `landscape_district_3`. Native delivery of 800 ticks,
independent replay through tick 144,000, and the successor audit passed.
Population rose 216 to 225; culture held at 40. Food access held at 49 and
fountain access at 0. Coverage rose 178 to 180, while yearly collections fell
27 to 0. Stocks and granary units rose 1,600 to 1,800; market units held at
2,216. Savings rose 52 to 60 while treasury fell -1,110 to -1,185. Health rose
42 to 43; farm workers fell 8 to 7, blocked houses stayed at 28, and maximum
house level stayed at 2. Prosperity and favor remain 0. The campaign remains
un-won and insolvent; this single result does not establish a general policy
effect. Prepared case:
`runs/tarraco/2026-12-04/20261204T213952.760316Z_native-order-successor_f2cdf80a/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T213952.760316Z_native-order-successor_f2cdf80a/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T213952.760316Z_native-order-successor_f2cdf80a/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-04/20261204T222331.399047Z_native-successor-replay_814cbe66/`.

D173 continued from audited D172 at tick 144,000. All 52 legal-root forecasts
and rollback checks passed; the indexed request used 5,211 prompt tokens and
returned schema-valid `expand_housing`. Native delivery of 800 ticks,
independent replay through tick 144,800, and the successor audit passed.
Population held at 225 and culture at 40. Food access held at 49 and fountain
access at 0. Coverage fell 180 to 152, while yearly collections rose 0 to 4.
Stocks and granary units rose 1,800 to 1,900; market units held at 2,216.
Savings rose 60 to 68 while treasury fell -1,185 to -1,283. Health rose 43 to
45; farm workers rose 7 to 9, blocked houses rose 28 to 30, and maximum house
level stayed at 2. Prosperity and favor remain 0. The campaign remains un-won
and insolvent; this single result does not establish a general policy effect.
Prepared case:
`runs/tarraco/2026-12-04/20261204T222916.849281Z_native-order-successor_c08e8fb8/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T222916.849281Z_native-order-successor_c08e8fb8/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T222916.849281Z_native-order-successor_c08e8fb8/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-04/20261204T231241.606327Z_native-successor-replay_46b53d22/`.

D174 continued from audited D173 at tick 144,800. All 53 legal-root forecasts
and rollback checks passed; the indexed request used 4,903 prompt tokens and
returned schema-valid `expand_housing`. Native delivery of 800 ticks,
independent replay through tick 145,600, and the successor audit passed.
Population held at 225 and culture at 40. Food access held at 49 and fountain
access at 0. Coverage fell 152 to 36, while yearly collections rose 4 to 5.
Stocks and granary units rose 1,900 to 2,000; market units held at 2,216.
Savings rose 68 to 76 while treasury fell -1,283 to -1,377. Health rose 45 to
47; farm workers fell 9 to 8, blocked houses stayed at 30, and maximum house
level stayed at 2. Prosperity and favor remain 0. The campaign remains un-won
and insolvent; this single result does not establish a general policy effect.
Prepared case:
`runs/tarraco/2026-12-04/20261204T231807.250807Z_native-order-successor_681321d8/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T231807.250807Z_native-order-successor_681321d8/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T231807.250807Z_native-order-successor_681321d8/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T000252.714796Z_native-successor-replay_a23ac7b6/`.

D175 continued from audited D174 at tick 145,600. All 53 legal-root forecasts
and rollback checks passed; the indexed request used 4,893 prompt tokens and
returned schema-valid `add_temple_district_1`. Native delivery of 800 ticks,
independent replay through tick 146,400, and the successor audit passed.
Population held at 225 and culture at 40. Food access held at 49 and fountain
access at 0. Coverage held at 36 while yearly collections rose 5 to 6. Stocks
and granary units rose 2,000 to 2,100; market units held at 2,216. Savings rose
76 to 84 while treasury fell -1,377 to -1,474. Health rose 47 to 49; farm
workers stayed at 8, blocked houses stayed at 30, and maximum house level
stayed at 2. Prosperity and favor remain 0. The campaign remains un-won and
insolvent; this single result does not establish a general policy effect.
Prepared case:
`runs/tarraco/2026-12-05/20261205T000825.239163Z_native-order-successor_dc507c44/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T000825.239163Z_native-order-successor_dc507c44/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T000825.239163Z_native-order-successor_dc507c44/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T005414.080941Z_native-successor-replay_dbffa335/`.

D176 continued from audited D175 at tick 146,400. All 53 legal-root forecasts
and rollback checks passed; the indexed request used 4,492 prompt tokens and
returned schema-valid `protect_farm_40_engineers`. Native delivery of 800
ticks, independent replay through tick 147,200, and the successor audit passed.
Population held at 225, but culture fell 40 to 15. Food access held at 49 and
fountain access at 0. Coverage rose 36 to 81 and yearly collections rose 6 to
7. Stocks and granary units rose 2,100 to 2,200; market units held at 2,216.
Savings rose 84 to 92 while treasury fell -1,474 to -1,539. Health rose 49 to
51; farm workers fell 8 to 6, blocked houses stayed at 30, and maximum house
level stayed at 2. Prosperity and favor remain 0. This is a poor single result,
not evidence of a general policy effect. Prepared case:
`runs/tarraco/2026-12-05/20261205T005928.124928Z_native-order-successor_f81d4952/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T005928.124928Z_native-order-successor_f81d4952/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T005928.124928Z_native-order-successor_f81d4952/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T014423.318774Z_native-successor-replay_ed71e711/`.

D177 continued from audited D176 at tick 147,200. All 51 legal-root forecasts
and rollback checks passed; the indexed request used 4,354 prompt tokens and
returned schema-valid `protect_farm_40_prefecture`. Native delivery of 800
ticks, independent replay through tick 148,000, and the successor audit passed.
Population held at 225 and culture held at 15. Food access held at 49 and
fountain access at 0. Coverage slipped 81 to 79 while yearly collections rose
7 to 9. Stocks and granary units fell 2,200 to 2,100; market units rose 2,216
to 2,344. Savings rose 92 to 100 while treasury fell -1,539 to -1,604. Health
rose 51 to 53; farm workers held at 6, blocked houses stayed at 30, and maximum
house level stayed at 2. Prosperity and favor remain 0. D176 diagnostics show
average entertainment fell 6 to 1 alongside the culture-rating drop; it remains
low at D177. This single result does not establish a general policy effect.
Prepared case:
`runs/tarraco/2026-12-05/20261205T015006.781145Z_native-order-successor_3812b1a8/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T015006.781145Z_native-order-successor_3812b1a8/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T015006.781145Z_native-order-successor_3812b1a8/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T023329.911720Z_native-successor-replay_fafad103/`.

D178 continued from audited D177 at tick 148,000. All 51 legal-root forecasts
and rollback checks passed; the indexed request used 4,371 prompt tokens and
returned schema-valid `protect_farm_40_prefecture` again. Native delivery of
800 ticks, independent replay through tick 148,800, and the successor audit
passed. Population held at 225 and culture held at 15. Food access held at 49
and fountain access at 0. Coverage fell 79 to 67 while yearly collections rose
9 to 11. Stocks and granary units held at 2,100; market units held at 2,344.
Savings rose 100 to 108 while treasury fell -1,604 to -1,671. Health rose 53
to 55; farm workers rose 6 to 8, blocked houses stayed at 30, and maximum house
level stayed at 2. Prosperity and favor remain 0. Entertainment recovery is
still not demonstrated; this single result does not establish a general policy
effect. Prepared case:
`runs/tarraco/2026-12-05/20261205T023851.627678Z_native-order-successor_377b722d/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T023851.627678Z_native-order-successor_377b722d/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T023851.627678Z_native-order-successor_377b722d/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T032253.026054Z_native-successor-replay_7814810b/`.

D179 continued from audited D178 at tick 148,800. All 51 legal-root forecasts
and rollback checks passed; the indexed request used 4,379 prompt tokens and
returned schema-valid `protect_farm_40_prefecture` again. Native delivery of
800 ticks, independent replay through tick 149,600, and the successor audit
passed. Population fell 225 to 223 while culture held at 15. Food access held
at 49 and fountain access at 0. Coverage rose 67 to 150 and yearly collections
rose 11 to 15. Stocks and granary units rose 2,100 to 2,200; market units held
at 2,344. Savings rose 108 to 116 while treasury fell -1,671 to -1,737. Health
fell 55 to 53; farm workers fell 8 to 6, blocked houses stayed at 30, and
maximum house level stayed at 2. Average entertainment remains 1, with other
culture subaverages at zero. Prosperity and favor remain 0. Entertainment
recovery remains unproven; this single result does not establish a general
policy effect. Prepared case:
`runs/tarraco/2026-12-05/20261205T033147.168949Z_native-order-successor_7bc0d3b5/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T033147.168949Z_native-order-successor_7bc0d3b5/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T033147.168949Z_native-order-successor_7bc0d3b5/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T041643.943702Z_native-successor-replay_6d8b4416/`.
Decision 148 prepared and independently replayed all 52 legal roots from tick
124,000 (population 375); every 4,800-tick branch and rollback check passed.
The indexed request used 5,750 prompt tokens and returned schema-valid candidate
index 32, `add_doctor_district_3`, within the strict 7,808-token ceiling. Native
delivery of 800 ticks, matching independent replay through tick 124,800, and
the independent successor audit passed. Population fell 375 to 337; residents
with food fell 171 to 156, while fountain access rose 8 to 9. Coverage fell 147
to 102, while food stocks rose 1,300 to 1,400. Savings rose 20 to 28; treasury
fell 256 to 196. Farm workers rose 8 to 9 and health rose 37 to 39, while favor
fell 20 to 18. Culture 60, prosperity 0 and max house level 3 held. The campaign
remains un-won; this delivery does not establish policy improvement or durable
service gains. Prepared case:
`runs/tarraco/2026-12-04/20261204T024355.971444Z_native-order-successor_cb794e7b/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T024355.971444Z_native-order-successor_cb794e7b/`;
replay: `runs/tarraco/2026-12-04/20261204T032458.639894Z_native-successor-replay_5fff0fdb/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T024556.842426Z_native-order-forecast-replay_01041288/`.

The goal-delta view coincided with useful culture progress at D73's fork and
four delivered population gains, but it can still select roots with no
immediate victory-metric gain. At D148 the campaign is un-won, with population
337 against 2,500, culture 60 (target 45), prosperity 0 against 25, favor 18
against 70, food access for 156 residents and fountain access for 9. Keep the
legal domain, strict output checks and replay gates intact; do not claim a
weighted policy improvement.

Decision 147 prepared and independently replayed all 52 legal roots from tick
123,200 (population 395); every 4,800-tick branch and rollback check passed.
The indexed request used 5,579 prompt tokens and returned schema-valid candidate
index 1, `adjust_wages_down`, within the strict 7,808-token ceiling. Native
delivery of 800 ticks, matching independent replay through tick 124,000, and
the independent successor audit passed. Population fell 395 to 375; residents
with food fell 189 to 171, while fountain access rose 6 to 8. Coverage rose 123
to 147 and food stocks held at 1,300. Savings rose 12 to 20; treasury fell
287 to 256. Farm workers fell 11 to 8, while health rose 35 to 37. Favor 20,
culture 60, prosperity 0 and max house level 3 held. The campaign remains
un-won; this delivery does not establish policy improvement or durable service
gains. Prepared case:
`runs/tarraco/2026-12-04/20261204T015850.653610Z_native-order-successor_bf50c8c2/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T015850.653610Z_native-order-successor_bf50c8c2/`;
replay: `runs/tarraco/2026-12-04/20261204T023900.278677Z_native-successor-replay_30eec2c4/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T020049.433072Z_native-order-forecast-replay_7f38a3c0/`.

The goal-delta view coincided with useful culture progress at D73's fork and
four delivered population gains, but it can still select roots with no
immediate victory-metric gain. At D147 the campaign is un-won, with population
375 against 2,500, culture 60 (target 45), prosperity 0 against 25, favor 20
against 70, food access for 171 residents and fountain access for 8. Keep the
legal domain, strict output checks and replay gates intact; do not claim a
weighted policy improvement.

Decision 146 prepared and independently replayed all 53 legal roots from tick
122,400 (population 409); every 4,800-tick branch and rollback check passed.
The indexed request used 5,497 prompt tokens and returned schema-valid candidate
index 1, `send_modest_gift`, within the strict 7,808-token ceiling. Native
delivery of 800 ticks, matching independent replay through tick 123,200, and
the independent successor audit passed. Population fell 409 to 395; residents
with food fell 193 to 189, while fountain access held at 6. Coverage rose 68
to 123 and food stocks rose 1,100 to 1,300. Savings fell 27 to 12; treasury
fell 320 to 287. Farm workers rose 9 to 11, while health fell 37 to 35. Favor
20, culture 60, prosperity 0 and max house level 3 held. The campaign remains
un-won; this delivery does not establish policy improvement or durable service
gains. Prepared case:
`runs/tarraco/2026-12-04/20261204T011550.444508Z_native-order-successor_491211cd/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T011550.444508Z_native-order-successor_491211cd/`;
replay: `runs/tarraco/2026-12-04/20261204T015345.927592Z_native-successor-replay_6dd85e47/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T011747.995401Z_native-order-forecast-replay_2990ed33/`.

The goal-delta view coincided with useful culture progress at D73's fork and
four delivered population gains, but it can still select roots with no
immediate victory-metric gain. At D146 the campaign is un-won, with population
395 against 2,500, culture 60 (target 45), prosperity 0 against 25, favor 20
against 70, food access for 189 residents and fountain access for 6. Keep the
legal domain, strict output checks and replay gates intact; do not claim a
weighted policy improvement.

Decision 145 prepared and independently replayed all 52 legal roots from tick
121,600 (population 391); every 4,800-tick branch and rollback check passed.
The indexed request used 5,110 prompt tokens and returned schema-valid candidate
index 1, `adjust_wages_down`, within the strict 7,808-token ceiling. Native
delivery of 800 ticks, matching independent replay through tick 122,400, and
the independent successor audit passed. Population rose 391 to 409; residents
with food held at 193 and fountain access held at 6. Coverage fell 69 to 68,
while food stocks fell 1,200 to 1,100. Savings rose 19 to 27; treasury fell
356 to 320. Farm workers fell 10 to 9 and health fell 39 to 37. Favor 20,
culture 60, prosperity 0 and max house level 3 held. The campaign remains
un-won; this delivery does not establish policy improvement or durable service
gains. Prepared case:
`runs/tarraco/2026-12-04/20261204T003118.428079Z_native-order-successor_3cdf119a/case-00/`;
run: `runs/tarraco/2026-12-04/20261204T003118.428079Z_native-order-successor_3cdf119a/`;
replay: `runs/tarraco/2026-12-04/20261204T011100.282947Z_native-successor-replay_457deb00/`;
forecast replay: `runs/tarraco/2026-12-04/20261204T003316.269455Z_native-order-forecast-replay_3ff78ad4/`.

The goal-delta view coincided with useful culture progress at D73's fork and
four delivered population gains, but it can still select roots with no
immediate victory-metric gain. At D145 the campaign is un-won, with population
409 against 2,500, culture 60 (target 45), prosperity 0 against 25, favor 20
against 70, food access for 193 residents and fountain access for 6. Keep the
legal domain, strict output checks and replay gates intact; do not claim a
weighted policy improvement.

Decision 144 prepared and independently replayed all 53 legal roots from tick
120,800 (population 294); every 4,800-tick branch and rollback check passed.
The indexed request used 5,326 prompt tokens and returned schema-valid candidate
index 1, `send_modest_gift`, within the strict 7,808-token ceiling. Native
delivery of 800 ticks, matching independent replay through tick 121,600, and
the independent successor audit passed. Population rose 294 to 391; residents
with food rose 187 to 193, while fountain access rose 0 to 6. Coverage fell 75
to 69 and food stocks rose 1,000 to 1,200. Savings fell 35 to 19; treasury
fell 390 to 356. Farm workers rose 5 to 10, while health fell 41 to 39. Favor
20, culture 60, prosperity 0 and max house level 3 held. The campaign remains
un-won; this delivery does not establish policy improvement or durable service
gains. Prepared case:
`runs/tarraco/2026-12-03/20261203T234520.028783Z_native-order-successor_f4f05d85/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T234520.028783Z_native-order-successor_f4f05d85/`;
replay: `runs/tarraco/2026-12-04/20261204T002609.767758Z_native-successor-replay_a8e2286d/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T234720.955166Z_native-order-forecast-replay_9edf0752/`.

The goal-delta view coincided with useful culture progress at D73's fork and
four delivered population gains, but it can still select roots with no
immediate victory-metric gain. At D144 the campaign is un-won, with population
391 against 2,500, culture 60 (target 45), prosperity 0 against 25, favor 20
against 70, food access for 193 residents and fountain access for 6. Keep the
legal domain, strict output checks and replay gates intact; do not claim a
weighted policy improvement.

Decision 143 prepared and independently replayed all 53 legal roots from tick
120,000 (population 277); every 4,800-tick branch and rollback check passed.
The indexed request used 5,262 prompt tokens and returned schema-valid candidate
index 3, `adjust_wages_up`, within the strict 7,808-token ceiling. Native
delivery of 800 ticks, matching independent replay through tick 120,800, and
the independent successor audit passed. Population rose 277 to 294; residents
with food held at 187 and fountain access fell 9 to 0. Coverage fell 205 to 75,
while food stocks held at 1,000. Savings rose 27 to 35; treasury fell 417 to
390. Farm workers held at 5 and health fell 43 to 41. Favor 20, culture 60,
prosperity 0 and max house level 3 held. The campaign remains un-won; this
delivery does not establish policy improvement or durable service gains.
Prepared case:
`runs/tarraco/2026-12-03/20261203T230006.661827Z_native-order-successor_9fdb4203/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T230006.661827Z_native-order-successor_9fdb4203/`;
replay: `runs/tarraco/2026-12-03/20261203T234005.642507Z_native-successor-replay_e3beecd4/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T230205.496338Z_native-order-forecast-replay_3dac4706/`.

The goal-delta view coincided with useful culture progress at D73's fork and
four delivered population gains, but it can still select roots with no
immediate victory-metric gain. At D143 the campaign is un-won, with population
294 against 2,500, culture 60 (target 45), prosperity 0 against 25, favor 20
against 70, food access for 187 residents and fountain access for 0. Keep the
legal domain, strict output checks and replay gates intact; do not claim a
weighted policy improvement.

Decision 142 prepared and independently replayed all 52 legal roots from tick
119,200 (population 326); every 4,800-tick branch and rollback check passed.
The indexed request used 5,298 prompt tokens and returned schema-valid candidate
index 1, `adjust_wages_down`, within the strict 7,808-token ceiling. Native
delivery of 800 ticks, matching independent replay through tick 120,000, and
the independent successor audit passed. Population fell 326 to 277; residents
with food fell 203 to 187, while fountain access rose 8 to 9. Coverage rose 202
to 205 and food stocks rose 900 to 1,000. Savings rose 19 to 27; treasury
fell 441 to 417. Farm workers fell 7 to 5, while health rose 35 to 43. Favor
20, culture 60, prosperity 0 and max house level 3 held. The campaign remains
un-won; this delivery does not establish policy improvement or durable service
gains. Prepared case:
`runs/tarraco/2026-12-03/20261203T221522.312097Z_native-order-successor_6c7f0d74/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T221522.312097Z_native-order-successor_6c7f0d74/`;
replay: `runs/tarraco/2026-12-03/20261203T225429.843795Z_native-successor-replay_cb8bf2dd/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T221719.752703Z_native-order-forecast-replay_52aa75f7/`.

The goal-delta view coincided with useful culture progress at D73's fork and
four delivered population gains, but it can still select roots with no
immediate victory-metric gain. At D142 the campaign is un-won, with population
277 against 2,500, culture 60 (target 45), prosperity 0 against 25, favor 20
against 70, food access for 187 residents and fountain access for 9. Keep the
legal domain, strict output checks and replay gates intact; do not claim a
weighted policy improvement.

Decision 141 prepared and independently replayed all 53 legal roots from tick
118,400 (population 375); every 4,800-tick branch and rollback check passed.
The indexed request used 5,321 prompt tokens and returned schema-valid candidate
index 1, `send_modest_gift`, within the strict 7,808-token ceiling. Native
delivery of 800 ticks, matching independent replay through tick 119,200, and
the independent successor audit passed. Population fell 375 to 326; residents
with food fell 210 to 203, and fountain access fell 39 to 8. Coverage fell 340
to 202, while food stocks rose 700 to 900. Savings fell 35 to 19; treasury
fell 466 to 441. Farm workers held at 7 and health fell 37 to 35. Favor 20,
culture 60, prosperity 0 and max house level 3 held. The campaign remains
un-won; this delivery does not establish policy improvement or durable service
gains. Prepared case:
`runs/tarraco/2026-12-03/20261203T213052.704819Z_native-order-successor_25d0532d/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T213052.704819Z_native-order-successor_25d0532d/`;
replay: `runs/tarraco/2026-12-03/20261203T221020.843227Z_native-successor-replay_290dbb86/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T213251.003344Z_native-order-forecast-replay_01b3223e/`.

The goal-delta view coincided with useful culture progress at D73's fork and
four delivered population gains, but it can still select roots with no
immediate victory-metric gain. At D141 the campaign is un-won, with population
326 against 2,500, culture 60 (target 45), prosperity 0 against 25, favor 20
against 70, food access for 203 residents and fountain access for 8. Keep the
legal domain, strict output checks and replay gates intact; do not claim a
weighted policy improvement.

Decision 140 prepared and independently replayed all 53 legal roots from tick
117,600 (population 405); every 4,800-tick branch and rollback check passed.
The indexed request used 5,336 prompt tokens and returned schema-valid candidate
index 32, `add_doctor_district_1`, within the strict 7,808-token ceiling.
Native delivery of 800 ticks, matching independent replay through tick 118,400,
and the independent successor audit passed. Population fell 405 to 375;
residents with food held at 210, while fountain access fell 60 to 39. Coverage
rose 216 to 340 and food stocks rose 500 to 700. Savings rose 27 to 35;
treasury fell 522 to 466. Farm workers fell 9 to 7 and health fell 49 to 37.
Favor 20, culture 60, prosperity 0 and max house level 3 held. The campaign
remains un-won; this delivery does not establish policy improvement or durable
service gains. Prepared case:
`runs/tarraco/2026-12-03/20261203T204655.493026Z_native-order-successor_9d2d9f76/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T204655.493026Z_native-order-successor_9d2d9f76/`;
replay: `runs/tarraco/2026-12-03/20261203T212555.443600Z_native-successor-replay_eb6b26db/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T204853.417835Z_native-order-forecast-replay_b7d1a18e/`.

The goal-delta view coincided with useful culture progress at D73's fork and
four delivered population gains, but it can still select roots with no
immediate victory-metric gain. At D140 the campaign is un-won, with population
375 against 2,500, culture 60 (target 45), prosperity 0 against 25, favor 20
against 70, food access for 210 residents and fountain access for 39. Keep the
legal domain, strict output checks and replay gates intact; do not claim a
weighted policy improvement.

Decision 139 prepared and independently replayed all 52 legal roots from tick
116,800 (population 447); every 4,800-tick branch and rollback check passed.
The indexed request used 7,593 prompt tokens and returned schema-valid candidate
index 15, `add_actor_colony_district_2`, within the strict 7,808-token ceiling.
Native delivery of 800 ticks, matching independent replay through tick 117,600,
and the independent successor audit passed. Population fell 447 to 405;
residents with food held at 210 and fountain access held at 60. Coverage fell
314 to 216, while food stocks held at 500. Savings rose 19 to 27; treasury
fell 624 to 522. Farm workers fell 12 to 9 and health fell 51 to 49. Favor 20,
culture 60, prosperity 0 and max house level 3 held. The campaign remains
un-won. This delivery does not establish policy improvement or a durable service
gain. Prepared case:
`runs/tarraco/2026-12-03/20261203T200215.159069Z_native-order-successor_f5fe0d99/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T200215.159069Z_native-order-successor_f5fe0d99/`;
replay: `runs/tarraco/2026-12-03/20261203T204047.598025Z_native-successor-replay_8cc2cf40/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T200414.175063Z_native-order-forecast-replay_fd2c1884/`.

The goal-delta view coincided with useful culture progress at D73's fork and
four delivered population gains, but it can still select roots with no
immediate victory-metric gain. At D139 the campaign is un-won, with population
405 against 2,500, culture 60 (target 45), prosperity 0 against 25, favor 20
against 70, food access for 210 residents and fountain access for 60. Keep the
legal domain, strict output checks and replay gates intact; do not claim a
weighted policy improvement.

Decision 138 prepared and independently replayed all 52 legal roots from tick
116,000 (population 508); every 4,800-tick branch and rollback check passed.
The base indexed request used 7,286 prompt tokens and returned schema-valid
candidate index 1, `adjust_wages_down`, within the strict 7,808-token ceiling.
Native delivery of 800 ticks, matching independent replay through tick 116,800
and audit passed. Population fell 508 to 447, residents with food 217 to 210,
and fountain access 69 to 60. Covered population fell 442 to 314 and food
stocks 1,400 to 500. Savings rose 11 to 19 while treasury fell 655 to 624.
Farm workers fell 16 to 12, while health rose 50 to 51. Favor 20, culture 60,
prosperity 0 and max house level 3 held. The campaign remains un-won. The wage
adjustment coincided with a large decline in population, service coverage, food
access, stocks and staffing; it does not establish a durable policy gain.
Prepared case:
`runs/tarraco/2026-12-03/20261203T191844.279646Z_native-order-successor_35077992/case-00/`;
run: `runs/tarraco/2026-12-03/20261203T191844.279646Z_native-order-successor_35077992/`;
replay: `runs/tarraco/2026-12-03/20261203T195709.796082Z_native-successor-replay_b506a817/`;
forecast replay: `runs/tarraco/2026-12-03/20261203T192044.880850Z_native-order-forecast-replay_4418603a/`.

The goal-delta view coincided with useful culture progress at D73's fork and
four delivered population gains, but it can still select roots with no
immediate victory-metric gain. At D138 the campaign is un-won, with population
447 against 2,500, culture 60 (target 45), prosperity 0 against 25, favor 20
against 70, food access for 210 residents and fountain access for 60. Keep the
legal domain, strict output checks and replay gates intact; do not claim a
weighted policy improvement.

Decision 84 preparation independently replayed all 54 legal roots from the
D83 checkpoint at tick 72,800 (population 319). Every 4,800-tick branch
verified, with no replay errors, and rollback checks passed. The first model
invocation was blocked while its destination was unspecified. Source tracing
then confirmed the pinned client uses local Ollama at 127.0.0.1:11434 with
proxy environment routing disabled; the v2 and v3 outcomes are recorded above.
The verified preparation is at
`runs/tarraco/2026-12-02/prepare-indexed-decision-84-compact-service/case-00/`;
its first v2 request remains preserved as a rejected over-headroom response.

The failed initial decision-70 runner attempts were rejected before model
dispatch: one lacked the pinned model environment, and one omitted the source
run matching its prepared case. The successful audited run used the ignored
`runs/pydantic-tooloutput-env` and explicitly paired decision 69 with the
decision-70 prepared case. Neither failed attempt advanced the campaign.
The recent-root hint ablation harness and focused request-binding test are
local and ignored under `runs/`; their protocol is documented in the
[ablation design](superpowers/specs/2026-12-02-recent-root-hint-ablation-design.md)
and [plan](superpowers/plans/2026-12-02-recent-root-hint-ablation.md). The
local mock harness also accepted a deterministic indexed response against
the same prepared package; its run is marked `mock: true` and is not model
evidence: `runs/tarraco/2026-12-02/20261202T000040.554002Z_native-order-successor-harness_d62e0f95/`.

## Verification And Limits

- The completed checkpoint records 110 planner tests and seven replay tests
  passing, plus independent source review. These are historical results, not
  a claim that tests were rerun for this documentation update.
- Native water-allocation cursor rollback was repaired and tested earlier;
  the latest native trial passes strict replay. This is not proof of
  determinism for every future compound rollout or multi-year campaign.
- Earlier failed evidence-quoting and timeout experiments remain failed gates;
  successful ID-only selection does not retroactively validate them.
- Tarraco targets population 2,500, culture 45, prosperity 25, peace 30,
  and favor 70. The 6,400-tick prefix cannot establish a win. Peace progression
  alone requires multiple annual updates under native rules.
- Native housing level 4 contributes prosperity 25 without requiring pottery.
  Missing industrial macros therefore do not by themselves prove that the
  prosperity target is unreachable. Actual staffing, food, evolution,
  finances, and annual ratings still need to be demonstrated.
- Native multi-step previews and a bounded model-proposed compound experiment
  are now verified as described above; neither establishes strategic improvement.

## Artifacts And Manual Review

Native campaign runs use
`runs/tarraco/YYYY-MM-DD/<UTC>_<mode>_<uuid8>/`, containing `run.json`,
`actions.jsonl`, real `final.sav`, six final diagnostics, and `REVIEW.md`.
Input-only model probes and command transcripts have separate directories.
Generated artifacts are local and ignored; repository documents retain their
paths so they can be located without committing game assets or run output.

Real-asset `final.png` review remains manual/pending using graphical Julius
and its screenshot facility. No automatically rendered in-game screenshot
has been established by these experiments.

D180 continued from audited D179 at tick 149,600. All 51 legal-root forecasts
and rollback checks passed; the indexed request used 4,854 prompt tokens and
returned schema-valid `protect_farm_40_prefecture` again. Native delivery of
800 ticks, independent replay through tick 150,400, and the successor audit
passed. Population fell 223 to 218 while culture held at 15. Food access held
at 49 and fountain access at 0. Coverage fell 150 to 120. Food stocks fell
2,200 to 200, reducing the recorded supply estimate from 19 months to one.
Treasury fell -1,737 to -1,802; health fell 53 to 51. Entertainment averaged
1 both before and after delivery despite four entertainment buildings;
education, health, and religion culture subaverages remained zero. Prosperity
and favor remain 0. These results do not establish a general policy effect.
Prepared case:
`runs/tarraco/2026-12-05/20261205T042226.145614Z_native-order-successor_871dcfd1/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T042226.145614Z_native-order-successor_871dcfd1/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T042226.145614Z_native-order-successor_871dcfd1/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T050646.946828Z_native-successor-replay_b1b40293/`.


D181 continued from audited D180 at tick 150,400. All 51 legal-root forecasts
and rollback checks passed; the indexed request used 4,416 prompt tokens and
returned schema-valid `protect_farm_40_prefecture` again. Native delivery of
800 ticks, independent replay through tick 151,200, and the successor audit
passed. Population held at 218 and culture at 15. Food access held at 49 and
fountain access at 0. Food stocks recovered from 200 to 2,300, while treasury
fell -1,802 to -1,867. Coverage fell 120 to 116 and health fell 51 to 49.
Entertainment averaged 1 before and after delivery despite four entertainment
buildings; education, health, and religion culture subaverages remained zero.
At the 4,800-tick forecast horizon, all 51 legal-root branches, including
`wait`, predict average entertainment 0. The final building inventory has one
theater with zero workers and three actor colonies with 6 workers combined;
only 9 of 75 active houses report entertainment coverage. The workforce
snapshot reports zero available workers and 99 employed against 148 needed.
This points to a venue staffing bottleneck that the selected farm-protection
action does not address; it remains a hypothesis to test. Prosperity and favor
remain 0. These results do not establish a general policy effect. Prepared case:
`runs/tarraco/2026-12-05/20261205T051455.093426Z_native-order-successor_734a8b74/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T051455.093426Z_native-order-successor_734a8b74/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T051455.093426Z_native-order-successor_734a8b74/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T055906.969406Z_native-successor-replay_f2f7d488/`.


D182 continued from audited D181 at tick 151,200, using the `rotate_decision`
indexed presentation order to examine the repeated farm-protection choice. All
51 legal-root forecasts and rollback checks passed; the request used 4,509
prompt tokens and returned schema-valid `add_granary_district_2`. Native
delivery of 800 ticks, independent replay through tick 152,000, and successor
audit passed. Population held at 218 and culture at 15. Food access held at 49
and fountain access at 0; food stocks held at 2,300. Coverage fell 116 to 15,
treasury fell -1,867 to -2,031, and health fell 49 to 47. The candidate change
under rotated presentation is consistent with order sensitivity, but one call
does not establish a position effect or selection stability. Prosperity and
favor remain 0. Prepared case:
`runs/tarraco/2026-12-05/20261205T061158.123588Z_native-order-successor_6471fc52/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T061158.123588Z_native-order-successor_6471fc52/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T061158.123588Z_native-order-successor_6471fc52/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T070128.682420Z_native-successor-replay_107c1209/`.


D183 continued from audited D182 at tick 152,000 using native candidate order.
All 51 legal-root forecasts and rollback checks passed; the indexed request used
4,442 prompt tokens and returned schema-valid `add_library_district_0`. Native
delivery of 800 ticks, independent replay through tick 152,800, and successor
audit passed. Population held at 218 and culture at 15. Food access held at 49
and fountain access at 0. Food stocks fell 2,300 to 400, treasury fell -2,031
to -2,148, and health fell 47 to 45; coverage remained 15. Entertainment
averaged 0 after delivery. All 51 legal-root forecasts at 4,800 ticks also
predict average entertainment 0. Prosperity and favor remain 0. The selected
service-building action did not restore coverage or culture in this checkpoint;
these results do not establish a general policy effect. Prepared case:
`runs/tarraco/2026-12-05/20261205T070724.689637Z_native-order-successor_c9dc1650/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T070724.689637Z_native-order-successor_c9dc1650/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T070724.689637Z_native-order-successor_c9dc1650/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T075225.364378Z_native-successor-replay_aa836786/`.


D184 continued from audited D183 at tick 152,800. The native action domain had
expanded to 53 legal roots after the prior library placement; all root forecasts
and rollback checks passed. The indexed request used 4,688 prompt tokens and
returned schema-valid `protect_farm_40_engineers`. Native delivery of 800 ticks,
independent replay through tick 153,600, and successor audit passed. Population
rose 218 to 223 while culture held at 15. Food access held at 49 and fountain
access at 0. Food stocks rose 400 to 500; treasury fell -2,148 to -2,216.
Coverage rose 15 to 117 and health rose 45 to 47. Entertainment remained 0 in
the actual state, and all 53 legal-root forecasts still predict average
entertainment 0 at 4,800 ticks. Prosperity and favor remain 0. This one
checkpoint does not establish a general policy effect. Prepared case:
`runs/tarraco/2026-12-05/20261205T075824.899142Z_native-order-successor_103686a0/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T075824.899142Z_native-order-successor_103686a0/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T075824.899142Z_native-order-successor_103686a0/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T084517.269483Z_native-successor-replay_4e3004f2/`.


D185 continued from audited D184 at tick 153,600. All 53 legal-root forecasts
and rollback checks passed; the indexed request used 4,713 prompt tokens and
returned schema-valid `landscape_district_0`. Native delivery of 800 ticks,
independent replay through tick 154,400, and successor audit passed. Population
held at 223 and culture at 15. Food access held at 49 and fountain access at 0.
Food stocks recovered 500 to 2,500; coverage held at 117 and health rose 47 to
49, while treasury fell -2,216 to -2,292. Entertainment remained 0 in the
actual state, and all 53 legal-root forecasts predict average entertainment 0
at 4,800 ticks. Prosperity and favor remain 0. This recovery checkpoint does
not establish a stable policy effect. Prepared case:
`runs/tarraco/2026-12-05/20261205T085127.018723Z_native-order-successor_404ed516/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T085127.018723Z_native-order-successor_404ed516/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T085127.018723Z_native-order-successor_404ed516/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T093849.337780Z_native-successor-replay_62586b4e/`.


D186 continued from audited D185 at tick 154,400. All 52 legal-root forecasts
and rollback checks passed; the indexed request used 4,630 prompt tokens and
returned schema-valid `expand_housing`. Native delivery of 800 ticks,
independent replay through tick 155,200, and successor audit passed. Population
held at 223 and culture at 15. Residents with food fell 49 to 47; fountain
access remained 0. Food stocks rose 2,500 to 2,600, coverage held at 117, and
health rose 49 to 51, while treasury fell -2,292 to -2,395. Entertainment
remained 0 in the actual state, and all 52 legal-root forecasts predict average
entertainment 0 at 4,800 ticks. Prosperity and favor remain 0. This one-step
result does not establish a stable policy effect. Prepared case:
`runs/tarraco/2026-12-05/20261205T094456.131146Z_native-order-successor_b171f482/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T094456.131146Z_native-order-successor_b171f482/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T094456.131146Z_native-order-successor_b171f482/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T103149.173813Z_native-successor-replay_e00ac680/`.


D187 continued from audited D186 at tick 155,200. All 50 legal-root forecasts
and rollback checks passed; the indexed request used 5,115 prompt tokens and
returned schema-valid `add_market_district_3`. Native delivery of 800 ticks,
the 50-branch forecast replay, independent replay through tick 156,000, and
successor audit passed. Population held at 223 and culture at 15. Food access
held at 47 and fountain access at 0. Food stocks fell 2,600 to 600, coverage
fell 117 to 84, treasury fell -2,395 to -2,477, and health rose 51 to 53.
Entertainment remained 0 in the actual state, and all 50 legal-root forecasts
predict average entertainment 0 at 4,800 ticks. Prosperity and favor remain 0.
This one-step result does not establish a stable policy effect. Prepared case:
`runs/tarraco/2026-12-05/20261205T103812.815849Z_native-order-successor_876cf9a6/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T103812.815849Z_native-order-successor_876cf9a6/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T103812.815849Z_native-order-successor_876cf9a6/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T112324.050313Z_native-successor-replay_d836a8d0/`.


D188 continued from audited D187 at tick 156,000. All 50 legal-root forecasts
and rollback checks passed; the indexed request used 5,273 prompt tokens and
returned schema-valid `protect_farm_40_engineers`. Native delivery of 800 ticks,
the 50-branch forecast replay, independent replay through tick 156,800, and
successor audit passed. Population held at 223 and culture at 15. Food access
held at 47 and fountain access at 0. Food stocks rose 600 to 2,700 and health
rose 53 to 55; coverage fell 84 to 15 and treasury fell -2,477 to -2,551.
Entertainment remained 0 in the actual state, and all 50 legal-root forecasts
predict average entertainment 0 at 4,800 ticks. Prosperity and favor remain 0.
This one-step result does not establish a stable policy effect. Prepared case:
`runs/tarraco/2026-12-05/20261205T113011.509190Z_native-order-successor_c0441917/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T113011.509190Z_native-order-successor_c0441917/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T113011.509190Z_native-order-successor_c0441917/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T121605.362962Z_native-successor-replay_de5857e6/`.


D189 continued from audited D188 at tick 156,800. All 50 legal-root forecasts
and rollback checks passed; the indexed request used 5,326 prompt tokens and
returned schema-valid `expand_housing`. Native delivery of 800 ticks, the
50-branch forecast replay, independent replay through tick 157,600, and
successor audit passed. Population held at 223 and culture at 15. Food access
held at 47 and fountain access at 0. Food stocks held at 2,700, while coverage
rose 15 to 60, treasury fell -2,551 to -2,657, and health rose 55 to 57.
Entertainment remained 0 in the actual state, and all 50 legal-root forecasts
predict average entertainment 0 at 4,800 ticks. Prosperity and favor remain 0.
This one-step result does not establish a stable policy effect. Prepared case:
`runs/tarraco/2026-12-05/20261205T122159.369127Z_native-order-successor_f22eab55/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T122159.369127Z_native-order-successor_f22eab55/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T122159.369127Z_native-order-successor_f22eab55/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T130734.045905Z_native-successor-replay_b1da14ed/`.


D190 continued from audited D189 at tick 157,600. All 48 legal-root forecasts
and rollback checks passed; the indexed request used 4,211 prompt tokens and
returned schema-valid `landscape_district_3`. Native delivery of 800 ticks,
the 48-branch forecast replay, independent replay through tick 158,400, and
successor audit passed. Population held at 223 and culture at 15. Food access
held at 47 and fountain access at 0. Food stocks rose 2,700 to 2,800 and
coverage rose 60 to 117; treasury fell -2,657 to -2,753 and health fell 57 to
55. Entertainment remained 0 in the actual state, and all 48 legal-root
forecasts predict average entertainment 0 at 4,800 ticks. Prosperity and favor
remain 0. This one-step result does not establish a stable policy effect.
Prepared case:
`runs/tarraco/2026-12-05/20261205T131335.589959Z_native-order-successor_3204fc45/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T131335.589959Z_native-order-successor_3204fc45/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T131335.589959Z_native-order-successor_3204fc45/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T135742.332048Z_native-successor-replay_482a6c97/`.


D191 continued from audited D190 at tick 158,400. All 49 legal-root forecasts
and rollback checks passed. The first controller attempt stopped during
independent replay after 8 branches when Windows denied replacing the forecast
receipt; it made zero model calls and delivered no action. Replaying the
prepared case independently then verified all 49 branches with no errors, and
the controller reused that certified case. The indexed request used 4,278
prompt tokens and returned schema-valid `add_library_district_0`. Native
delivery of 800 ticks, independent replay through tick 159,200, and successor
audit passed. Population held at 223 and culture at 15. Food access held at 47
and fountain access at 0. Food stocks rose 2,800 to 2,900, coverage held at
117, treasury fell -2,753 to -2,875, and health fell 55 to 53. Entertainment
remained 0 in the actual state, and all 49 legal-root forecasts predict average
entertainment 0 at 4,800 ticks. Prosperity and favor remain 0. This one-step
result does not establish a stable policy effect. Prepared case:
`runs/tarraco/2026-12-05/20261205T150342.708481Z_native-order-successor_74eef93a/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T150342.708481Z_native-order-successor_74eef93a/`;
initial failed attempt: `runs/tarraco/2026-12-05/20261205T140340.346722Z_native-order-successor_9974c65e/`;
forecast replay recovery: `runs/tarraco/2026-12-05/20261205T141446.417878Z_native-order-forecast-replay_3876c2d4/`;
forecast receipt: `runs/tarraco/2026-12-05/20261205T150342.708481Z_native-order-successor_74eef93a/case-00/forecast-replay.json`;


D192 continued from audited D191 at tick 159,200. All 53 legal-root forecasts
and rollback checks passed; the indexed request used 4,532 prompt tokens and
returned schema-valid `add_granary_district_0`. Native delivery of 800 ticks,
the 53-branch forecast replay, independent replay through tick 160,000, and
successor audit passed. Population held at 223 and culture at 15. Food access
rose 47 to 72 and fountain access held at 0. Food stocks fell 2,900 to 900,
coverage held at 117, treasury fell -2,875 to -3,029, and health fell 53 to 51.
Entertainment remained 0 in the actual state, and all 53 legal-root forecasts
predict average entertainment 0 at 4,800 ticks. Prosperity and favor remain 0.
This one-step result does not establish a stable policy effect. Prepared case:
`runs/tarraco/2026-12-05/20261205T151547.640592Z_native-order-successor_c06587cf/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T151547.640592Z_native-order-successor_c06587cf/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T151547.640592Z_native-order-successor_c06587cf/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T160448.189974Z_native-successor-replay_b91d42d0/`.


D193 continued from audited D192 at tick 160,000. All 53 legal-root forecasts
and rollback checks passed; the indexed request used 4,023 prompt tokens and
returned schema-valid `add_granary_district_0` again. Native delivery of 800
ticks, the 53-branch forecast replay, independent replay through tick 160,800,
and successor audit passed. Population held at 223 and culture at 15. Food
access held at 72 and fountain access at 0. Food stocks rose 900 to 1,000;
coverage fell 117 to 15, treasury fell -3,029 to -3,184, and health fell 51 to
49. Entertainment remained 0 in the actual state, and all 53 legal-root
forecasts predict average entertainment 0 at 4,800 ticks. Prosperity and favor
remain 0. The same granary root was selected on consecutive checkpoints, but
two choices do not establish selection stability or a general policy effect.
Prepared case:
`runs/tarraco/2026-12-05/20261205T161101.993271Z_native-order-successor_bd08c28a/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T161101.993271Z_native-order-successor_bd08c28a/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T161101.993271Z_native-order-successor_bd08c28a/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T165956.325250Z_native-successor-replay_95cc2bdd/`.


D194 continued from audited D193 at tick 160,800. All 53 legal-root forecasts
and rollback checks passed; the indexed request used 4,163 prompt tokens and
returned schema-valid `establish_water_supply_district_1`. Native delivery of
800 ticks, the 53-branch forecast replay, independent replay through tick
161,600, and successor audit passed. Population held at 223 and culture at 15.
Food access held at 72 and fountain access at 0. Food stocks held at 1,000;
coverage fell 117 to 15, treasury fell -3,184 to -3,341, and health fell 49 to
37. Entertainment remained 0 in the actual state, and all 53 legal-root
forecasts predict average entertainment 0 at 4,800 ticks. Prosperity and favor
remain 0. This one-step result does not establish a stable policy effect.
Prepared case:
`runs/tarraco/2026-12-05/20261205T170559.466275Z_native-order-successor_0f06fd99/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T170559.466275Z_native-order-successor_0f06fd99/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T170559.466275Z_native-order-successor_0f06fd99/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T175530.690146Z_native-successor-replay_bdb8bef8/`.


D195 continued from audited D194 at tick 161,600. All 53 legal-root forecasts
and rollback checks passed; the indexed request used 4,139 prompt tokens and
returned schema-valid `expand_housing` (candidate index 52). Native delivery of
800 ticks, the 53-branch forecast replay, independent replay through tick
162,400, and successor audit passed. Population held at 223 and culture at 15.
Food access held at 72 and fountain access at 0. Food stocks rose 1,000 to
1,100, coverage rose 15 to 117, treasury fell -3,341 to -3,409, and health
rose 37 to 39. Entertainment remained 0 in the actual state, and all 53
legal-root forecasts predict average entertainment 0 at 4,800 ticks.
Prosperity and favor remain 0. This one-step result does not establish a
stable policy effect or campaign progress. Prepared case:
`runs/tarraco/2026-12-05/20261205T180142.968287Z_native-order-successor_081a7eb5/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T180142.968287Z_native-order-successor_081a7eb5/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T180142.968287Z_native-order-successor_081a7eb5/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T185150.683311Z_native-successor-replay_5aab7f94/`.


D196 continued from audited D195 at tick 162,400. All 10 legal-root forecasts
and rollback checks passed; the indexed request used 2,381 prompt tokens and
returned schema-valid `send_lavish_gift` (candidate index 1). Native delivery
of 800 ticks, the 10-branch forecast replay, independent replay through tick
163,200, and successor audit passed. Population rose 223 to 232 and culture
held at 15. Food access rose 72 to 79 and fountain access remained 0. Food
stocks fell 1,100 to 900, coverage held at 117, treasury fell -3,409 to
-3,457, personal savings fell 244 to 30, and health rose 39 to 41. Favor
remained 0 despite the selected gift root. Entertainment remained 0 in the
actual state and all 10 legal-root forecasts at 4,800 ticks. The combined
changes over one delivery do not establish that the selected root caused the
population and health changes or that the policy is improving. Prepared case:
`runs/tarraco/2026-12-05/20261205T185747.368397Z_native-order-successor_1cffadb8/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T185747.368397Z_native-order-successor_1cffadb8/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T185747.368397Z_native-order-successor_1cffadb8/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T190851.302848Z_native-successor-replay_76da1945/`.


D197 continued from audited D196 at tick 163,200. The first controller attempt
stopped before forecast preparation with `HTTP Error 404: Not Found` and
`Prior model placement has not unloaded`; it made zero model calls and
delivered no action. After confirming Ollama had no loaded model, a fresh
attempt from the same D196 source succeeded. All 8 legal-root forecasts and
rollback checks passed; the indexed request used 2,272 prompt tokens and
returned schema-valid `send_modest_gift` (candidate index 1). Native delivery
of 800 ticks, the 8-branch forecast replay, independent replay through tick
164,000, and successor audit passed. Population fell 232 to 227 and culture
held at 15. Food access held at 79 and fountain access remained 0. Food stocks
rose 900 to 1,000, coverage held at 117, treasury fell -3,457 to -3,505,
personal savings fell 30 to 15, health rose 41 to 43, and favor rose 0 to 1.
Entertainment remained 0 in the actual state and all 8 legal-root forecasts
at 4,800 ticks. This one-step result does not establish a stable policy effect
or campaign improvement. Failed attempt:
`runs/tarraco/2026-12-05/20261205T191220.180265Z_native-order-successor_a2c9b201/`;
prepared case:
`runs/tarraco/2026-12-05/20261205T191430.183213Z_native-order-successor_50c4edf9/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T191430.183213Z_native-order-successor_50c4edf9/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T191430.183213Z_native-order-successor_50c4edf9/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T192337.113049Z_native-successor-replay_b912e94c/`.


D198 continued from audited D197 at tick 164,000. The first controller attempt
stopped before forecast preparation because D197's Ollama model placement was
still loaded; it made zero model calls and delivered no action. After waiting
for the reported automatic unload, a fresh attempt from the same D197 source
succeeded. All 7 legal-root forecasts and rollback checks passed; the indexed
request used 2,216 prompt tokens and returned schema-valid
`landscape_district_3` (candidate index 5). Native delivery of 800 ticks, the
7-branch forecast replay, independent replay through tick 164,800, and
successor audit passed. Population held at 227, culture at 15, and food access
at 79; fountain access remained 0. Food stocks held at 1,000, coverage fell
117 to 15, treasury fell -3,505 to -3,568, personal savings rose 15 to 23,
and health rose 43 to 45. Favor held at 1. Entertainment remained 0 in the
actual state and all 7 legal-root forecasts at 4,800 ticks. The coverage loss
is a material setback; one result does not establish a stable policy effect.
First failed attempt:
`runs/tarraco/2026-12-05/20261205T192655.691687Z_native-order-successor_e1893672/`;
prepared case:
`runs/tarraco/2026-12-05/20261205T192830.479195Z_native-order-successor_7a624a08/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T192830.479195Z_native-order-successor_7a624a08/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T192830.479195Z_native-order-successor_7a624a08/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T193651.001498Z_native-successor-replay_38c34fa2/`.


D199 continued from audited D198 at tick 164,800. The initial controller
attempt stopped before forecast preparation while the prior Ollama placement
was still loaded; it made zero model calls and delivered no action. After
confirming the model had unloaded, a fresh attempt from the same D198 source
succeeded. All 7 legal-root forecasts and rollback checks passed; the indexed
request used 2,245 prompt tokens and returned schema-valid
`landscape_district_2` (candidate index 6). Native delivery of 800 ticks, the
7-branch forecast replay, independent replay through tick 165,600, and
successor audit passed. Population held at 227, culture at 15, food access at
79, and fountain access at 0. Food stocks rose 1,000 to 1,100, coverage held
at 15, treasury fell -3,568 to -3,671, personal savings rose 23 to 31, and
health rose 45 to 47. Favor held at 1. Entertainment remained 0 in the actual
state and all 7 legal-root forecasts at 4,800 ticks. The coverage loss from
D198 was not recovered; these one-step results do not establish a stable
policy effect. Failed attempt:
`runs/tarraco/2026-12-05/20261205T194006.687009Z_native-order-successor_a8a06552/`;
prepared case:
`runs/tarraco/2026-12-05/20261205T194138.137476Z_native-order-successor_f44cf17f/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T194138.137476Z_native-order-successor_f44cf17f/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T194138.137476Z_native-order-successor_f44cf17f/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T194956.210061Z_native-successor-replay_09b91e75/`.


D200 continued from audited D199 at tick 165,600. All 7 legal-root forecasts
and rollback checks passed; the indexed request used 2,262 prompt tokens and
returned schema-valid `adjust_tax_up` (candidate index 5). Native delivery of
800 ticks, the 7-branch forecast replay, independent replay through tick
166,400, and successor audit passed. Population held at 227, culture at 15,
food access at 79, and fountain access at 0. Food stocks rose 1,100 to 1,200,
coverage recovered 15 to 117, yearly collections rose 4 to 8, and health rose
47 to 49. Treasury fell -3,671 to -3,720, personal savings rose 31 to 39, and
favor held at 1. Entertainment remained 0 in the actual state and all 7
legal-root forecasts at 4,800 ticks. The broad change is encouraging but one
checkpoint does not attribute the recovery to the selected action or establish
a sustainable policy. Prepared case:
`runs/tarraco/2026-12-05/20261205T195450.214783Z_native-order-successor_d88f6435/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T195450.214783Z_native-order-successor_d88f6435/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T195450.214783Z_native-order-successor_d88f6435/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T200316.111275Z_native-successor-replay_4f29b653/`.


D201 continued from audited D200 at tick 166,400. All 7 legal-root forecasts
and rollback checks passed; the indexed request used 2,258 prompt tokens and
returned schema-valid `adjust_tax_up` again (candidate index 5). Native
delivery of 800 ticks, the 7-branch forecast replay, independent replay through
tick 167,200, and successor audit passed. Population fell 227 to 222 and
culture held at 15. Food access held at 79, fountain access at 0, and coverage
held at 117. Food stocks held at 1,200, yearly collections rose 8 to 12,
treasury fell -3,720 to -3,769, personal savings rose 39 to 47, and health
rose 49 to 51. Favor fell 1 to 0. Entertainment remained 0 in the actual
state and all 7 legal-root forecasts at 4,800 ticks. The same root was chosen
twice consecutively, which does not establish selection stability; the
population and favor losses also make the prior broad recovery provisional.
Prepared case:
`runs/tarraco/2026-12-05/20261205T200802.936335Z_native-order-successor_1da02a4f/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T200802.936335Z_native-order-successor_1da02a4f/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T200802.936335Z_native-order-successor_1da02a4f/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T201628.386460Z_native-successor-replay_0a07196d/`.


D202 continued from audited D201 at tick 167,200. All 7 legal-root forecasts
and rollback checks passed; the indexed request used 2,262 prompt tokens and
returned schema-valid `adjust_tax_up` for a third consecutive checkpoint.
Native delivery of 800 ticks, the 7-branch forecast replay, independent replay
through tick 168,000, and successor audit passed. Population held at 222,
culture at 15, food access at 79, and coverage at 117. Food stocks rose 1,200
to 1,300, yearly collections rose 12 to 17, and personal savings rose 47 to
55. Treasury fell -3,769 to -3,817, health fell 51 to 49, and favor remained
0. Entertainment remained 0 in the actual state and all 7 legal-root
forecasts at 4,800 ticks. Three consecutive choices are not independent
stability evidence; the falling health and treasury remain constraints.
Prepared case:
`runs/tarraco/2026-12-05/20261205T202120.501475Z_native-order-successor_411895c6/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T202120.501475Z_native-order-successor_411895c6/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T202120.501475Z_native-order-successor_411895c6/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T202941.747231Z_native-successor-replay_797fcc3c/`.


D203 continued from audited D202 at tick 168,000. All 7 legal-root forecasts
and rollback checks passed; the indexed request used 2,271 prompt tokens and
returned `adjust_tax_up` for a fourth consecutive checkpoint. Native delivery
of 800 ticks, the 7-branch forecast replay, independent replay through tick
168,800, and successor audit passed. Population fell 222 to 215 and culture
held at 15. Food access fell 79 to 61, coverage fell 117 to 67, and fountain
access remained 0. Food stocks rose 1,300 to 1,300 (held), yearly collections
rose 17 to 22, treasury fell -3,817 to -3,865, personal savings rose 55 to 63,
and health fell 49 to 47. Favor remained 0. Entertainment remained 0 in the
actual state and all 7 legal-root forecasts at 4,800 ticks. Four repeated tax
selections do not establish stability; this delivery reversed prior population
and service gains. Prepared case:
`runs/tarraco/2026-12-05/20261205T203437.874635Z_native-order-successor_664070aa/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T203437.874635Z_native-order-successor_664070aa/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T203437.874635Z_native-order-successor_664070aa/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T204302.526021Z_native-successor-replay_19383025/`.


D204 continued from audited D203 at tick 168,800. All 7 legal-root forecasts
and rollback checks passed; the indexed request used 2,276 prompt tokens and
returned `adjust_tax_up` for a fifth consecutive checkpoint. Native delivery
of 800 ticks, the 7-branch forecast replay, independent replay through tick
169,600, and successor audit passed. Population fell 215 to 205 and culture
held at 15. Food access fell 61 to 59, coverage fell 67 to 15, and fountain
access remained 0. Food stocks held at 1,300, yearly collections held at 22,
treasury fell -3,865 to -3,919, personal savings rose 63 to 71, and health
fell 47 to 45. Favor remained 0. Entertainment remained 0 in the actual state
and all 7 legal-root forecasts at 4,800 ticks. Five consecutive tax choices
are not evidence of selection stability; this result reverses population,
food, coverage, and health gains while collections do not rise. Prepared case:
`runs/tarraco/2026-12-05/20261205T204756.891240Z_native-order-successor_7a014f5d/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T204756.891240Z_native-order-successor_7a014f5d/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T204756.891240Z_native-order-successor_7a014f5d/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T205628.237607Z_native-successor-replay_2e5bd633/`.


D205 continued from audited D204 at tick 169,600. All 7 legal-root forecasts
and rollback checks passed; the indexed request used 2,191 prompt tokens and
returned schema-valid `adjust_tax_down` after five consecutive tax increases.
Native delivery of 800 ticks, the 7-branch forecast replay, independent replay
through tick 170,400, and successor audit passed. Population fell 205 to 191
and culture held at 15. Food access fell 59 to 54, coverage rose 15 to 84,
and fountain access remained 0. Food stocks held at 1,300, yearly collections
rose 22 to 23, treasury fell -3,919 to -3,970, personal savings rose 71 to
79, and health rose 45 to 50. Favor remained 0. Entertainment remained 0 in
the actual state and all 7 legal-root forecasts at 4,800 ticks. The coverage
and health rebound does not offset the continued population and food-access
loss or establish a stable policy. Prepared case:
`runs/tarraco/2026-12-05/20261205T210123.733163Z_native-order-successor_727503d4/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T210123.733163Z_native-order-successor_727503d4/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T210123.733163Z_native-order-successor_727503d4/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T210957.378747Z_native-successor-replay_9fc515a7/`.


D206 continued from audited D205 at tick 170,400. All 9 legal-root forecasts
and rollback checks passed; the indexed request used 2,423 prompt tokens and
returned schema-valid `adjust_tax_down` again. Native delivery of 800 ticks,
the 9-branch forecast replay, independent replay through tick 171,200, and
successor audit passed. Population held at 191, culture at 15, and food access
at 54; fountain access remained 0. Food stocks rose 1,300 to 1,400, coverage
rose 84 to 110, yearly collections rose 23 to 27, personal savings rose 79 to
87, and health held at 50. Treasury fell -3,970 to -4,019 and favor held at
0. Entertainment remained 0 in the actual state and all 9 legal-root forecasts
at 4,800 ticks. The repeated lower-tax choice accompanied recovery in coverage
and health, but the deficit still worsened and one checkpoint does not
establish sustained improvement. Prepared case:
`runs/tarraco/2026-12-05/20261205T211453.882223Z_native-order-successor_fbbc0ec6/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T211453.882223Z_native-order-successor_fbbc0ec6/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T211453.882223Z_native-order-successor_fbbc0ec6/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T212519.642798Z_native-successor-replay_15e3bccb/`.


D207 continued from audited D206 at tick 171,200. All 9 legal-root forecasts
and rollback checks passed; the indexed request used 2,434 prompt tokens and
returned schema-valid `adjust_tax_down` again. Native delivery of 800 ticks,
the 9-branch forecast replay, independent replay through tick 172,000, and
successor audit passed. Population held at 191, culture at 15, food access at
54, coverage at 110, health at 50, and fountain access at 0. Food stocks rose
1,400 to 1,500, yearly collections rose 27 to 31, and personal savings rose
87 to 95. Treasury fell -4,019 to -4,068; favor remained 0. Entertainment
remained 0 in the actual state and all 9 legal-root forecasts at 4,800 ticks.
Two consecutive lower-tax choices coincide with steadier service and health,
but the deficit continues to worsen and this short run does not establish a
reliable policy effect. Prepared case:
`runs/tarraco/2026-12-05/20261205T213001.577671Z_native-order-successor_91cb1f13/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T213001.577671Z_native-order-successor_91cb1f13/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T213001.577671Z_native-order-successor_91cb1f13/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T214028.571499Z_native-successor-replay_95e16ec6/`.


D208 continued from audited D207 at tick 172,000. All 9 legal-root forecasts
and rollback checks passed; the indexed request used 2,397 prompt tokens and
returned schema-valid `adjust_tax_down` for a third consecutive checkpoint.
Native delivery of 800 ticks, the 9-branch forecast replay, independent replay
through tick 172,800, and successor audit passed. Population rose 191 to 197,
culture held at 15, and food access rose 54 to 57. Coverage held at 110,
health at 50, and fountain access at 0. Food stocks rose 1,500 to 1,600,
personal savings rose 95 to 103, and treasury fell -4,068 to -4,118. Yearly
collections were 0 at this checkpoint, down from 31; favor remained 0.
Entertainment remained 0 in the actual state and all 9 legal-root forecasts
at 4,800 ticks. Population and food access improved in this single delivery,
but collections and treasury have not recovered. Prepared case:
`runs/tarraco/2026-12-05/20261205T214513.154343Z_native-order-successor_f6492843/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T214513.154343Z_native-order-successor_f6492843/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T214513.154343Z_native-order-successor_f6492843/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T215542.991506Z_native-successor-replay_3053391d/`.


D209 continued from audited D208 at tick 172,800. All 9 legal-root forecasts
and rollback checks passed; the indexed request used 2,403 prompt tokens and
returned schema-valid `adjust_tax_down` for a fourth consecutive checkpoint.
Native delivery of 800 ticks, the 9-branch forecast replay, independent replay
through tick 173,600, and successor audit passed. Population held at 197,
culture at 15, food access at 57, health at 50, and fountain access at 0.
Coverage fell 110 to 15, food stocks fell 1,600 to 1,500, treasury fell
-4,118 to -4,172, personal savings rose 103 to 111, and yearly collections
were 0 again. Favor remained 0. Entertainment remained 0 in the actual state
and all 9 legal-root forecasts at 4,800 ticks. The coverage collapse and zero
collections show the prior gains were not stable. Prepared case:
`runs/tarraco/2026-12-05/20261205T220105.751518Z_native-order-successor_2ea3bc58/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T220105.751518Z_native-order-successor_2ea3bc58/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T220105.751518Z_native-order-successor_2ea3bc58/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T221145.863788Z_native-successor-replay_22a20735/`.


D210 continued from audited D209 at tick 173,600. All 9 legal-root forecasts
and rollback checks passed; the indexed request used 2,435 prompt tokens and
returned schema-valid `adjust_tax_down` for a fifth consecutive checkpoint.
Native delivery of 800 ticks, the 9-branch forecast replay, independent replay
through tick 174,400, and successor audit passed. Population held at 197,
culture at 15, food access at 57, health at 50, and fountain access at 0.
Coverage held at 15, food stocks rose 1,500 to 1,600, personal savings rose
111 to 119, treasury fell -4,172 to -4,226, and yearly collections remained
0. Favor remained 0. Entertainment was 0 in the actual state and all nine
branches: eight forecast it at tick 4,800; the remaining branch terminated at
tick 1,787 with entertainment 0. Five repeated lower-tax selections have not
recovered coverage or collections, and the deficit continues to grow. Prepared
case: `runs/tarraco/2026-12-05/20261205T221629.844202Z_native-order-successor_a82fd9d1/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T221629.844202Z_native-order-successor_a82fd9d1/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T221629.844202Z_native-order-successor_a82fd9d1/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T222717.215718Z_native-successor-replay_df3d7b67/`.


D211 continued from audited D210 at tick 174,400. All 9 legal-root forecasts
and rollback checks passed; the indexed request used 2,407 prompt tokens and
returned schema-valid `adjust_tax_down` for a sixth consecutive checkpoint.
Native delivery of 800 ticks, the 9-branch forecast replay, independent replay
through tick 175,200, and successor audit passed. Population fell 197 to 185,
culture held at 15, and food access fell 57 to 52. Coverage rose 15 to 98,
food stocks held at 1,600, yearly collections rose 0 to 1, treasury fell
-4,226 to -4,279, personal savings rose 119 to 127, and health held at 50.
Fountain access and favor remained 0. Entertainment remained 0 in the actual
state and all 9 branch end states. The coverage and collections recovery is
small relative to ongoing population, food access, and treasury decline.
Prepared case:
`runs/tarraco/2026-12-05/20261205T223207.818651Z_native-order-successor_a8c03aa4/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T223207.818651Z_native-order-successor_a8c03aa4/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T223207.818651Z_native-order-successor_a8c03aa4/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T224247.322436Z_native-successor-replay_9f9b9461/`.


D212 continued from audited D211 at tick 175,200. All 9 legal-root forecasts
and rollback checks passed; the indexed request used 2,378 prompt tokens and
returned schema-valid `adjust_tax_down` for a seventh consecutive checkpoint.
Native delivery of 800 ticks, the 9-branch forecast replay, independent replay
through tick 176,000, and successor audit passed. Population held at 185,
culture at 15, food access at 52, coverage rose 15 to 98, and health held at
50. Food stocks rose 1,600 to 1,700, yearly
collections rose 1 to 2, personal savings rose 127 to 135, and treasury fell
-4,279 to -4,332. Fountain access and favor remained 0. Entertainment was 0
in the actual state and all nine forecast branch end states. Despite rising
coverage and collections, the deficit keeps worsening and population has
fallen over recent steps. Prepared case:
`runs/tarraco/2026-12-05/20261205T224734.104087Z_native-order-successor_c5227762/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T224734.104087Z_native-order-successor_c5227762/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T224734.104087Z_native-order-successor_c5227762/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T225814.941093Z_native-successor-replay_69e309da/`.


D213 continued from audited D212 at tick 176,000. All 9 legal-root forecasts
and rollback checks passed; the indexed request used 2,410 prompt tokens and
returned schema-valid `adjust_tax_down` for an eighth consecutive checkpoint.
Native delivery of 800 ticks, the 9-branch forecast replay, independent replay
through tick 176,800, and successor audit passed. Population held at 185,
culture at 15, food access at 52, coverage at 98, health at 50, and fountain
access at 0. Food stocks fell 1,700 to 1,100; personal savings rose 135 to
143, treasury fell -4,332 to -4,387, and yearly collections held at 2. Favor
remained 0. Entertainment was 0 in the actual state and all 9 branch end
states. Population and coverage held in this step, but the 600-unit food-stock
loss and continuing deficit need attention. Prepared case:
`runs/tarraco/2026-12-05/20261205T230309.546775Z_native-order-successor_74733744/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T230309.546775Z_native-order-successor_74733744/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T230309.546775Z_native-order-successor_74733744/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T231358.380868Z_native-successor-replay_194ee6f3/`.


D214 continued from audited D213 at tick 176,800. All 9 legal-root forecasts
and rollback checks passed; the indexed request used 2,393 prompt tokens and
returned schema-valid `adjust_tax_down` for a ninth consecutive checkpoint.
Native delivery of 800 ticks, the 9-branch forecast replay, independent replay
through tick 177,600, and successor audit passed. Population held at 185,
culture at 15, food access at 52, and health at 50. Coverage fell 98 to 15,
food stocks rose 1,100 to 1,800, personal savings rose 143 to 151, treasury
fell -4,387 to -4,442, and yearly collections held at 2. Fountain access and
favor remained 0. Entertainment was 0 in the actual state and all 9 branch end
states. The food-reserve recovery was accompanied by another severe coverage
drop; neither trajectory is stable yet. Prepared case:
`runs/tarraco/2026-12-05/20261205T231841.711932Z_native-order-successor_cd08716e/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T231841.711932Z_native-order-successor_cd08716e/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T231841.711932Z_native-order-successor_cd08716e/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T232932.083580Z_native-successor-replay_2c5a7b7f/`.


D215 continued from audited D214 at tick 177,600. All 9 legal-root forecasts
and rollback checks passed; the indexed request used 2,372 prompt tokens and
returned schema-valid `adjust_tax_down` for a tenth consecutive checkpoint.
Native delivery of 800 ticks, the 9-branch forecast replay, independent replay
through tick 178,400, and successor audit passed. Population held at 185,
culture at 15, food access at 52, coverage at 15, and health at 50. Food
stocks rose 1,800 to 1,900, personal savings rose 151 to 159, treasury fell
-4,442 to -4,498, and yearly collections held at 2. Fountain access and favor
remained 0. Entertainment was 0 in the actual state and all 9 branch end
states. The continued tax reductions have not restored coverage or collections,
and treasury continues to fall. Prepared case:
`runs/tarraco/2026-12-05/20261205T233418.797740Z_native-order-successor_9d0f4ed2/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T233418.797740Z_native-order-successor_9d0f4ed2/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T233418.797740Z_native-order-successor_9d0f4ed2/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T234511.590666Z_native-successor-replay_08acb6d0/`.


D216 continued from audited D215 at tick 178,400. All 8 legal-root forecasts
and rollback checks passed; the indexed request used 2,367 prompt tokens and
returned schema-valid `adjust_wages_down`, ending the run of repeated tax-root
choices. Native delivery of 800 ticks, the 8-branch forecast replay,
independent replay through tick 179,200, and successor audit passed. Population
held at 185, culture at 15, food access at 52, and health at 50. Coverage rose
15 to 98, food stocks fell 1,900 to 1,200, personal savings rose 159 to 167,
treasury fell -4,498 to -4,554, and yearly collections held at 2. Fountain
access and favor remained 0. Entertainment was 0 in the actual state and all 8
branch end states. The coverage rebound coincided with a 700-unit stock loss
and a larger deficit; neither can be treated as a durable improvement yet.
Prepared case:
`runs/tarraco/2026-12-05/20261205T234958.452611Z_native-order-successor_c2c96f35/case-00/`;
run: `runs/tarraco/2026-12-05/20261205T234958.452611Z_native-order-successor_c2c96f35/`;
forecast replay: `runs/tarraco/2026-12-05/20261205T234958.452611Z_native-order-successor_c2c96f35/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-05/20261205T235957.616369Z_native-successor-replay_46c771c1/`.


D217 continued from audited D216 at tick 179,200. All 8 legal-root forecasts
and rollback checks passed; the indexed request used 2,385 prompt tokens and
returned schema-valid `adjust_wages_down`. Native delivery of 800 ticks, the
8-branch forecast replay, independent replay through tick 180,000, and successor
audit passed. Population held at 185, culture at 15, food access at 52, coverage
at 98, and health at 50. Food stocks rose 1,200 to 2,000, personal savings rose
167 to 175, treasury fell -4,554 to -4,610, and yearly collections held at 2.
Fountain access and favor remained 0. These are mixed short-horizon outcomes,
not evidence of sustained policy improvement. Two attempts stopped before model
inference because a stale temporary Ollama alias blocked setup; after clearing
the stale tag, D217 completed and passed all gates. Prepared case:
`runs/tarraco/2026-12-06/20261206T001111.971675Z_native-order-successor_43fcee75/case-00/`;
run: `runs/tarraco/2026-12-06/20261206T001111.971675Z_native-order-successor_43fcee75/`;
forecast replay: `runs/tarraco/2026-12-06/20261206T001111.971675Z_native-order-successor_43fcee75/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-06/20261206T002144.843995Z_native-successor-replay_3841a773/`.


D218 attempted to continue from D217 at tick 180,000, but stopped during the
first forecast branch before model inference. The `landscape_district_2` branch
reached tick 184,642 and the C Gym bridge terminated with `Bankruptcy -
treasury too low` after treasury crossed -5,000. The Gym wrapper reported
`terminated=true`, while native `victory_state` remained 0, so the planner
status was `terminated` rather than `won` or `lost`. The terminal-forecast gate
correctly rejected this wrapper-level bankruptcy under its current rule that
only native wins or losses may end a forecast early. D218 made no model call and
delivered no policy ticks; the actual campaign remains at the audited D217
state. Run archive: `runs/tarraco/2026-12-06/20261206T002754.046993Z_native-order-successor_1dc99eac/`.


After making the Gym bankruptcy endpoint explicit, D218 was retried from the
unchanged D217 state. All 8 legal-root forecasts and rollback checks passed;
the indexed menu used 2,424 prompt tokens and returned schema-valid
`adjust_wages_down`. Two roots (`landscape_district_2` and
`landscape_district_3`) were labeled `bankrupt` at tick 184,642, with the exact
Gym bridge bankruptcy message and treasury -5,003; native victory state stayed
0. Independent forecast replay and audit verified both outcomes. Native
delivery of 800 ticks and replay through tick 180,800 passed. Population held
at 185, culture at 15, food access at 52, coverage at 98, and health at 50.
Food stocks fell 2,000 to 1,300, personal savings rose 175 to 183, treasury
fell -4,610 to -4,665, and yearly collections held at 2. Fountain access and
favor remained 0. Making bankruptcy visible did not produce a durable recovery
choice: the model repeated the wage reduction and the deficit continued. Run:
`runs/tarraco/2026-12-06/20261206T003905.461942Z_native-order-successor_dd652328/`;
forecast receipt: `runs/tarraco/2026-12-06/20261206T003905.461942Z_native-order-successor_dd652328/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-06/20261206T005543.949689Z_native-successor-replay_25f69d1b/`.


D219 continued from audited D218 at tick 180,800. All 8 roots terminated in
Gym bankruptcy within the 4,800-tick forecast horizon at tick 184,642, with
treasury -5,003; each terminal message, state, and forecast replay was verified.
The indexed menu used 2,470 prompt tokens and returned schema-valid
`adjust_wages_down`. Native delivery of 800 ticks, independent forecast replay,
replay through tick 181,600, and successor audit passed. Population held at
185, culture at 15, food access at 52, and health at 50, while coverage fell
98 to 50. Food stocks rose 1,300 to 1,400, personal savings rose 183 to 191,
treasury fell -4,665 to -4,720, and yearly collections held at 2. Fountain
access and favor remained 0. Every 4,800-tick option now forecasts bankruptcy,
so these shorter forecasts do not establish that a viable recovery remains.
Run: `runs/tarraco/2026-12-06/20261206T010052.912469Z_native-order-successor_cc618f90/`;
forecast receipt: `runs/tarraco/2026-12-06/20261206T010052.912469Z_native-order-successor_cc618f90/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-06/20261206T011108.888134Z_native-successor-replay_3ac8f46d/`.


D220 continued from audited D219 at tick 181,600. The indexed menu used 2,470
prompt tokens and returned schema-valid `adjust_wages_down` for a fifth
consecutive checkpoint. All 8 full-horizon roots reached the explicit Gym
bankruptcy stop: seven at tick 183,842 and the selected wage-reduction root at
tick 184,642. The model selected the root with the longest forecasted
pre-bankruptcy interval; this is limited survival evidence, not recovery. Native
delivery of 800 ticks, independent forecast replay, replay through tick 182,400,
and successor audit passed. Population rose 185 to 187 and food access rose 52
to 53, but coverage fell 50 to 15, yearly collections fell 2 to 0, and treasury
fell -4,720 to -4,775. Food stocks rose 1,400 to 1,500, personal savings rose
191 to 199, and health held at 50. Fountain access and favor remained 0. One
initial run stopped before forecasting because the D219 model alias was still
loaded; after unload, the retry completed. Run:
`runs/tarraco/2026-12-06/20261206T011559.113221Z_native-order-successor_b478d50f/`;
forecast receipt: `runs/tarraco/2026-12-06/20261206T011559.113221Z_native-order-successor_b478d50f/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-06/20261206T012541.803889Z_native-successor-replay_a5b13be7/`.


D221 continued from audited D220 at tick 182,400. The indexed menu used 2,583
prompt tokens and selected `landscape_district_3`, the first root change after
five consecutive wage reductions. All 9 roots forecast Gym bankruptcy within
3,842 ticks; the two landscape roots and `adjust_wages_up` ended earlier at
3,042 ticks. Forecast replay verified each exact endpoint. Native delivery of
800 ticks, independent replay through tick 183,200, and successor audit passed.
Population held at 187 and food access held at 53; coverage rose 15 to 98, max house level rose to 3, and health held at 50. Stocks held at 1,500,
personal savings rose 199 to 207, yearly collections stayed at 0, and treasury
fell -4,775 to -4,881, leaving 119 denarii above the bankruptcy threshold.
Fountain access and favor remained 0. The coverage rebound is useful, but
solvency remains critical and the full forecast still ends in bankruptcy. Run:
`runs/tarraco/2026-12-06/20261206T013050.818963Z_native-order-successor_1f748c1f/`;
forecast receipt: `runs/tarraco/2026-12-06/20261206T013050.818963Z_native-order-successor_1f748c1f/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-06/20261206T014134.168858Z_native-successor-replay_26f8ba44/`.


D222 continued from audited D221 at tick 183,200. The indexed menu used 2,476
prompt tokens and selected `landscape_district_2`. All 8 roots forecast Gym
bankruptcy: the selected root at tick 1,442 and the remaining roots at tick
2,242. Independent forecast replay verified each endpoint. Native delivery of
800 ticks, replay through tick 184,000, and successor audit passed. Population
held at 187, food access at 53, coverage at 98, and health at 50. Food stocks
rose 1,500 to 1,600, but treasury fell -4,881 to -4,986, leaving only 14
denarii above the bankruptcy threshold; yearly collections stayed at 0.
Personal savings rose 207 to 215. Favor and fountain access remained 0. The
coverage and housing gains persist, but the selected root is forecast to reach
bankruptcy 642 ticks into the next interval if repeated. Run:
`runs/tarraco/2026-12-06/20261206T014643.257629Z_native-order-successor_c78e002b/`;
forecast receipt: `runs/tarraco/2026-12-06/20261206T014643.257629Z_native-order-successor_c78e002b/case-00/forecast-replay.json`;
successor replay: `runs/tarraco/2026-12-06/20261206T015632.172487Z_native-successor-replay_e213a991/`.


D223 attempted continuation from audited D222 at tick 184,000. Its schema-valid
response selected `adjust_wages_up` (candidate index 5 in the serialized root
order); the request exposed seven legal roots, all independently forecast to
reach Gym bankruptcy after 642 ticks. The selected branch exactly matched its
forecast through the native trace, ending at tick 184,642 with treasury -5,036,
Gym message `Bankruptcy - treasury too low`, and native victory state 0. No 800
tick decision completed. Native replay, resource verification, response
classification, and the updated partial-terminal successor audit passed. The
run's `status: error` records the stopped delivery interval; it is not a native
victory or defeat. This episode is terminal, so further continuation must start
from a separate solvent, audited Tarraco state. Run:
`runs/tarraco/2026-12-06/20261206T021824.351015Z_native-order-successor_56377a2e/`;
forecast replay: `runs/tarraco/2026-12-06/20261206T021058.000222Z_native-order-forecast-replay_59a5e776/`;
native replay: `runs/tarraco/2026-12-06/20261206T022140.968786Z_native-successor-replay_6a4da79e/`.


D224 branched from independently audited D176 at tick 146,400, a more solvent
checkpoint with population 225, culture 40, and treasury -1,474. The indexed
PydanticAI response passed its candidate-index schema (4,504 prompt tokens) and
selected `expand_housing`; independent forecast replay verified all 53 legal
roots through 4,800 ticks before dispatch. Native delivery completed all 800
ticks. Independent replay and successor audit verified the response binding,
trace, endpoint, diagnostics, and maps. At tick 147,200, population remained
225, culture was 15, coverage rose 36 to 81, food access held at 49, health rose
49 to 51, treasury fell to -1,573, food stocks rose to 2,200, yearly
collections rose 6 to 7, and savings rose to 92. The culture decline is a real
tradeoff despite better coverage. At the selected root's 4,800-tick forecast,
population was 218, culture 15, coverage 116, treasury -1,743, health 49, and
yearly collections 22; native victory remained false. This is a verified
coverage and revenue improvement over the forecast interval, not a campaign
win. Run: `runs/tarraco/2026-12-06/20261206T023811.971286Z_native-order-successor_f1ea62c8/`;
forecast replay: `runs/tarraco/2026-12-06/20261206T024015.197351Z_native-order-forecast-replay_e730efac/`;
native replay: `runs/tarraco/2026-12-06/20261206T032515.761183Z_native-successor-replay_5f18ebb2/`.


D225 continued from audited D224 at tick 147,200. Its indexed PydanticAI
response passed schema validation (4,244 prompt tokens) and selected
`add_library_district_0`. The full 49-root set was forecast and independently
replayed through 4,800 ticks before dispatch. Native delivery completed all 800
ticks; native replay and successor audit verified the response binding,
forecast receipt, trace, endpoint, diagnostics, and maps. At tick 148,000,
population held at 225 and culture at 15; food access held at 49, health rose
51 to 53, yearly collections rose 7 to 9, and savings rose 92 to 100. Coverage
slipped 81 to 79, food stocks fell 2,200 to 2,100, and treasury fell -1,573 to
-1,685. The library choice did not recover culture or retain all of D224's
coverage gain, though service health and collections improved. Native victory
remains false. Run:
`runs/tarraco/2026-12-06/20261206T033537.291535Z_native-order-successor_a17b0301/`;
forecast replay: `runs/tarraco/2026-12-06/20261206T033752.719440Z_native-order-forecast-replay_51ff396a/`;
native replay: `runs/tarraco/2026-12-06/20261206T041953.976797Z_native-successor-replay_4ab03876/`.


D226 continued from audited D225 at tick 148,000. Its indexed PydanticAI
response passed schema validation (4,502 prompt tokens) and selected
`protect_farm_40_prefecture`. The complete 51-root set passed the 4,800-tick
forecast and independent replay gates. Native delivery completed all 800 ticks;
native replay and successor audit verified response binding, trace, endpoint,
diagnostics, and maps. At tick 148,800, population held at 225, culture at 15,
and food access at 49. Health rose 53 to 55, collections rose 9 to 11, and
savings rose 100 to 108; coverage fell 79 to 67, treasury fell -1,685 to
-1,753, and stocks held at 2,100. This farm-protection choice improved health
and collections but did not recover coverage or culture. Native victory remains
false. Run:
`runs/tarraco/2026-12-06/20261206T042452.530345Z_native-order-successor_73e065ba/`;
forecast replay: `runs/tarraco/2026-12-06/20261206T042650.265421Z_native-order-forecast-replay_3d2ec5c0/`;
native replay: `runs/tarraco/2026-12-06/20261206T050906.645542Z_native-successor-replay_7e7ca6d8/`.


D227 continued from audited D226 at tick 148,800. The indexed PydanticAI
response passed schema validation (4,541 prompt tokens) and selected
`protect_farm_40_prefecture` again. All 51 legal roots passed the 4,800-tick
forecast and independent replay gates. Native delivery completed all 800 ticks;
native replay and successor audit verified the model binding, trace, endpoint,
diagnostics, and maps. At tick 149,600, coverage rose 67 to 150 and yearly
collections rose 11 to 15; population fell 225 to 223, health fell 55 to 53,
and treasury fell -1,753 to -1,819. Food access held at 49, stocks rose 2,100
to 2,200, and savings rose 108 to 116. This is a substantial service-coverage
gain with population, health, and treasury costs; culture remained 15 and native
victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T051400.655861Z_native-order-successor_81cfd880/`;
forecast replay: `runs/tarraco/2026-12-06/20261206T051558.607471Z_native-order-forecast-replay_2f289e07/`;
native replay: `runs/tarraco/2026-12-06/20261206T055811.068430Z_native-successor-replay_b03078d5/`.


D228 continued from audited D227 at tick 149,600. Its indexed PydanticAI
response passed schema validation (4,841 prompt tokens) and selected
`protect_farm_40_prefecture`. All 51 legal roots passed the 4,800-tick forecast
and independent replay gates. Native delivery completed all 800 ticks; native
replay and independent successor audit verified the model binding, trace,
endpoint, diagnostics, maps, and resource identity. At tick 150,400, population
fell 223 to 218, culture held at 15, food access held at 49, and coverage fell
150 to 120. Collections rose 15 to 19, while health fell 53 to 51, treasury
fell -1,819 to -1,885, food stocks fell 2,200 to 200, and savings rose 116 to
124. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T060305.467286Z_native-order-successor_039c7bcd/`;
forecast replay: `runs/tarraco/2026-12-06/20261206T060503.085949Z_native-order-forecast-replay_8de4cf2f/`;
native replay: `runs/tarraco/2026-12-06/20261206T064711.824032Z_native-successor-replay_416ce5b6/`.


D229 continued from audited D228 at tick 150,400. Its indexed PydanticAI
response passed schema validation (4,587 prompt tokens) and selected
`protect_farm_40_prefecture`. All 51 legal roots passed the 4,800-tick forecast
and independent replay gates. Native delivery completed all 800 ticks; native
replay and independent successor audit verified the model binding, trace,
endpoint, diagnostics, maps, and resource identity. At tick 151,200, population
held at 218, culture at 15, and food access at 49. Stocks recovered 200 to
2,300, collections rose 19 to 22, and savings rose 124 to 132. Coverage fell
120 to 116, health 51 to 49, and treasury -1,885 to -1,951. Native victory
remains false. Run:
`runs/tarraco/2026-12-06/20261206T065255.769282Z_native-order-successor_914e1da5/`;
forecast replay: `runs/tarraco/2026-12-06/20261206T065456.574437Z_native-order-forecast-replay_2b7b9bad/`;
native replay: `runs/tarraco/2026-12-06/20261206T073711.664347Z_native-successor-replay_cc76013b/`.


D230 continued from audited D229 at tick 151,200. Its indexed PydanticAI
response passed schema validation (4,659 prompt tokens) and selected
`protect_farm_40_prefecture`. All 51 legal roots passed the 4,800-tick forecast
and independent replay gates. Native delivery completed all 800 ticks; native
replay and independent successor audit verified the model binding, trace,
endpoint, diagnostics, maps, and resource identity. At tick 152,000, population
held at 218 and culture at 15. Food stocks held at 2,300, while fed residents
fell 49 to 47 and coverage fell sharply 116 to 15. Health fell 49 to 47,
treasury -1,951 to -2,019, and collections rose 22 to 23; savings rose 132 to
140. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T074235.182025Z_native-order-successor_11d69fe8/`;
forecast replay: `runs/tarraco/2026-12-06/20261206T074434.818388Z_native-order-forecast-replay_b0236f69/`;
native replay: `runs/tarraco/2026-12-06/20261206T082753.716345Z_native-successor-replay_9adc697f/`.


D231 continued from audited D230 at tick 152,000. Its indexed PydanticAI
response passed schema validation (4,767 prompt tokens) and selected
`protect_farm_40_prefecture`. All 51 legal roots passed the 4,800-tick forecast
and independent replay gates. Native delivery completed all 800 ticks; native
replay and independent successor audit verified the model binding, trace,
endpoint, diagnostics, maps, and resource identity. At tick 152,800, population
held at 218, culture at 15, and fed residents at 47. Coverage remained 15,
health fell 47 to 45, treasury -2,019 to -2,089, and food stocks fell 2,300 to
400. Collections held at 23 and savings rose 140 to 148. Native victory remains
false. Run:
`runs/tarraco/2026-12-06/20261206T083311.779105Z_native-order-successor_53816f55/`;
forecast replay: `runs/tarraco/2026-12-06/20261206T083513.257525Z_native-order-forecast-replay_fae8daee/`;
native replay: `runs/tarraco/2026-12-06/20261206T091813.122266Z_native-successor-replay_53be8cba/`.


D232 continued from audited D231 at tick 152,800. Its indexed PydanticAI
response passed schema validation (4,739 prompt tokens) and selected
`protect_farm_40_prefecture`. All 51 legal roots passed the 4,800-tick forecast
and independent replay gates. Native delivery completed all 800 ticks; native
replay and independent successor audit verified the model binding, trace,
endpoint, diagnostics, maps, and resource identity. At tick 153,600, population
rose 218 to 225, coverage rebounded 15 to 117, and health rose 45 to 47. Food
access held at 47 and stocks rose 400 to 500. Treasury fell -2,089 to -2,156,
yearly collections fell 23 to 0, and savings rose 148 to 156. Culture remained
15; native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T092327.190273Z_native-order-successor_62cf0bae/`;
forecast replay: `runs/tarraco/2026-12-06/20261206T092526.694081Z_native-order-forecast-replay_4ec5461f/`;
native replay: `runs/tarraco/2026-12-06/20261206T100901.422767Z_native-successor-replay_60b2db9f/`.


D233 continued from audited D232 at tick 153,600. Its indexed PydanticAI
response passed schema validation (4,790 prompt tokens) and selected
`protect_farm_40_prefecture`. All 51 legal roots passed the 4,800-tick forecast
and independent replay gates. Native delivery completed all 800 ticks; native
replay and independent successor audit verified the model binding, trace,
endpoint, diagnostics, maps, and resource identity. At tick 154,400, population
held at 225, coverage at 117, and fed residents at 47. Health rose 47 to 49 and
food stocks recovered 500 to 2,500. Treasury fell -2,156 to -2,224, yearly
collections rose 0 to 3, and savings rose 156 to 164. Culture remained 15;
native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T101409.581374Z_native-order-successor_32f6115e/`;
forecast replay: `runs/tarraco/2026-12-06/20261206T101611.483652Z_native-order-forecast-replay_cf7ff749/`;
native replay: `runs/tarraco/2026-12-06/20261206T105920.083825Z_native-successor-replay_a35fcdaa/`.


D234 continued from audited D233 at tick 154,400. Its indexed PydanticAI
response passed schema validation (4,411 prompt tokens) and selected
`expand_housing`. All 49 legal roots passed the 4,800-tick forecast and
independent replay gates. Native delivery completed all 800 ticks; native
replay and independent successor audit verified the model binding, trace,
endpoint, diagnostics, maps, and resource identity. At tick 155,200, population
held at 225, coverage at 117, and food access at 47. Health rose 49 to 51, food
stocks 2,500 to 2,600, collections 3 to 6, and savings 164 to 172. Treasury
fell -2,224 to -2,325; culture remained 15. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T110429.655756Z_native-order-successor_ecaeea2c/`;
forecast replay: `runs/tarraco/2026-12-06/20261206T110627.114984Z_native-order-forecast-replay_c9a8aa85/`;
native replay: `runs/tarraco/2026-12-06/20261206T114850.644099Z_native-successor-replay_72c04e9c/`.


D235 continued from audited D234 at tick 155,200. Its indexed PydanticAI
response passed schema validation (3,968 prompt tokens) and selected
`add_granary_district_3`. All 49 legal roots passed the 4,800-tick forecast
and independent replay gates. Native delivery completed all 800 ticks; native
replay and independent successor audit verified the model binding, trace,
endpoint, diagnostics, maps, and resource identity. At tick 156,000, population
held at 225, food access at 47, and food stocks at 2,600. Health rose 51 to 53
and yearly collections 6 to 9. Coverage fell 117 to 84 and treasury -2,325 to
-2,473; savings rose 172 to 180. Culture remained 15; native victory remains
false. Run:
`runs/tarraco/2026-12-06/20261206T115353.429230Z_native-order-successor_a47f577f/`;
forecast replay: `runs/tarraco/2026-12-06/20261206T115550.483431Z_native-order-forecast-replay_52902cee/`;
native replay: `runs/tarraco/2026-12-06/20261206T123809.139055Z_native-successor-replay_9be7667b/`.


D236 continued from audited D235 at tick 156,000. Its indexed PydanticAI response passed schema validation (4,463 prompt tokens) and selected `expand_housing`. All 53 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 156,800, population held at 225, food access at 47, and culture at 15. Health rose 53 to 55; food stocks fell 2,600 to 700, coverage fell 84 to 15, and treasury -2,473 to -2,581. Yearly collections remained 9 and savings rose 180 to 188. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T124321.391718Z_native-order-successor_75aedbe9/`; forecast replay: `runs/tarraco/2026-12-06/20261206T124524.354213Z_native-order-forecast-replay_07f84595/`; native replay: `runs/tarraco/2026-12-06/20261206T133139.284511Z_native-successor-replay_82403b94/`.


D237 continued from audited D236 at tick 156,800. Its indexed PydanticAI response passed schema validation and selected `expand_housing`. All 53 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 157,600, population held at 225, food access at 47, and culture at 15. Health rose 55 to 57; food stocks rose 700 to 2,700 and coverage rose 15 to 60. Treasury fell -2,581 to -2,665; yearly collections remained 9 and savings rose 188 to 196. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T133951.092427Z_native-order-successor_f429f92a/`; forecast replay: `runs/tarraco/2026-12-06/20261206T134153.676710Z_native-order-forecast-replay_075672dd/`; native replay: `runs/tarraco/2026-12-06/20261206T142827.921317Z_native-successor-replay_958df53e/`.


D238 continued from audited D237 at tick 157,600. Its indexed PydanticAI response passed schema validation and selected `send_generous_gift`. All 10 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 158,400, population held at 225, food access at 47, and culture at 15. Favor rose 0 to 5, coverage rose 60 to 117, and yearly collections rose 9 to 12. Health fell 57 to 55; food stocks rose 2,700 to 2,800, and treasury fell -2,665 to -2,707. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T143358.176996Z_native-order-successor_cd966445/`; forecast replay: `runs/tarraco/2026-12-06/20261206T143455.942180Z_native-order-forecast-replay_941aca6d/`; native replay: `runs/tarraco/2026-12-06/20261206T144459.957710Z_native-successor-replay_808b82f0/`.


D239 continued from audited D238 at tick 158,400. Its indexed PydanticAI response passed schema validation and selected `send_generous_gift`. All 10 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 159,200, population held at 225, food access at 47, and culture at 15. Favor rose 5 to 8 and yearly collections rose 12 to 15; coverage held at 117. Health fell 55 to 53; food stocks rose 2,800 to 2,900, and treasury fell -2,707 to -2,749. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T144955.602260Z_native-order-successor_59f53a2b/`; forecast replay: `runs/tarraco/2026-12-06/20261206T145128.473465Z_native-order-forecast-replay_cfe9a13c/`; native replay: `runs/tarraco/2026-12-06/20261206T150612.791296Z_native-successor-replay_49b707dc/`.


D240 continued from audited D239 at tick 159,200. Its indexed PydanticAI response passed schema validation and selected `send_modest_gift`. All 9 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 160,000, population held at 225, food access at 47, culture at 15, and favor at 8. Coverage held at 117; farm workers rose 6 to 7 and yearly collections 15 to 18. Health fell 53 to 51, food stocks fell 2,900 to 1,300, and treasury fell -2,749 to -2,792. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T151118.513416Z_native-order-successor_6945b432/`; forecast replay: `runs/tarraco/2026-12-06/20261206T151318.501680Z_native-order-forecast-replay_07408d42/`; native replay: `runs/tarraco/2026-12-06/20261206T152544.015236Z_native-successor-replay_df8e004e/`.


D241 continued from audited D240 at tick 160,000. Its indexed PydanticAI response passed schema validation and selected `landscape_district_3`. All 8 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 160,800, population held at 225, food access at 47, culture at 15, and favor at 8. Farm workers rose 7 to 10 and food stocks rose 1,300 to 1,400. Coverage fell 117 to 15, health fell 51 to 49, and treasury fell -2,792 to -2,892. Collections remained 18. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T153038.700996Z_native-order-successor_c232039f/`; forecast replay: `runs/tarraco/2026-12-06/20261206T153134.295213Z_native-order-forecast-replay_498b2363/`; native replay: `runs/tarraco/2026-12-06/20261206T153942.291688Z_native-successor-replay_ea6a7e14/`.


D242 continued from audited D241 at tick 160,800. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_up`. All 9 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 161,600, population held at 225, food access at 47, culture at 15, and favor at 8. Food stocks held at 1,400 and coverage at 15. Health fell 49 to 37 and treasury fell -2,892 to -2,939; farm workers and yearly collections held at 10 and 18. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T154437.980208Z_native-order-successor_b051a87e/`; forecast replay: `runs/tarraco/2026-12-06/20261206T154534.788954Z_native-order-forecast-replay_c88cab3e/`; native replay: `runs/tarraco/2026-12-06/20261206T155438.735854Z_native-successor-replay_e7dca4e3/`.


D243 continued from audited D242 at tick 161,600. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_up`. All 9 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 162,400, population held at 225, food access at 47, culture at 15, and favor at 8. Coverage recovered 15 to 117, health rose 37 to 39, and yearly collections rose 18 to 22. Food stocks fell 1,400 to 1,100 and treasury fell -2,939 to -2,982; farm workers held at 10. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T155930.790709Z_native-order-successor_3997e165/`; forecast replay: `runs/tarraco/2026-12-06/20261206T160027.504202Z_native-order-forecast-replay_c29d25bd/`; native replay: `runs/tarraco/2026-12-06/20261206T160941.010345Z_native-successor-replay_24440862/`.


D244 continued from audited D243 at tick 162,400. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_up`. All 9 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 163,200, population rose 225 to 228, food access held at 47, and culture at 15. Coverage recovered 15 to 117, health rose 39 to 41, and food stocks rose 1,100 to 1,500. Favor fell 8 to 0, yearly collections fell 22 to 0, and treasury fell -2,982 to -3,024; farm workers held at 10. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T161435.186256Z_native-order-successor_f9fda467/`; forecast replay: `runs/tarraco/2026-12-06/20261206T161532.895730Z_native-order-forecast-replay_a6d5fa4c/`; native replay: `runs/tarraco/2026-12-06/20261206T162437.662764Z_native-successor-replay_bcce15b5/`.


D245 continued from audited D244 at tick 163,200. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_up`. All 9 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 164,000, population held at 228, food access at 47, culture at 15, and favor at 0. Coverage held at 117 and stocks at 1,500. Health rose 41 to 43 and yearly collections rose 0 to 5; treasury fell -3,024 to -3,067. Farm workers remained 10. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T162937.539602Z_native-order-successor_e8728418/`; forecast replay: `runs/tarraco/2026-12-06/20261206T163049.103274Z_native-order-forecast-replay_bf799dec/`; native replay: `runs/tarraco/2026-12-06/20261206T164017.777551Z_native-successor-replay_4ff9da84/`.


D246 continued from audited D245 at tick 164,000. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_up`. All 9 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 164,800, population held at 228, food access at 47, culture at 15, and favor at 0. Health rose 43 to 45, food stocks rose 1,500 to 1,600, and yearly collections rose 5 to 6. Coverage fell 117 to 15 and treasury fell -3,067 to -3,114; farm workers held at 10. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T164506.202425Z_native-order-successor_61be03b4/`; forecast replay: `runs/tarraco/2026-12-06/20261206T164604.294596Z_native-order-forecast-replay_cc5c7bcc/`; native replay: `runs/tarraco/2026-12-06/20261206T165515.492558Z_native-successor-replay_e6cb3ec0/`.


D247 continued from audited D246 at tick 164,800. Its indexed PydanticAI response passed schema validation and selected `landscape_district_3`. All 10 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 165,600, population held at 228, food access at 47, culture at 15, and favor at 0. Health rose 45 to 47; coverage remained 15, farm workers 10, and collections 6. Food stocks fell 1,600 to 1,200 and treasury fell -3,114 to -3,175. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T170010.190477Z_native-order-successor_8dd34b00/`; forecast replay: `runs/tarraco/2026-12-06/20261206T170110.174090Z_native-order-forecast-replay_29094998/`; native replay: `runs/tarraco/2026-12-06/20261206T171121.710796Z_native-successor-replay_439467f0/`.


D248 continued from audited D247 at tick 165,600. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down`. All 9 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 166,400, population held at 228, food access at 47, culture at 15, and favor at 0. Coverage recovered 15 to 117, health rose 47 to 49, food stocks rose 1,200 to 1,700, and yearly collections rose 6 to 11. Treasury fell -3,175 to -3,219; farm workers held at 10. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T171613.647369Z_native-order-successor_025e2fad/`; forecast replay: `runs/tarraco/2026-12-06/20261206T171714.927024Z_native-order-forecast-replay_c5794f96/`; native replay: `runs/tarraco/2026-12-06/20261206T172631.421090Z_native-successor-replay_b711e41e/`.


D249 continued from audited D248 at tick 166,400. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down`. All 9 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 167,200, population held at 228, food access at 47, culture at 15, and favor at 0. Coverage held at 117, food stocks rose 1,700 to 1,800, and yearly collections rose 11 to 16. Health fell 49 to 47 and treasury fell -3,219 to -3,263; farm workers remained 10. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T173126.117276Z_native-order-successor_c9ede40c/`; forecast replay: `runs/tarraco/2026-12-06/20261206T173225.408480Z_native-order-forecast-replay_5ced37ed/`; native replay: `runs/tarraco/2026-12-06/20261206T174134.658813Z_native-successor-replay_55b067ad/`.


D250 continued from audited D249 at tick 167,200. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down`. All 9 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 168,000, population fell 228 to 218; food access held at 47, culture at 15, and favor at 0. Coverage held at 117 and food stocks at 1,800; yearly collections rose 16 to 20. Health fell 47 to 45 and treasury fell -3,263 to -3,308; farm workers remained 10. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T174630.859979Z_native-order-successor_5be4f68c/`; forecast replay: `runs/tarraco/2026-12-06/20261206T174730.077303Z_native-order-forecast-replay_60b4be35/`; native replay: `runs/tarraco/2026-12-06/20261206T175655.861152Z_native-successor-replay_3c4836d0/`.


D251 continued from audited D250 at tick 168,000. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down`. All 9 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 168,800, population held at 218, culture at 15, and favor at 0. Coverage fell 117 to 35, residents with food fell 47 to 29, and maximum house level fell 2 to 1. Health fell 45 to 43, food stocks fell 1,800 to 1,400, and treasury fell -3,308 to -3,355; yearly collections rose 20 to 22 and farm workers held at 10. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T180151.739302Z_native-order-successor_393f8347/`; forecast replay: `runs/tarraco/2026-12-06/20261206T180251.240439Z_native-order-forecast-replay_5cdb0767/`; native replay: `runs/tarraco/2026-12-06/20261206T181211.908457Z_native-successor-replay_b7ad5899/`.


D252 continued from audited D251 at tick 168,800. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down`. All 9 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 169,600, population held at 218, culture at 15, favor at 0, and farm workers at 10. Coverage fell 35 to 15 and residents with food fell 29 to 27. Food stocks rose 1,400 to 1,900, while health fell 43 to 41 and treasury fell -3,355 to -3,405. Collections held at 22. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T181710.041655Z_native-order-successor_129555b3/`; forecast replay: `runs/tarraco/2026-12-06/20261206T181808.641624Z_native-order-forecast-replay_c0f58b4c/`; native replay: `runs/tarraco/2026-12-06/20261206T182737.827122Z_native-successor-replay_d417c2cb/`.


D253 continued from audited D252 at tick 169,600. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down`. All 9 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 170,400, population fell 218 to 211; culture held at 15 and favor at 0. Coverage rose 15 to 110, while residents with food held at 27. Food stocks rose 1,900 to 2,000; health fell 41 to 39 and treasury fell -3,405 to -3,453. Collections rose 22 to 24 and farm workers held at 10. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T183226.297368Z_native-order-successor_c144f17b/`; forecast replay: `runs/tarraco/2026-12-06/20261206T183325.832058Z_native-order-forecast-replay_a59d7a3a/`; native replay: `runs/tarraco/2026-12-06/20261206T184239.231537Z_native-successor-replay_03d7c1a0/`.


D254 continued from audited D253 at tick 170,400. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down`. All 9 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 171,200, population held at 211, culture at 15, and favor at 0. Coverage held at 110, residents with food at 27, and food stocks at 2,000. Health rose 39 to 41 and yearly collections 24 to 26, while treasury fell -3,453 to -3,501; farm workers held at 10. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T184729.933089Z_native-order-successor_630dcec0/`; forecast replay: `runs/tarraco/2026-12-06/20261206T184829.184068Z_native-order-forecast-replay_9a167884/`; native replay: `runs/tarraco/2026-12-06/20261206T185816.921741Z_native-successor-replay_cde72a12/`.


D255 continued from audited D254 at tick 171,200. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down`. All 9 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 172,000, population held at 211, culture at 15, and favor at 0. Coverage held at 110, residents with food at 27, and farm workers at 10. Food stocks fell 2,000 to 1,800; health rose 41 to 43 and yearly collections 26 to 27, while treasury fell -3,501 to -3,551. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T190248.224437Z_native-order-successor_30ffd910/`; forecast replay: `runs/tarraco/2026-12-06/20261206T190348.562812Z_native-order-forecast-replay_4b7fb86e/`; native replay: `runs/tarraco/2026-12-06/20261206T191306.304612Z_native-successor-replay_ac6b61be/`.


D256 continued from audited D255 at tick 172,000. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down`. All 9 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 172,800, population rose 211 to 215, culture held at 15, and favor at 0. Food stocks rose 1,800 to 2,100, while residents with food held at 27. Coverage fell 110 to 50 and farm workers 10 to 9. Health rose 43 to 45; collections fell 27 to 0 and treasury fell -3,551 to -3,601. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T191808.070488Z_native-order-successor_4444b6f3/`; forecast replay: `runs/tarraco/2026-12-06/20261206T191907.002912Z_native-order-forecast-replay_59a92f42/`; native replay: `runs/tarraco/2026-12-06/20261206T192833.852871Z_native-successor-replay_2fa6bbff/`.


D257 continued from audited D256 at tick 172,800. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down`. All 9 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 173,600, population fell 215 to 210; culture held at 15 and favor at 0. Food stocks rose 2,100 to 2,200, while residents with food held at 27. Coverage fell 50 to 15; farm workers recovered 9 to 10. Health rose 45 to 47; collections remained 0 and treasury fell -3,601 to -3,652. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T193336.611512Z_native-order-successor_1275ae05/`; forecast replay: `runs/tarraco/2026-12-06/20261206T193436.364488Z_native-order-forecast-replay_ef04d87b/`; native replay: `runs/tarraco/2026-12-06/20261206T194406.528282Z_native-successor-replay_3c72963c/`.


D258 continued from audited D257 at tick 173,600. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down`. All 9 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 174,400, population fell 210 to 206; culture held at 15 and favor at 0. Coverage recovered 15 to 110, residents with food held at 27, and stocks held at 2,200. Health rose 47 to 49; farm workers held at 9, collections at 0, and treasury fell -3,652 to -3,703. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T194902.386792Z_native-order-successor_070295f6/`; forecast replay: `runs/tarraco/2026-12-06/20261206T195002.169053Z_native-order-forecast-replay_cf2dfaae/`; native replay: `runs/tarraco/2026-12-06/20261206T195931.694897Z_native-successor-replay_0f695a65/`.


D259 continued from audited D258 at tick 174,400. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_up`, breaking the recent run of tax reductions. All 8 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 175,200, population held at 206, culture at 15, and favor at 0. Coverage held at 110 and residents with food at 27. Food stocks rose 2,200 to 2,300 and health 49 to 51; farm workers fell 9 to 8. Collections remained 0 and treasury fell -3,703 to -3,754. The tax rate rose to 1%. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T200434.700846Z_native-order-successor_bf04bf50/`; forecast replay: `runs/tarraco/2026-12-06/20261206T200533.909644Z_native-order-forecast-replay_0097cf81/`; native replay: `runs/tarraco/2026-12-06/20261206T201406.393613Z_native-successor-replay_bebadd0f/`.


D260 continued from audited D259 at tick 175,200. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down`, returning the tax rate from 1% to 0%. All 9 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 176,000, population fell 206 to 201, culture held at 15, and favor at 0. Coverage fell 110 to 105, residents with food held at 27, stocks rose 2,300 to 2,400, and health fell 51 to 49. Farm workers held at 8; collections remained 0 and treasury fell -3,754 to -3,806. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T201902.569547Z_native-order-successor_0e8f3a69/`; forecast replay: `runs/tarraco/2026-12-06/20261206T202002.756636Z_native-order-forecast-replay_f29f28e0/`; native replay: `runs/tarraco/2026-12-06/20261206T202931.776374Z_native-successor-replay_d0274078/`.


D261 continued from audited D260 at tick 176,000. Its indexed PydanticAI response passed schema validation and selected `landscape_district_0`. All 8 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 176,800, population held at 201, culture at 15, and favor at 0. Coverage held at 105, residents with food at 27, food stocks at 2,400, and farm workers at 8. Health fell 49 to 47, collections remained 0, and treasury fell -3,806 to -3,896. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T203435.615495Z_native-order-successor_a0d4a86e/`; forecast replay: `runs/tarraco/2026-12-06/20261206T203534.615006Z_native-order-forecast-replay_cdb0a391/`; native replay: `runs/tarraco/2026-12-06/20261206T204414.973203Z_native-successor-replay_3059cc35/`.


D262 continued from audited D261 at tick 176,800. Its indexed PydanticAI response passed schema validation and selected `landscape_district_2`. All 7 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 177,600, population held at 201, culture at 15, and favor at 0. Maximum house level rose from 1 to 2, but coverage fell 105 to 10. Residents with food held at 27; food stocks fell 2,400 to 2,100, health 47 to 45, and treasury -3,896 to -3,998. Farm workers rose 8 to 10 and collections remained 0. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T204916.236771Z_native-order-successor_6b85f9e6/`; forecast replay: `runs/tarraco/2026-12-06/20261206T205014.010403Z_native-order-forecast-replay_a995029a/`; native replay: `runs/tarraco/2026-12-06/20261206T205812.211008Z_native-successor-replay_47f087b8/`.


D263 continued from audited D262 at tick 177,600. Its indexed PydanticAI response passed schema validation and selected `landscape_district_2` again. All 7 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 178,400, population held at 201, culture at 15, and favor at 0. Maximum house level remained 2; coverage rose 10 to 20. Residents with food held at 27, food stocks rose 2,100 to 2,500, and farm workers held at 10. Health fell 45 to 43; collections remained 0 and treasury fell -3,998 to -4,099. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T210304.009333Z_native-order-successor_e83c2a97/`; forecast replay: `runs/tarraco/2026-12-06/20261206T210401.969084Z_native-order-forecast-replay_996424e8/`; native replay: `runs/tarraco/2026-12-06/20261206T211141.652543Z_native-successor-replay_adf0463e/`.


D264 continued from audited D263 at tick 178,400. Its indexed PydanticAI response passed schema validation and selected `landscape_district_2` again. All 8 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 179,200, population held at 201, culture at 15, and favor at 0. Maximum house level remained 2 and coverage recovered 20 to 105. Residents with food held at 27, food stocks rose 2,500 to 2,600, and health rose 43 to 45. Farm workers fell 10 to 8, collections remained 0, and treasury fell -4,099 to -4,191. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T211646.570455Z_native-order-successor_29335785/`; forecast replay: `runs/tarraco/2026-12-06/20261206T211746.133400Z_native-order-forecast-replay_62ca4144/`; native replay: `runs/tarraco/2026-12-06/20261206T212626.513517Z_native-successor-replay_41bdec7d/`.


D265 continued from audited D264 at tick 179,200. Its indexed PydanticAI response passed schema validation and selected `send_lavish_gift`. All 7 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 180,000, population held at 201, culture at 15, and favor rose 0 to 10. Personal savings fell 213 to 15; treasury fell -4,191 to -4,246. Coverage held at 105, residents with food at 27, food stocks at 2,600, health at 47, and farm workers at 8. Collections remained 0. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T213143.204007Z_native-order-successor_3f56de19/`; forecast replay: `runs/tarraco/2026-12-06/20261206T213241.605705Z_native-order-forecast-replay_8c42d117/`; native replay: `runs/tarraco/2026-12-06/20261206T214027.292095Z_native-successor-replay_576acbb5/`.


D266 continued from audited D265 at tick 180,000. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_up`, raising the tax rate to 1%. All 4 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 180,800, population held at 201, culture at 15, and favor at 10. Coverage held at 105, residents with food at 27, and maximum house level at 2. Food stocks fell 2,600 to 2,300 and health 47 to 39; farm workers rose 8 to 10. Collections remained 0 and treasury fell -4,246 to -4,301. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T214527.814717Z_native-order-successor_c2c7b06c/`; forecast replay: `runs/tarraco/2026-12-06/20261206T214622.044073Z_native-order-forecast-replay_09418b0b/`; native replay: `runs/tarraco/2026-12-06/20261206T215120.717754Z_native-successor-replay_19948b3f/`.


D267 continued from audited D266 at tick 180,800. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_up`, raising the tax rate to 2%. All 6 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 181,600, population held at 201, culture at 15, and favor at 10. Coverage fell 105 to 10; residents with food held at 27. Food stocks rose 2,300 to 2,800, health rose 39 to 41, and farm workers held at 10. Collections remained 0 and treasury fell -4,301 to -4,356. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T215619.779538Z_native-order-successor_4613155d/`; forecast replay: `runs/tarraco/2026-12-06/20261206T215716.909782Z_native-order-forecast-replay_6b25bf54/`; native replay: `runs/tarraco/2026-12-06/20261206T220410.093829Z_native-successor-replay_2b4643e6/`.


D268 continued from audited D267 at tick 181,600. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_up`, raising the tax rate to 3%. All 6 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 182,400, population rose 201 to 204, culture held at 15, and favor fell 10 to 0. Coverage held at 10, residents with food rose 27 to 28, and food stocks held at 2,800. Health rose 41 to 43; farm workers held at 10, collections remained 0, and treasury fell -4,356 to -4,412. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T220915.901704Z_native-order-successor_8356ba51/`; forecast replay: `runs/tarraco/2026-12-06/20261206T221013.470621Z_native-order-forecast-replay_26a51fcb/`; native replay: `runs/tarraco/2026-12-06/20261206T221708.377022Z_native-successor-replay_68c9127a/`.


D269 continued from audited D268 at tick 182,400. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_up`, raising the tax rate to 4%. All 6 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 183,200, population fell 204 to 194, culture held at 15, and favor at 0. Coverage recovered 10 to 105 and residents with food rose 28 to 28; stocks rose 2,800 to 2,900. Health rose 43 to 50 and farm workers fell 10 to 9. Yearly collections rose 0 to 2, the first nonzero amount in several decisions; treasury fell -4,412 to -4,466. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T222210.574012Z_native-order-successor_fa1a0831/`; forecast replay: `runs/tarraco/2026-12-06/20261206T222307.749892Z_native-order-forecast-replay_867a1b3c/`; native replay: `runs/tarraco/2026-12-06/20261206T223006.904036Z_native-successor-replay_04305c6f/`.


D270 continued from audited D269 at tick 183,200. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_up`, raising the tax rate to 5%. All 6 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 184,000, population held at 194, culture at 15, and favor at 0. Coverage held at 105, residents with food at 28, stocks fell 2,900 to 2,500, and health held at 50. Farm workers rose 9 to 10. Yearly collections rose 2 to 4 for a second consecutive nonzero decision; treasury fell -4,466 to -4,521. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T223523.092278Z_native-order-successor_a4a07ecb/`; forecast replay: `runs/tarraco/2026-12-06/20261206T223620.436231Z_native-order-forecast-replay_f4415561/`; native replay: `runs/tarraco/2026-12-06/20261206T224315.100202Z_native-successor-replay_410efba2/`.


D271 continued from audited D270 at tick 184,000. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_up`, raising the tax rate to 6%. All 6 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 184,800, population held at 194, culture at 15, and favor at 0. Coverage held at 105, residents with food at 28, stocks rose 2,500 to 3,000, and health held at 50. Farm workers fell 10 to 8. Yearly collections rose 4 to 7 for a third consecutive increase; treasury fell -4,521 to -4,575. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T224816.694511Z_native-order-successor_3d9da53d/`; forecast replay: `runs/tarraco/2026-12-06/20261206T224914.618906Z_native-order-forecast-replay_2e570819/`; native replay: `runs/tarraco/2026-12-06/20261206T225618.277692Z_native-successor-replay_45fd9dad/`.


D272 continued from audited D271 at tick 184,800. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_up`, raising the tax rate to 7%. All 6 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 185,600, population fell 194 to 184, culture held at 15, and favor at 0. Coverage fell 105 to 30, residents with food 28 to 18, and food stocks 3,000 to 1,500. Health held at 50 while farm workers fell 8 to 5. Collections rose 7 to 9 for a fourth consecutive increase, but treasury fell -4,575 to -4,630. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T230119.254655Z_native-order-successor_d7d87204/`; forecast replay: `runs/tarraco/2026-12-06/20261206T230218.011746Z_native-order-forecast-replay_02c5a2e5/`; native replay: `runs/tarraco/2026-12-06/20261206T230920.142588Z_native-successor-replay_45f04cca/`.


D273 continued from audited D272 at tick 185,600. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down`, lowering the tax rate to 6%. All 7 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 186,400, population held at 184, culture at 15, and favor at 0. Coverage fell 30 to 10, residents with food 18 to 12, and maximum house level 2 to 1. Food stocks held at 1,500, health at 50, and collections at 9. Farm workers recovered 5 to 8; treasury fell -4,630 to -4,687. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T231421.785096Z_native-order-successor_d5038e1d/`; forecast replay: `runs/tarraco/2026-12-06/20261206T231521.467193Z_native-order-forecast-replay_4e6e212d/`; native replay: `runs/tarraco/2026-12-06/20261206T232321.679210Z_native-successor-replay_ed3cf8c1/`.

D274 continued from audited D273 at tick 186,400. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down`, lowering the tax rate to 5%. All 7 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 187,200, population fell 184 to 177, culture held at 15, and favor at 0. Coverage rebounded 10 to 100, while residents with food held at 12; food stocks fell 1,500 to 900 and maximum house level remained 1. Health held at 50 and farm workers rose 8 to 10. Yearly collections rose 9 to 10, but treasury fell -4,687 to -4,743. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T232822.043397Z_native-order-successor_a5c4d035/`; forecast replay: `runs/tarraco/2026-12-06/20261206T232920.651462Z_native-order-forecast-replay_cd474eb2/`; native replay: `runs/tarraco/2026-12-06/20261206T233720.946208Z_native-successor-replay_678b2cd8/`.

D275 continued from audited D274 at tick 187,200. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down`, lowering the tax rate to 4%. All 7 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 188,000, population fell 177 to 160, culture held at 15, and favor at 0. Coverage held at 100 and residents with food at 12; food stocks recovered 900 to 1,600 while maximum house level remained 1. Health held at 50, but farm workers fell 10 to 5. Yearly collections rose 10 to 12, while treasury fell -4,743 to -4,798. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T234114.841938Z_native-order-successor_478b9d2f/`; forecast replay: `runs/tarraco/2026-12-06/20261206T234213.606279Z_native-order-forecast-replay_9cee973a/`; native replay: `runs/tarraco/2026-12-06/20261206T235009.624485Z_native-successor-replay_e65b2942/`.

D276 continued from audited D275 at tick 188,000. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down`, lowering the tax rate to 3%. All 7 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 188,800, population held at 160, culture at 15, and favor at 0. Coverage held at 100 and residents with food at 12; food stocks rose 1,600 to 1,700 while maximum house level remained 1. Health held at 50 and farm workers rose 5 to 6. Yearly collections rose 12 to 13, while treasury fell -4,798 to -4,854. Native victory remains false. Run:
`runs/tarraco/2026-12-06/20261206T235522.065330Z_native-order-successor_1d724c85/`; forecast replay: `runs/tarraco/2026-12-06/20261206T235618.111345Z_native-order-forecast-replay_24bc11e7/`; native replay: `runs/tarraco/2026-12-07/20261207T000413.113401Z_native-successor-replay_528eb722/`.

D277 continued from audited D276 at tick 188,800. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down`, lowering the tax rate to 2%. All 7 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 189,600, population fell 160 to 155, culture held at 15, and favor at 0. Coverage held at 100 and residents with food at 12; food stocks fell 1,700 to 1,100 and maximum house level remained 1. Health held at 50 and farm workers rose 6 to 10. Yearly collections rose 13 to 14, while treasury fell -4,854 to -4,910. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T001003.526951Z_native-order-successor_fe501adf/`; forecast replay: `runs/tarraco/2026-12-07/20261207T001058.547712Z_native-order-forecast-replay_ae8cae72/`; native replay: `runs/tarraco/2026-12-07/20261207T001935.573516Z_native-successor-replay_a5d09689/`.

D278 continued from audited D277 at tick 189,600. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down`, lowering the tax rate to 1%. All 7 legal roots passed the 4,800-tick forecast and independent replay gates. Native delivery completed all 800 ticks; native replay and independent successor audit verified the model binding, trace, endpoint, diagnostics, maps, and resource identity. At tick 190,400, population held at 155, culture at 15, and favor at 0. Coverage fell 100 to 10 while residents with food held at 12; food stocks rose 1,100 to 1,800 and maximum house level remained 1. Health held at 50 and farm workers fell 10 to 6. Yearly collections held at 14, while treasury fell -4,910 to -4,967. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T002502.338401Z_native-order-successor_ebc7ba2d/`; forecast replay: `runs/tarraco/2026-12-07/20261207T002556.463159Z_native-order-forecast-replay_bada4c72/`; native replay: `runs/tarraco/2026-12-07/20261207T003354.174244Z_native-successor-replay_daffe965/`.

D279 attempted continuation from audited D278 at tick 190,400. Its schema-valid response selected `adjust_tax_down`; all seven legal roots independently replayed to native scenario loss after 87 ticks. The selected branch's 87 actions exactly matched the native trace. At tick 190,487 the game emitted `Defeat - scenario lost`, victory state -1, population 148, and treasury -4,967. Native replay verified with no trace errors and confirmed the final state, six diagnostics, and saved maps; the replay receipt has `source_status: error` because the successor runner stopped at the terminal interval. No 800-tick decision completed. The partial-terminal audit returned `evidence_independently_verified: false`: its partial-stop branch only recognizes bankruptcy and asserts the bankruptcy message, so it does not classify this scenario-loss terminal. This is an audit-tool coverage gap, not a replay mismatch. All available roots lost at the same tick; there is no surviving D279 state to continue. Run:
`runs/tarraco/2026-12-07/20261207T003912.654721Z_native-order-successor_5b3d8442/`; forecast replay: `runs/tarraco/2026-12-07/20261207T004004.622067Z_native-order-forecast-replay_b1ee5f6e/`; native replay: `runs/tarraco/2026-12-07/20261207T004932.144755Z_native-successor-replay_e4103b94/`.

### Earlier-state rebranch after D279

After the D279 scenario loss, a fresh branch resumed from audited D83 at tick 72,800 (year -263, population 319, culture 40, favor 38, treasury 128). The new D84 indexed PydanticAI response passed schema validation and selected `expand_housing` (candidate index 53). All 54 legal roots passed independent 4,800-tick native forecast replay before delivery. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 73,600 population fell to 309; culture held at 40 and favor at 38. Coverage fell 224 to 214, food access held at 36, and fountain access remained 0. Stocks rose 2,500 to 2,700 and yearly collections 53 to 64, while treasury fell 128 to 42. Health rose 30 to 32 and farm workers fell 19 to 14. This is a new branch from D83, not a continuation of the terminal D279 state; native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T005936.802493Z_native-order-successor_3e35bf0a/`; forecast replay: `runs/tarraco/2026-12-07/20261207T010119.981941Z_native-order-forecast-replay_c3ca0fe7/`; native replay: `runs/tarraco/2026-12-07/20261207T012522.877101Z_native-successor-replay_d64716ba/`.

D85 continued the D83 rebranch from audited D84 at tick 73,600. Its indexed PydanticAI response passed schema validation and selected `add_forum_district_1` (candidate index 34). All 54 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 74,400, population fell 309 to 293, culture held at 40, and favor fell 38 to 33. Coverage fell 214 to 130 while residents with food held at 36 and fountain access remained 0. Food stocks held at 2,700; health rose 32 to 34 and farm workers fell 14 to 12. Yearly collections rose 64 to 70. Treasury rose 42 to 5,938; the finance diagnostic records a native 6,000-denarii donation during the interval, so this increase is not attributed to the selected forum action. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T013012.049229Z_native-order-successor_70c7de98/`; forecast replay: `runs/tarraco/2026-12-07/20261207T013154.539680Z_native-order-forecast-replay_dbe1ff52/`; native replay: `runs/tarraco/2026-12-07/20261207T015523.890847Z_native-successor-replay_41fb0e27/`.

D86 continued the D83 rebranch from audited D85 at tick 74,400. Its indexed PydanticAI response passed schema validation and selected `expand_housing` (candidate index 53). All 54 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 75,200, population rose 293 to 323, culture held at 40, and favor held at 33. Coverage rose 130 to 144; residents with food held at 36 and fountain access at 0. Farm workers rose 12 to 18 and health 34 to 36. Yearly collections rose 70 to 75. Food stocks fell 2,700 to 1,300 and treasury fell 5,938 to 5,844. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T020035.902613Z_native-order-successor_db491461/`; forecast replay: `runs/tarraco/2026-12-07/20261207T020219.357543Z_native-order-forecast-replay_9b2a990c/`; native replay: `runs/tarraco/2026-12-07/20261207T022611.351718Z_native-successor-replay_8660decd/`.

D87 continued the D83 rebranch from audited D86 at tick 75,200. Its indexed PydanticAI response passed schema validation and selected `expand_housing` (candidate index 55). All 56 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 76,000, population rose 323 to 329, culture held at 40, and favor at 33. Coverage rose 144 to 234; residents with food held at 36 and fountain access at 0. Farm workers held at 18, health rose 36 to 38, and yearly collections rose 75 to 86. Food stocks rose 1,300 to 1,400 while treasury fell 5,844 to 5,757. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T023050.645645Z_native-order-successor_87a132bb/`; forecast replay: `runs/tarraco/2026-12-07/20261207T023235.453997Z_native-order-forecast-replay_d4da72c2/`; native replay: `runs/tarraco/2026-12-07/20261207T025718.843752Z_native-successor-replay_e58cba13/`.

D88 continued the D83 rebranch from audited D87 at tick 76,000. Its indexed PydanticAI response passed schema validation and selected `expand_housing` (candidate index 55). All 56 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 76,800, population rose 329 to 337, culture held at 40, and favor fell 33 to 31. Coverage rose 234 to 242; residents with food held at 36 and fountain access at 0. Farm workers held at 18, health rose 38 to 40, and food stocks rose 1,400 to 1,600. Treasury fell 5,757 to 4,410; prosperity is 4 and native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T030206.579375Z_native-order-successor_a7fa8ee2/`; forecast replay: `runs/tarraco/2026-12-07/20261207T030353.983692Z_native-order-forecast-replay_7e2b968f/`; native replay: `runs/tarraco/2026-12-07/20261207T032916.783874Z_native-successor-replay_7d67e227/`.

D89 continued the D83 rebranch from audited D88 at tick 76,800. Its indexed PydanticAI response passed schema validation and selected `expand_housing` (candidate index 55). All 56 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 77,600, population fell 337 to 321, culture held at 40, and favor held at 31. Coverage fell 242 to 226; residents with food held at 36 and fountain access at 0. Farm workers fell 18 to 14, health rose 40 to 42, food stocks rose 1,600 to 1,700, and treasury fell 4,410 to 4,322. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T033506.749461Z_native-order-successor_f71d5bf1/`; forecast replay: `runs/tarraco/2026-12-07/20261207T033654.091506Z_native-order-forecast-replay_70459a1c/`; native replay: `runs/tarraco/2026-12-07/20261207T040206.939809Z_native-successor-replay_6f6e63f7/`.

D90 continued the D83 rebranch from audited D89 at tick 77,600. Its indexed PydanticAI response passed schema validation and selected `expand_housing` (candidate index 55). All 56 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 78,400, population fell 321 to 305, culture held at 40, and favor held at 31. Coverage fell 226 to 93; residents with food held at 36 and fountain access at 0. Farm workers held at 14, health rose 42 to 44, food stocks rose 1,700 to 1,900, and treasury fell 4,322 to 4,230. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T040709.475254Z_native-order-successor_29748a35/`; forecast replay: `runs/tarraco/2026-12-07/20261207T040856.662300Z_native-order-forecast-replay_2789853a/`; native replay: `runs/tarraco/2026-12-07/20261207T043534.530436Z_native-successor-replay_0d762de4/`.

D91 continued the D83 rebranch from audited D90 at tick 78,400. Its indexed PydanticAI response passed schema validation and selected `expand_housing` (candidate index 55). All 56 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 79,200, population fell 305 to 278, culture held at 40, and favor held at 31. Coverage rose 93 to 116; residents with food held at 36 and fountain access at 0. Farm workers fell 14 to 11, health fell 44 to 36, food stocks held at 1,900, and treasury fell 4,230 to 4,142. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T044005.602962Z_native-order-successor_1e89035a/`; forecast replay: `runs/tarraco/2026-12-07/20261207T044153.107564Z_native-order-forecast-replay_4ecfdae1/`; native replay: `runs/tarraco/2026-12-07/20261207T050736.062539Z_native-successor-replay_6bb7478d/`.

D92 continued the D83 rebranch from audited D91 at tick 79,200. Its indexed PydanticAI response passed schema validation and selected `add_forum_district_1` (candidate index 35). All 56 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 80,000, population rose 278 to 336, culture held at 40, and favor held at 31. Coverage rose 116 to 212; residents with food held at 36 and fountain access at 0. Farm workers rose 11 to 16, health rose 36 to 38, and food stocks rose 1,900 to 2,000 while treasury fell 4,142 to 4,031. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T051231.721133Z_native-order-successor_49f1adc3/`; forecast replay: `runs/tarraco/2026-12-07/20261207T051419.087491Z_native-order-forecast-replay_6000b3c2/`; native replay: `runs/tarraco/2026-12-07/20261207T054030.515198Z_native-successor-replay_fdb79b4b/`.

D93 continued the D83 rebranch from audited D92 at tick 80,000. Its indexed PydanticAI response passed schema validation and selected `expand_housing` (candidate index 57). All 58 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 80,800, population rose 336 to 362, culture held at 40, and favor held at 31. Coverage rose 212 to 248; residents with food held at 36 and fountain access at 0. Farm workers rose 16 to 18, health rose 38 to 40, and food stocks rose 2,000 to 2,200 while treasury fell 4,031 to 3,742. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T054528.832638Z_native-order-successor_d21f977e/`; forecast replay: `runs/tarraco/2026-12-07/20261207T054718.444884Z_native-order-forecast-replay_3011c848/`; native replay: `runs/tarraco/2026-12-07/20261207T061418.843415Z_native-successor-replay_49ca98f1/`.

D94 continued the D83 rebranch from audited D93 at tick 80,800. Its indexed PydanticAI response passed schema validation and selected `expand_housing` (candidate index 55). All 56 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 81,600, population fell 362 to 357, culture held at 40, and favor held at 31. Coverage fell 248 to 192; residents with food held at 36 and fountain access at 0. Farm workers held at 18, health rose 40 to 42, and food stocks rose 2,200 to 2,300 while treasury fell 3,742 to 3,652. Yearly collections rose by 11. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T061901.740634Z_native-order-successor_73a68593/`; forecast replay: `runs/tarraco/2026-12-07/20261207T062048.591925Z_native-order-forecast-replay_11d21bf8/`; native replay: `runs/tarraco/2026-12-07/20261207T064704.050786Z_native-successor-replay_7013ab46/`.

D95 continued the D83 rebranch from audited D94 at tick 81,600. Its indexed PydanticAI response passed schema validation and selected `expand_housing` (candidate index 55). All 56 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 82,400, population fell 357 to 340, culture held at 40, and favor held at 31. Coverage rose 192 to 196; residents with food held at 36 and fountain access at 0. Farm workers fell 18 to 14, health rose 42 to 44, and food stocks rose 2,300 to 2,400 while treasury fell 3,652 to 3,559. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T065153.002947Z_native-order-successor_0d7ab4a4/`; forecast replay: `runs/tarraco/2026-12-07/20261207T065341.750348Z_native-order-forecast-replay_38fc1e8f/`; native replay: `runs/tarraco/2026-12-07/20261207T072002.890419Z_native-successor-replay_867c984b/`.

D96 continued the D83 rebranch from audited D95 at tick 82,400. Its indexed PydanticAI response passed schema validation and selected `expand_housing` (candidate index 55). All 56 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 83,200, population fell 340 to 324, culture held at 40, and favor held at 31. Coverage fell 196 to 161; residents with food held at 36 and fountain access at 0. Farm workers held at 14, health rose 44 to 46, and food stocks rose 2,400 to 2,600 while treasury fell 3,559 to 3,470. Yearly collections rose by 8. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T072506.122169Z_native-order-successor_d163ae49/`; forecast replay: `runs/tarraco/2026-12-07/20261207T072657.065964Z_native-order-forecast-replay_f8eeec1c/`; native replay: `runs/tarraco/2026-12-07/20261207T075357.670246Z_native-successor-replay_c7d4c2f0/`.

D97 continued the D83 rebranch from audited D96 at tick 83,200. Its indexed PydanticAI response passed schema validation and selected `expand_housing` (candidate index 55). All 56 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 84,000, population fell 324 to 302, culture held at 40, and favor held at 31. Coverage rose 161 to 207; residents with food held at 36 and fountain access at 0. Farm workers held at 14, health rose 46 to 48, and food stocks rose 2,600 to 2,700 while treasury fell 3,470 to 3,375. Yearly collections rose by 9. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T075858.651262Z_native-order-successor_280e7dce/`; forecast replay: `runs/tarraco/2026-12-07/20261207T080047.023049Z_native-order-forecast-replay_c1514595/`; native replay: `runs/tarraco/2026-12-07/20261207T082752.332968Z_native-successor-replay_e9b660e1/`.

D98 continued the D83 rebranch from audited D97 at tick 84,000. Its indexed PydanticAI response passed schema validation and selected `add_forum_district_1` (candidate index 35). All 56 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 84,800, population rose 302 to 317, culture held at 40, and favor held at 31. Coverage fell 207 to 173; residents with food held at 36 and fountain access at 0. Farm workers rose 14 to 15, health rose 48 to 50, and food stocks rose 2,700 to 2,900 while treasury fell 3,375 to 3,273. Yearly collections rose by 10. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T083247.634939Z_native-order-successor_07b7d5bc/`; forecast replay: `runs/tarraco/2026-12-07/20261207T083436.941254Z_native-order-forecast-replay_c911a731/`; native replay: `runs/tarraco/2026-12-07/20261207T090256.770466Z_native-successor-replay_387e35f9/`.

D99 continued the D83 rebranch from audited D98 at tick 84,800. Its indexed PydanticAI response passed schema validation and selected `expand_housing` (candidate index 55). All 56 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 85,600, population rose 317 to 326, culture held at 40, prosperity at 4, and favor at 31. Coverage rose 173 to 186; residents with food held at 36 and fountain access at 0. Farm workers rose 15 to 18, health fell 50 to 48, and food stocks held at 2,900 while treasury fell 3,273 to 3,176. Yearly collections rose by 8. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T090754.682073Z_native-order-successor_aafd115e/`; forecast replay: `runs/tarraco/2026-12-07/20261207T090944.499403Z_native-order-forecast-replay_323e252a/`; native replay: `runs/tarraco/2026-12-07/20261207T101042.248013Z_native-successor-replay_9507c75e/`.

D100 continued the D83 rebranch from audited D99 at tick 85,600. Its indexed PydanticAI response passed schema validation and selected `add_forum_district_1` (candidate index 35). All 56 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 86,400, population rose 326 to 342, culture held at 40, prosperity fell 4 to 2, and favor fell 31 to 29. Coverage rose 186 to 223; residents with food held at 36 and fountain access at 0. Farm workers fell 18 to 17, health fell 48 to 46, and food stocks rose 2,900 to 3,100 while treasury fell 3,176 to 3,071. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T094357.469563Z_native-order-successor_36632c03/`; forecast replay: `runs/tarraco/2026-12-07/20261207T094547.521531Z_native-order-forecast-replay_5c49c747/`; native replay: `runs/tarraco/2026-12-07/20261207T101349.103032Z_native-successor-replay_68cea997/`.

D101 continued the D83 rebranch from audited D100 at tick 86,400. Its indexed PydanticAI response passed schema validation and selected `expand_housing` (candidate index 55). All 56 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 87,200, population fell 342 to 325, culture held at 40, prosperity at 2, and favor at 29. Coverage fell 223 to 167; residents with food held at 36 and fountain access at 0. Farm workers fell 17 to 14, health fell 46 to 44, food stocks rose 3,100 to 3,300, and treasury fell 3,071 to 2,980. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T101821.552610Z_native-order-successor_f1345b58/`; forecast replay: `runs/tarraco/2026-12-07/20261207T102014.624648Z_native-order-forecast-replay_b90f91ed/`; native replay: `runs/tarraco/2026-12-07/20261207T104832.317658Z_native-successor-replay_d6427dc2/`.

D102 continued the D83 rebranch from audited D101 at tick 87,200. Its indexed PydanticAI response passed schema validation and selected `add_market_district_3` (candidate index 15). All 56 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 88,000, population fell 325 to 299, culture held at 40, prosperity at 2, and favor at 29. Coverage rose 167 to 187; residents with food fell from 36 to 27 and fountain access remained 0. Farm workers held at 14, health fell 44 to 42, food stocks rose 3,300 to 3,400, and treasury fell 2,980 to 2,913. Yearly collections rose by 8. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T105312.323331Z_native-order-successor_c086de24/`; forecast replay: `runs/tarraco/2026-12-07/20261207T105503.034209Z_native-order-forecast-replay_94746d39/`; native replay: `runs/tarraco/2026-12-07/20261207T112353.689166Z_native-successor-replay_b1212561/`.

D103 continued the D83 rebranch from audited D102 at tick 88,000. Its indexed PydanticAI response passed schema validation and selected `expand_housing` (candidate index 55). All 57 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 88,800, population rose 299 to 327, culture held at 40 and prosperity at 2, while favor fell 29 to 24. Coverage rose 187 to 234; residents with food held at 27 and fountain access at 0. Farm workers rose 14 to 15, health rose 42 to 44, food stocks rose 3,400 to 3,600, and treasury fell 2,913 to 2,826. Yearly collections rose by 9. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T112828.788460Z_native-order-successor_097b41c4/`; forecast replay: `runs/tarraco/2026-12-07/20261207T113024.485361Z_native-order-forecast-replay_b810f19d/`; native replay: `runs/tarraco/2026-12-07/20261207T115957.563641Z_native-successor-replay_ccdb31c0/`.

D104 continued the D83 rebranch from audited D103 at tick 88,800. Its indexed PydanticAI response passed schema validation and selected `add_doctor_district_1` (candidate index 35). All 57 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 89,600, population rose 327 to 335, culture held at 40, prosperity at 2, and favor at 24. Coverage rose 234 to 237; residents with food held at 27 and fountain access at 0. Farm workers rose 15 to 16, health rose 44 to 46, and food stocks rose 3,600 to 3,700 while treasury fell 2,826 to 2,768. Yearly collections rose by 11. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T120441.721249Z_native-order-successor_e97ac193/`; forecast replay: `runs/tarraco/2026-12-07/20261207T120637.561266Z_native-order-forecast-replay_99c98fbe/`; native replay: `runs/tarraco/2026-12-07/20261207T123644.530654Z_native-successor-replay_424a7037/`.

D105 continued the D83 rebranch from audited D104 at tick 89,600. Its indexed PydanticAI response passed schema validation and selected `expand_housing` (candidate index 56). All 57 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 90,400, population held at 335, culture at 40, and prosperity at 2, while favor fell 24 to 21. Coverage fell 237 to 235; residents with food held at 27 and fountain access at 0. Farm workers rose 16 to 17, health rose 46 to 48, food stocks fell 3,700 to 3,000, and treasury fell 2,768 to 2,676. Yearly collections rose by 11. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T124111.030838Z_native-order-successor_451df09d/`; forecast replay: `runs/tarraco/2026-12-07/20261207T124302.907455Z_native-order-forecast-replay_4dfd192e/`; native replay: `runs/tarraco/2026-12-07/20261207T131248.757987Z_native-successor-replay_827b2534/`.

D106 continued the D83 rebranch from audited D105 at tick 90,400. Its indexed PydanticAI response passed schema validation and selected `expand_housing` (candidate index 56). All 57 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 91,200, population fell 335 to 315, culture held at 40, prosperity at 2, and favor at 21. Coverage fell 235 to 150, while residents with food rose 27 to 34 and fountain access remained 0. Farm workers fell 17 to 16, health rose 48 to 50, food stocks rose 3,000 to 3,200, and treasury fell 2,676 to 2,583. Yearly collections rose by 7. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T131731.488464Z_native-order-successor_0ba5ced8/`; forecast replay: `runs/tarraco/2026-12-07/20261207T131927.656074Z_native-order-forecast-replay_5b1aacf5/`; native replay: `runs/tarraco/2026-12-07/20261207T134928.816819Z_native-successor-replay_5c60eac2/`.

D107 continued the D83 rebranch from audited D106 at tick 91,200. Its indexed PydanticAI response passed schema validation and selected `expand_housing` (candidate index 56). All 57 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 92,000, population fell 315 to 299, culture held at 40, prosperity at 2, and favor at 21. Coverage fell 150 to 74; residents with food held at 34 and fountain access at 0. Farm workers fell 16 to 12, health rose 50 to 52, food stocks rose 3,200 to 3,300, and treasury fell 2,583 to 2,487. Yearly collections rose by 3. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T135401.729685Z_native-order-successor_8174812b/`; forecast replay: `runs/tarraco/2026-12-07/20261207T135555.207467Z_native-order-forecast-replay_fffcc737/`; native replay: `runs/tarraco/2026-12-07/20261207T142628.848379Z_native-successor-replay_cc1b1532/`.

D108 continued the D83 rebranch from audited D107 at tick 92,000. Its indexed PydanticAI response passed schema validation and selected `expand_housing` (candidate index 56). All 57 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 92,800, population rose 299 to 312, culture held at 40, prosperity at 2, and favor at 21. Coverage rose 74 to 220; residents with food held at 34 and fountain access at 0. Farm workers rose 12 to 15, health rose 52 to 54, food stocks fell 3,300 to 3,200, and treasury fell 2,487 to 2,402. Yearly collections rose by 10. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T143103.003049Z_native-order-successor_baa8e878/`; forecast replay: `runs/tarraco/2026-12-07/20261207T143256.708411Z_native-order-forecast-replay_91f559d2/`; native replay: `runs/tarraco/2026-12-07/20261207T150315.472277Z_native-successor-replay_bcc77b18/`.

D109 continued the D83 rebranch from audited D108 at tick 92,800. Its indexed PydanticAI response passed schema validation and selected `expand_housing` (candidate index 56). All 57 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 93,600, population rose 312 to 327, culture held at 40, prosperity at 2, and favor at 21. Coverage fell 220 to 217; residents with food held at 34 and fountain access at 0. Farm workers rose 15 to 17, health fell 54 to 52, food stocks rose 3,200 to 3,400, and treasury fell 2,402 to 2,313. Yearly collections rose by 10. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T150841.406264Z_native-order-successor_dbd6add4/`; forecast replay: `runs/tarraco/2026-12-07/20261207T150841.406264Z_native-order-successor_dbd6add4/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T154200.362315Z_native-successor-replay_21feb445/`.

D110 continued the D83 rebranch from audited D109 at tick 93,600. Its indexed PydanticAI response passed schema validation and selected `expand_housing` (candidate index 53). All 54 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 94,400, population fell 327 to 326, culture held at 40, prosperity at 2, and favor at 21. Coverage held at 217; residents with food held at 34 and fountain access at 0. Farm workers fell 17 to 15, health fell 52 to 50, food stocks held at 3,400, and treasury fell 2,313 to 2,219. Yearly collections rose by 10. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T154649.380261Z_native-order-successor_cb10d59e/`; forecast replay: `runs/tarraco/2026-12-07/20261207T154649.380261Z_native-order-successor_cb10d59e/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T161813.129585Z_native-successor-replay_46159162/`.

D111 continued the D83 rebranch from audited D110 at tick 94,400. Its indexed PydanticAI response passed schema validation and selected `expand_housing` (candidate index 52). All 53 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 95,200, population fell 326 to 314, culture held at 40, prosperity at 2, and favor at 21. Coverage fell 217 to 124; residents with food held at 34 and fountain access at 0. Farm workers fell 15 to 12, health fell 50 to 48, food stocks rose 3,400 to 3,600, and treasury fell 2,219 to 2,128. Yearly collections rose by 8. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T162310.400382Z_native-order-successor_3ba4c6d6/`; forecast replay: `runs/tarraco/2026-12-07/20261207T162310.400382Z_native-order-successor_3ba4c6d6/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T165536.436500Z_native-successor-replay_e87a620d/`.

D112 continued the D83 rebranch from audited D111 at tick 95,200. Its indexed PydanticAI response passed schema validation and selected `expand_housing` (candidate index 52). All 53 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 96,000, population fell 314 to 313, culture held at 40, prosperity fell 2 to 0, and favor fell 21 to 17. Coverage rose 124 to 140; residents with food held at 34 and fountain access at 0. Farm workers rose 12 to 14, health fell 48 to 46, food stocks rose 3,600 to 3,700, and treasury fell 2,128 to 2,032. Yearly collections fell from 95 to 0. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T170018.455144Z_native-order-successor_a76e4c49/`; forecast replay: `runs/tarraco/2026-12-07/20261207T170018.455144Z_native-order-successor_a76e4c49/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T173114.865732Z_native-successor-replay_7ea463bc/`.

D113 continued the D83 rebranch from audited D112 at tick 96,000. Its indexed PydanticAI response passed schema validation and selected `expand_housing` (candidate index 56). All 57 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 96,800, population fell 313 to 291, culture held at 40, prosperity at 0, and favor at 17. Coverage rose 140 to 203; residents with food held at 34 and fountain access at 0. Farm workers fell 14 to 12, health fell 46 to 44, food stocks rose 3,700 to 3,900, and treasury fell 2,032 to 1,942. Yearly collections rose from 0 to 8. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T173554.447068Z_native-order-successor_6fa15556/`; forecast replay: `runs/tarraco/2026-12-07/20261207T173554.447068Z_native-order-successor_6fa15556/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T180956.634690Z_native-successor-replay_96113098/`.

D114 continued the D83 rebranch from audited D113 at tick 96,800. Its indexed PydanticAI response passed schema validation and selected `expand_housing` (candidate index 56). All 57 legal roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 97,600, population rose 291 to 296, culture held at 40, prosperity at 0, and favor at 17. Coverage rose 203 to 220; residents with food held at 34 and fountain access at 0. Farm workers held at 12, health rose 44 to 46, food stocks fell 3,900 to 2,400, and treasury fell 1,942 to 1,900. Yearly collections rose by 10. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T181433.155960Z_native-order-successor_669747bb/`; forecast replay: `runs/tarraco/2026-12-07/20261207T181433.155960Z_native-order-successor_669747bb/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T184825.530760Z_native-successor-replay_9578f897/`.

D115 continued the D83 rebranch from audited D114 at tick 97,600. Its indexed PydanticAI response passed schema validation and selected `send_lavish_gift` (candidate index 11) from the 12 legal roots. All 12 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 98,400, population rose 296 to 342, culture held at 40, prosperity at 0, and favor rose 17 to 27. Coverage fell 220 to 173; residents with food held at 34 and fountain access at 0. Farm workers rose 12 to 16, health rose 46 to 48, food stocks rose 2,400 to 2,600, and treasury fell 1,900 to 1,873. Yearly collections rose by 9. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T185317.178602Z_native-order-successor_a4aa3ae2/`; forecast replay: `runs/tarraco/2026-12-07/20261207T185317.178602Z_native-order-successor_a4aa3ae2/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T190129.053694Z_native-successor-replay_98fdf874/`.

D116 continued the D83 rebranch from audited D115 at tick 98,400. Its indexed PydanticAI response passed schema validation and selected `send_modest_gift` (candidate index 1) from the 10 legal roots. All 10 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 99,200, population rose 342 to 354, culture held at 40, prosperity at 0, and favor rose 27 to 28. Coverage rose 173 to 216; residents with food fell 34 to 25 and fountain access stayed at 0. Farm workers rose 16 to 18, health rose 48 to 50, food stocks rose 2,600 to 2,800, and treasury fell 1,873 to 1,842. Yearly collections rose by 8. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T190622.708411Z_native-order-successor_26d58c9f/`; forecast replay: `runs/tarraco/2026-12-07/20261207T190622.708411Z_native-order-successor_26d58c9f/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T191351.785743Z_native-successor-replay_3adad968/`.

D117 continued the D83 rebranch from audited D116 at tick 99,200. Its indexed PydanticAI response passed schema validation and selected `send_modest_gift` (candidate index 1) from the 10 legal roots. All 10 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 100,000, population held at 354, culture at 40, prosperity at 0, and favor at 28. Coverage fell 216 to 170; residents with food held at 25 and fountain access at 0. Farm workers fell 18 to 13, health rose 50 to 52, food stocks rose 2,800 to 2,900, and treasury fell 1,842 to 1,811. Yearly collections rose by 8. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T191834.222168Z_native-order-successor_74411a70/`; forecast replay: `runs/tarraco/2026-12-07/20261207T191834.222168Z_native-order-successor_74411a70/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T192608.195049Z_native-successor-replay_f6963f8b/`.

D118 continued the D83 rebranch from audited D117 at tick 100,000. Its indexed PydanticAI response passed schema validation and selected `send_modest_gift` (candidate index 1) from the 10 legal roots. All 10 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 100,800, population fell 354 to 342, culture held at 40, prosperity at 0, and favor at 28. Coverage rose 170 to 221; residents with food held at 25 and fountain access at 0. Farm workers fell 13 to 12, health rose 52 to 54, food stocks rose 2,900 to 3,100, and treasury fell 1,811 to 1,783. Yearly collections rose by 11. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T193052.133999Z_native-order-successor_d64b96d3/`; forecast replay: `runs/tarraco/2026-12-07/20261207T193052.133999Z_native-order-successor_d64b96d3/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T193821.068219Z_native-successor-replay_03d0270a/`.

D119 continued the D83 rebranch from audited D118 at tick 100,800. Its indexed PydanticAI response passed schema validation and selected `landscape_district_1` (candidate index 7) from the 9 legal roots. All 9 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 101,600, population fell 342 to 326, culture held at 40, prosperity at 0, and favor at 28. Coverage rose 221 to 229; residents with food held at 25 and fountain access at 0. Farm workers held at 12, health rose 54 to 56, food stocks rose 3,100 to 3,200, and treasury fell 1,783 to 1,709. Yearly collections rose by 11. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T194309.233149Z_native-order-successor_4136d17b/`; forecast replay: `runs/tarraco/2026-12-07/20261207T194309.233149Z_native-order-successor_4136d17b/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T195004.781571Z_native-successor-replay_868080a0/`.

D120 continued the D83 rebranch from audited D119 at tick 101,600. Its indexed PydanticAI response passed schema validation and selected `landscape_district_1` from the 9 legal roots. All 9 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 102,400, population fell 326 to 304, culture held at 40, prosperity at 0, and favor at 28. Coverage fell 229 to 214; residents with food held at 25 and fountain access at 0. Farm workers fell 12 to 10, health fell 56 to 44, food stocks rose 3,200 to 3,300, and treasury fell 1,709 to 1,660. Yearly collections rose by 10. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T195443.191330Z_native-order-successor_c668fc47/`; forecast replay: `runs/tarraco/2026-12-07/20261207T195443.191330Z_native-order-successor_c668fc47/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T200142.462212Z_native-successor-replay_a4eea5ce/`.

D121 continued the D83 rebranch from audited D120 at tick 102,400. Its indexed PydanticAI response passed schema validation and selected `landscape_district_2` from the 9 legal roots. All 9 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 103,200, population rose 304 to 309, culture held at 40, prosperity at 0, and favor at 28. Coverage fell 214 to 192; residents with food rose 25 to 35 and fountain access remained 0. Farm workers fell 10 to 8, health fell 44 to 42, food stocks rose 3,300 to 3,400, and treasury fell 1,660 to 1,598. Yearly collections rose by 10. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T200629.048950Z_native-order-successor_77ca755e/`; forecast replay: `runs/tarraco/2026-12-07/20261207T200629.048950Z_native-order-successor_77ca755e/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T201333.098077Z_native-successor-replay_b69aa7b4/`.

D122 continued the D83 rebranch from audited D121 at tick 103,200. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_up` (candidate index 5) from the 8 legal roots. All 8 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 104,000, population rose 309 to 323, culture held at 40, prosperity at 0, and favor at 28. Coverage fell 192 to 151; residents with food held at 35 and fountain access at 0. Farm workers rose 8 to 11, health held at 42, food stocks rose 3,400 to 3,600, and treasury fell 1,598 to 1,570. Yearly collections rose by 7. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T201815.393165Z_native-order-successor_b95bed10/`; forecast replay: `runs/tarraco/2026-12-07/20261207T201815.393165Z_native-order-successor_b95bed10/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T202449.204852Z_native-successor-replay_d2436ae7/`.

D123 continued the D83 rebranch from audited D122 at tick 104,000. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_up` (candidate index 5) from the 8 legal roots. All 8 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 104,800, population rose 323 to 324, culture held at 40, prosperity at 0, and favor at 28. Coverage rose 151 to 193; residents with food held at 35 and fountain access at 0. Farm workers held at 11, health fell 42 to 40, food stocks rose 3,600 to 3,700, and treasury fell 1,570 to 1,546. Yearly collections fell by 2. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T202932.608701Z_native-order-successor_690a3db3/`; forecast replay: `runs/tarraco/2026-12-07/20261207T202932.608701Z_native-order-successor_690a3db3/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T203552.631760Z_native-successor-replay_9b45e1be/`.

D124 continued the D83 rebranch from audited D123 at tick 104,800. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_up` (candidate index 5) from the 8 legal roots. All 8 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 105,600, population fell 324 to 323, culture held at 40, prosperity at 0, and favor fell 28 to 26. Coverage fell 193 to 172; residents with food rose 35 to 37 and fountain access remained 0. Farm workers rose 11 to 13, health rose 40 to 42, food stocks rose 3,700 to 3,900, and treasury fell 1,546 to 1,521. Yearly collections fell by 104 to zero. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T204100.542362Z_native-order-successor_fcc1e7d0/`; forecast replay: `runs/tarraco/2026-12-07/20261207T204100.542362Z_native-order-successor_fcc1e7d0/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T204730.215919Z_native-successor-replay_8307e9ee/`.

D125 continued the D83 rebranch from audited D124 at tick 105,600. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_up` (candidate index 5) from the 8 legal roots. All 8 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 106,400, population fell 323 to 297, culture held at 40, prosperity at 0, and favor at 26. Coverage rose 172 to 211; residents with food held at 37 and fountain access remained 0. Farm workers fell 13 to 9, health rose 42 to 44, food stocks rose 3,900 to 4,000, and treasury fell 1,521 to 1,502. Yearly collections rose from zero to 14. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T205222.447250Z_native-order-successor_fcc87000/`; forecast replay: `runs/tarraco/2026-12-07/20261207T205222.447250Z_native-order-successor_fcc87000/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T205841.590678Z_native-successor-replay_e3c7e901/`.

D126 continued the D83 rebranch from audited D125 at tick 106,400. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_up` (candidate index 5) from the 8 legal roots. All 8 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 107,200, population rose 297 to 321, culture held at 40, prosperity at 0, and favor at 26. Coverage rose 211 to 217; residents with food held at 37 and fountain access remained 0. Farm workers rose 9 to 11, health rose 44 to 46, food stocks held at 4,000, and treasury fell 1,502 to 1,484. Yearly collections rose 17 to 31. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T210328.872512Z_native-order-successor_7ea9676e/`; forecast replay: `runs/tarraco/2026-12-07/20261207T210328.872512Z_native-order-successor_7ea9676e/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T211002.802217Z_native-successor-replay_20504025/`.

D127 continued the D83 rebranch from audited D126 at tick 107,200. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down` from the 9 legal roots. All 9 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 108,000, population held at 321, culture at 40, prosperity at 0, and favor at 26. Coverage fell 217 to 159; residents with food held at 37 and fountain access remained 0. Farm workers rose 11 to 13, health rose 46 to 48, food stocks rose 4,000 to 4,100, and treasury fell 1,484 to 1,460. Yearly collections rose by 11 to 42. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T211452.435704Z_native-order-successor_58ca9ffa/`; forecast replay: `runs/tarraco/2026-12-07/20261207T211452.435704Z_native-order-successor_58ca9ffa/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T212158.336445Z_native-successor-replay_b8d4d16b/`.

D128 continued the D83 rebranch from audited D127 at tick 108,000. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down` from the 9 legal roots. All 9 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 108,800, population fell 321 to 299, culture held at 40, prosperity at 0, and favor at 26. Coverage fell 159 to 135; residents with food held at 37 and fountain access remained 0. Farm workers fell 13 to 10, health fell 48 to 46, food stocks rose 4,100 to 4,300, and treasury fell 1,460 to 1,433. Yearly collections rose by 7 to 49. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T212647.146489Z_native-order-successor_763b8dfe/`; forecast replay: `runs/tarraco/2026-12-07/20261207T212647.146489Z_native-order-successor_763b8dfe/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T213357.398881Z_native-successor-replay_d816018f/`.

D129 continued the D83 rebranch from audited D128 at tick 108,800. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down` from the 9 legal roots. All 9 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 109,600, population rose 299 to 304, culture held at 40, prosperity at 0, and favor fell 26 to 21. Coverage rose 135 to 232; residents with food held at 37 and fountain access remained 0. Farm workers rose 10 to 11, health rose 46 to 48, food stocks rose 4,300 to 4,400, and treasury fell 1,433 to 1,414. Yearly collections rose by 13 to 62. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T213857.854031Z_native-order-successor_de4955c4/`; forecast replay: `runs/tarraco/2026-12-07/20261207T213857.854031Z_native-order-successor_de4955c4/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T214605.704639Z_native-successor-replay_8586ce82/`.

D130 continued the D83 rebranch from audited D129 at tick 109,600. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down` from the 9 legal roots. All 9 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 110,400, population rose 304 to 341, culture held at 40, prosperity at 0, and favor at 21. Coverage rose 232 to 258; residents with food held at 37 and fountain access remained 0. Farm workers rose 11 to 12, health rose 48 to 50, food stocks fell 4,400 to 2,500, and treasury fell 1,414 to 1,392. Yearly collections rose by 13 to 75. The substantial population gain came with a sharp food-reserve decline; victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T215057.298887Z_native-order-successor_7c7f9e29/`; forecast replay: `runs/tarraco/2026-12-07/20261207T215057.298887Z_native-order-successor_7c7f9e29/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T215823.544317Z_native-successor-replay_47c86576/`.

D131 continued the D83 rebranch from audited D130 at tick 110,400. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down` from the 9 legal roots. All 9 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 112,000, population rose 341 to 371, culture held at 40, prosperity at 0, and favor at 21. Coverage fell 258 to 251; residents with food rose 37 to 39 and fountain access remained 0. Farm workers rose 12 to 13, health fell 50 to 48, food stocks recovered from 2,500 to 4,700, and treasury fell 1,392 to 1,364. Yearly collections rose by 12 to 87. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T220313.974318Z_native-order-successor_e43b1872/`; forecast replay: `runs/tarraco/2026-12-07/20261207T220313.974318Z_native-order-successor_e43b1872/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T221042.286961Z_native-successor-replay_cf679779/`.

D132 continued the D83 rebranch from audited D131 at tick 112,000. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down` from the 9 legal roots. All 9 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 112,800, population fell 371 to 366, culture held at 40, prosperity at 0, and favor at 21. Coverage fell 251 to 105; residents with food held at 39 and fountain access remained 0. Farm workers held at 13, health fell 48 to 46, food stocks rose 4,700 to 4,900, and treasury fell 1,364 to 1,329. Yearly collections rose by 5 to 92. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T221530.795161Z_native-order-successor_c1b4bcbd/`; forecast replay: `runs/tarraco/2026-12-07/20261207T221530.795161Z_native-order-successor_c1b4bcbd/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T222257.468339Z_native-successor-replay_0aacc49c/`.

D133 continued the D83 rebranch from audited D132 at tick 112,800. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down` from the 9 legal roots. All 9 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 114,400, population held at 366, culture at 40, prosperity at 0, and favor fell 21 to 18. Coverage rose 105 to 192; residents with food held at 39 and fountain access remained 0. Farm workers held at 13, health fell 46 to 44, food stocks held at 4,900, and treasury fell 1,329 to 1,297. Yearly collections rose by 7 to 99. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T222752.775743Z_native-order-successor_ac88d4c4/`; forecast replay: `runs/tarraco/2026-12-07/20261207T222752.775743Z_native-order-successor_ac88d4c4/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T223512.006918Z_native-successor-replay_e68156d1/`.

D134 continued the D83 rebranch from audited D133 at tick 114,400. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down` from the 9 legal roots. All 9 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 116,000, population held at 366, culture at 40, prosperity at 0, and favor at 18. Coverage rose 192 to 252; residents with food held at 39 and fountain access remained 0. Farm workers rose 13 to 14, health fell 44 to 42, food stocks rose 4,900 to 5,100, and treasury fell 1,297 to 1,266. Yearly collections rose by 8 to 107. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T224006.782563Z_native-order-successor_357e2da8/`; forecast replay: `runs/tarraco/2026-12-07/20261207T224006.782563Z_native-order-successor_357e2da8/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T224737.475519Z_native-successor-replay_a9652109/`.

D135 continued the D83 rebranch from audited D134 at tick 116,000. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down` from the 9 legal roots. All 9 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 116,800, population held at 366, culture at 40, prosperity at 0, and favor at 18. Coverage rose 252 to 269; residents with food held at 39 and fountain access remained 0. Farm workers rose 14 to 15, health fell 42 to 40, food stocks fell 5,100 to 4,900, and treasury fell 1,266 to 1,235. Yearly collections rose by 8 to 115. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T225230.373768Z_native-order-successor_d7b00370/`; forecast replay: `runs/tarraco/2026-12-07/20261207T225230.373768Z_native-order-successor_d7b00370/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T230008.872531Z_native-successor-replay_ad70846e/`.

D136 continued the D83 rebranch from audited D135 at tick 116,800. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down` from the 9 legal roots. All 9 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 117,600, population rose 366 to 380, culture held at 40, prosperity at 0, and favor fell 18 to 16. Coverage fell 269 to 211; residents with food held at 39 and fountain access remained 0. Farm workers fell 15 to 14, health rose 40 to 42, food stocks rose 4,900 to 5,200, and treasury fell 1,235 to 1,201. Yearly collections fell 115 to zero. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T230502.395607Z_native-order-successor_b5244ab1/`; forecast replay: `runs/tarraco/2026-12-07/20261207T230502.395607Z_native-order-successor_b5244ab1/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T231240.687622Z_native-successor-replay_0860e080/`.

D137 continued the D83 rebranch from audited D136 at tick 115,200. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down` from the 9 legal roots. All 9 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 116,000 population held at 380, culture at 40, prosperity at 0, and favor at 16. Coverage fell 211 to 193; residents with food held at 39 and fountain access remained 0. Farm workers rose 14 to 15, health rose 42 to 44, food stocks rose 5,200 to 5,400, and treasury fell 1,201 to 1,166. Yearly collections rose from zero to 4. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T231732.938418Z_native-order-successor_9596b2ae/`; forecast replay: `runs/tarraco/2026-12-07/20261207T231732.938418Z_native-order-successor_9596b2ae/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T232512.253588Z_native-successor-replay_eed71fb5/`.

D138 continued the D83 rebranch from audited D137 at tick 116,000. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down` from the 9 legal roots. All 9 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 116,800 population rose 380 to 381, culture held at 40, prosperity at 0, and favor at 16. Coverage rose 193 to 204; residents with food held at 39 and fountain access remained 0. Farm workers fell 15 to 14, health rose 44 to 46, food stocks held at 5,400, and treasury fell 1,166 to 1,129. Yearly collections rose from 4 to 6. Native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T233004.275149Z_native-order-successor_03e716e4/`; forecast replay: `runs/tarraco/2026-12-07/20261207T233004.275149Z_native-order-successor_03e716e4/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T233746.730426Z_native-successor-replay_7d7cfb8a/`.

D139 continued the D83 rebranch from audited D138 at tick 116,800. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down` from the 9 legal roots. All 9 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 117,600 population rose 381 to 467, culture held at 40, prosperity at 0, and favor at 16. Coverage rose 204 to 257; residents with food rose 39 to 45 and fountain access rose from 0 to 11. Farm workers rose 14 to 20, health rose 46 to 48, food stocks rose 5,400 to 5,500, and treasury fell 1,129 to 1,087. Yearly collections rose from 6 to 8. This is the first audited D83 continuation in this sequence with nonzero fountain access, alongside a substantial population increase; victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T234244.092101Z_native-order-successor_1f31cf86/`; forecast replay: `runs/tarraco/2026-12-07/20261207T234244.092101Z_native-order-successor_1f31cf86/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-07/20261207T235017.528552Z_native-successor-replay_e0a87e73/`.

D140 continued the D83 rebranch from audited D139 at tick 117,600. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down` from the 9 legal roots. All 9 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 118,400 population rose 467 to 513, culture held at 40, prosperity at 0, and favor at 16. Coverage rose 257 to 259; residents with food rose 45 to 59 and fountain access rose 11 to 17. Farm workers fell 20 to 18, health rose 48 to 49, food stocks rose 5,500 to 6,500, and treasury fell 1,087 to 1,037. Yearly collections rose from 8 to 9. Both food and fountain access continued to expand, but native victory remains false. Run:
`runs/tarraco/2026-12-07/20261207T235518.088646Z_native-order-successor_657a3b66/`; forecast replay: `runs/tarraco/2026-12-07/20261207T235518.088646Z_native-order-successor_657a3b66/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T000258.657718Z_native-successor-replay_398e5846/`.

D141 continued the D83 rebranch from audited D140 at tick 118,400. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down` from the 9 legal roots. All 9 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 119,200 population rose 513 to 609, culture fell 40 to 22, prosperity remained 0, and favor remained 16. Coverage rose 259 to 284; residents with food rose 59 to 78 and fountain access rose 17 to 25. Farm workers rose 18 to 20, health held at 49, food stocks rose 6,500 to 6,600, and treasury fell 1,037 to 977. Yearly collections held at 9. The service and population gains came with a sharp culture loss; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T000805.159744Z_native-order-successor_30e430f8/`; forecast replay: `runs/tarraco/2026-12-08/20261208T000805.159744Z_native-order-successor_30e430f8/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T001559.608747Z_native-successor-replay_ad6ad871/`.

D142 continued the D83 rebranch from audited D141 at tick 119,200. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_down` (candidate index 3) from the 8 legal roots. All 8 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 120,000 population rose 609 to 734, culture recovered 22 to 35, prosperity remained 0, and favor remained 16. Coverage rose 284 to 307; residents with food rose 78 to 131 and fountain access held at 25. Farm workers held at 20, health rose 49 to 51, food stocks fell 6,600 to 5,900, and treasury fell 977 to 908. Yearly collections held at 9. The wage reduction coincided with a large population and food-access gain and partial culture recovery, alongside lower reserves and savings; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T002049.619208Z_native-order-successor_d4558560/`; forecast replay: `runs/tarraco/2026-12-08/20261208T002049.619208Z_native-order-successor_d4558560/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T002832.002569Z_native-successor-replay_78c5130b/`.

D143 continued the D83 rebranch from audited D142 at tick 120,000. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_up` from the 9 legal roots. All 9 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 120,800 population rose 734 to 886, culture fell 35 to 31, prosperity remained 0, and favor remained 16. Coverage rose 307 to 586; residents with food rose 131 to 143 and fountain access rose 25 to 27. Farm workers held at 20, health fell 51 to 49, food stocks held at 5,900, and treasury fell 908 to 823. Yearly collections held at 9. The wage increase coincided with a large rise in population and coverage, with modest service gains and lower culture, health, and savings; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T003323.388078Z_native-order-successor_22529d8c/`; forecast replay: `runs/tarraco/2026-12-08/20261208T003323.388078Z_native-order-successor_22529d8c/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T004125.066564Z_native-successor-replay_91f4ed07/`.

D144 continued the D83 rebranch from audited D143 at tick 120,800. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_up` from the 9 legal roots. All 9 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 121,600 population rose 886 to 997, culture held at 31, prosperity remained 0, and favor remained 16. Coverage rose 586 to 818; residents with food rose 143 to 162 and fountain access rose 27 to 31. Farm workers held at 20, health rose 49 to 51, food stocks fell 5,900 to 5,700, and treasury fell 823 to 729. Yearly collections held at 9. Population and all measured services expanded, while finances weakened; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T004613.352824Z_native-order-successor_20b91582/`; forecast replay: `runs/tarraco/2026-12-08/20261208T004613.352824Z_native-order-successor_20b91582/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T005411.594918Z_native-successor-replay_23b2d6d5/`.

D145 continued the D83 rebranch from audited D144 at tick 121,600. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_up` from the 9 legal roots. All 9 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 122,400 population rose 997 to 1,020, culture fell 31 to 22, prosperity remained 0, and favor remained 16. Coverage rose 818 to 966; residents with food rose 162 to 169 and fountain access held at 31. Farm workers held at 20, health rose 51 to 53, food stocks rose 5,700 to 5,800, and treasury fell 729 to 632. Yearly collections held at 9. Coverage and food access advanced while culture and finances weakened; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T005902.560696Z_native-order-successor_f52ac835/`; forecast replay: `runs/tarraco/2026-12-08/20261208T005902.560696Z_native-order-successor_f52ac835/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T010706.228083Z_native-successor-replay_b1c4cd4b/`.

D146 continued the D83 rebranch from audited D145 at tick 122,400. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_up` from the 9 legal roots. All 9 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 123,200 population rose 1,020 to 1,046, culture held at 22, prosperity remained 0, and favor remained 16. Coverage rose 966 to 1,012; residents with food fell 169 to 155 and fountain access held at 31. Farm workers held at 20, health rose 53 to 55, food stocks rose 5,800 to 6,000, and treasury fell 632 to 532. Yearly collections held at 9. Population, coverage, health, and reserves rose while food access and savings fell; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T011158.344243Z_native-order-successor_b24d82dc/`; forecast replay: `runs/tarraco/2026-12-08/20261208T011158.344243Z_native-order-successor_b24d82dc/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T012003.032230Z_native-successor-replay_916920a4/`.

D147 continued the D83 rebranch from audited D146 at tick 123,200. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_up` from the 9 legal roots. All 9 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 124,000 population fell 1,046 to 1,040, culture held at 22, prosperity remained 0, and favor remained 16. Coverage fell 1,012 to 924; residents with food rose 155 to 178 and fountain access held at 31. Farm workers held at 20, health rose 55 to 57, food stocks fell 6,000 to 4,000, and treasury fell 532 to 429. Yearly collections held at 9. Food access and health rose, but coverage, population, reserves, and savings fell; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T012452.564043Z_native-order-successor_c55b82a7/`; forecast replay: `runs/tarraco/2026-12-08/20261208T012452.564043Z_native-order-successor_c55b82a7/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T013303.587332Z_native-successor-replay_0767f5a3/`.

D148 continued the D83 rebranch from audited D147 at tick 124,000. Its indexed PydanticAI response passed schema validation and selected `landscape_district_3` from the 9 legal roots. All 9 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 124,800 population held at 1,046, culture at 22, prosperity remained 0, and favor fell 16 to 14. Coverage held at 1,012; residents with food rose 178 to 184 and fountain access held at 31. Farm workers held at 20, health rose 57 to 59, food stocks rose 4,000 to 4,200, and treasury fell 429 to 176. Yearly collections fell from 9 to zero. The landscaping action coincided with small food-service and health gains but substantial losses in favor, treasury, and collections; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T013753.760415Z_native-order-successor_b2d67106/`; forecast replay: `runs/tarraco/2026-12-08/20261208T013753.760415Z_native-order-successor_b2d67106/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T014600.079487Z_native-successor-replay_7030413e/`.

D149 continued the D83 rebranch from audited D148 at tick 124,800. Its indexed PydanticAI response passed schema validation and selected `landscape_district_0` from the 8 legal roots. All 8 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 125,600 population rose 1,046 to 1,048, culture held at 22, prosperity remained 0, and favor held at 14. Coverage rose 1,012 to 1,048; residents with food rose 184 to 186 and fountain access held at 31. Farm workers held at 20, health fell 59 to 51, food stocks rose 4,200 to 4,300, and treasury fell 176 to 23. Yearly collections remained zero. Coverage and food access reached population parity, but health fell and savings neared exhaustion; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T015049.797882Z_native-order-successor_0ce5d626/`; forecast replay: `runs/tarraco/2026-12-08/20261208T015049.797882Z_native-order-successor_0ce5d626/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T015819.690168Z_native-successor-replay_9e571576/`.

D150 continued the D83 rebranch from audited D149 at tick 125,600. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_up` from the 8 legal roots. All 8 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 126,400 population held at 1,048, culture held at 22, prosperity remained 0, and favor fell 14 to 9. Coverage rose 1,048 to 1,050; residents with food held at 186 and fountain access held at 31. Farm workers held at 20, health rose 51 to 53, food stocks rose 4,300 to 4,500, and treasury fell from 23 to -83. Yearly collections remained zero. The wage increase coincided with small health and coverage gains but drove treasury below zero; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T020314.558406Z_native-order-successor_c28e86dd/`; forecast replay: `runs/tarraco/2026-12-08/20261208T020314.558406Z_native-order-successor_c28e86dd/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T021046.874287Z_native-successor-replay_1f2a1ff2/`.

D151 continued the D83 rebranch from audited D150 at tick 126,400. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_up` from the 8 legal roots. All 8 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 127,200 population held at 1,048, culture held at 22, prosperity remained 0, and favor fell 9 to 6. Coverage fell 1,050 to 1,014; residents with food held at 186 and fountain access held at 31. Farm workers held at 20, health rose 53 to 55, food stocks rose 4,500 to 4,600, and treasury fell from -83 to -193. Yearly collections remained zero. Health rose, but financial distress deepened and coverage slipped; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T021537.883357Z_native-order-successor_17bed2c3/`; forecast replay: `runs/tarraco/2026-12-08/20261208T021537.883357Z_native-order-successor_17bed2c3/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T022257.184207Z_native-successor-replay_a4c799c5/`.

D152 continued the D83 rebranch from audited D151 at tick 127,200. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_up` from the 8 legal roots. All 8 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 128,000 population fell 1,048 to 1,038, culture held at 22, prosperity remained 0, and favor held at 6. Coverage fell 1,014 to 1,004; residents with food held at 186 and fountain access at 31. Farm workers held at 20, health rose 55 to 57, food stocks rose 4,600 to 4,800, and treasury fell from -193 to -307. Yearly collections remained zero. Health and reserves improved slightly, while population, coverage, and finances worsened; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T022801.745776Z_native-order-successor_f9cb2e64/`; forecast replay: `runs/tarraco/2026-12-08/20261208T022801.745776Z_native-order-successor_f9cb2e64/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T023528.810676Z_native-successor-replay_1c1f16bf/`.

D153 continued the D83 rebranch from audited D152 at tick 128,000. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_up` from the 8 legal roots. All 8 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 128,800, population held at 1,038, culture held at 22, prosperity remained 0, and favor held at 6. Coverage fell 1,004 to 954; residents with food held at 186 and fountain access at 31. Farm workers held at 20, health rose 57 to 59, food stocks rose 4,800 to 4,900, and treasury fell from -307 to -425. Yearly collections remained zero. Health and reserves improved slightly, while coverage and finances worsened; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T024016.820800Z_native-order-successor_7104f1e6/`; forecast replay: `runs/tarraco/2026-12-08/20261208T024016.820800Z_native-order-successor_7104f1e6/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T024746.191257Z_native-successor-replay_9ab1f988/`.

D154 continued the D83 rebranch from audited D153 at tick 128,800. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_up` from the 8 legal roots. All 8 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 129,600, population held at 1,038, culture held at 22, prosperity remained 0, and favor held at 6. Coverage rose 954 to 1,013; residents with food held at 186 and fountain access at 31. Farm workers held at 20, health rose 59 to 61, food stocks fell 4,900 to 4,800, and treasury fell from -425 to -547. Yearly collections remained zero. Coverage and health improved, but finances and reserves worsened; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T025633.766978Z_native-order-successor_749ecdf3/`; forecast replay: `runs/tarraco/2026-12-08/20261208T025633.766978Z_native-order-successor_749ecdf3/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T030437.705514Z_native-successor-replay_762e53a5/`.

D155 continued the D83 rebranch from audited D154 at tick 129,600. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_up` from the 8 legal roots. All 8 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 130,400, population held at 1,038, culture held at 22, prosperity remained 0, and favor held at 6. Coverage rose 1,013 to 1,038, matching population; residents with food held at 186 and fountain access at 31. Farm workers held at 20, health rose 61 to 63, food stocks fell 4,800 to 4,700, and treasury fell from -547 to -673. Yearly collections remained zero. Measured coverage reached population parity and health improved, while finances and reserves worsened; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T030949.576023Z_native-order-successor_df8be1fe/`; forecast replay: `runs/tarraco/2026-12-08/20261208T030949.576023Z_native-order-successor_df8be1fe/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T031715.435874Z_native-successor-replay_68fc63b0/`.

D156 continued the D83 rebranch from audited D155 at tick 130,400. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_up` from the 8 legal roots. All 8 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 131,200, population held at 1,038, culture held at 22, prosperity remained 0, and favor held at 6. Coverage fell 1,038 to 1,004; residents with food held at 186 and fountain access at 31. Farm workers held at 20, health rose 63 to 65, food stocks rose 4,700 to 4,800, and treasury fell from -673 to -803. Yearly collections remained zero. Health and reserves improved, while coverage and finances worsened; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T032237.118656Z_native-order-successor_9e109d16/`; forecast replay: `runs/tarraco/2026-12-08/20261208T032237.118656Z_native-order-successor_9e109d16/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T033001.629661Z_native-successor-replay_e6113659/`.

D157 continued the D83 rebranch from audited D156 at tick 131,200. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_up` from the 8 legal roots. All 8 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 132,000, population held at 1,038, culture held at 22, prosperity remained 0, and favor fell from 6 to 1. Coverage fell 1,004 to 997; residents with food held at 186 and fountain access at 31. Farm workers held at 20, health rose 65 to 67, food stocks rose 4,800 to 4,900, and treasury fell from -803 to -937. Yearly collections remained zero. Health and reserves improved slightly, while favor, coverage, and finances worsened; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T033521.422472Z_native-order-successor_5a1484fd/`; forecast replay: `runs/tarraco/2026-12-08/20261208T033521.422472Z_native-order-successor_5a1484fd/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T034248.972926Z_native-successor-replay_8ebd70bb/`.

D158 continued the D83 rebranch from audited D157 at tick 132,000. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_up` from the 8 legal roots. All 8 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 132,800, population held at 1,038, culture held at 22, prosperity remained 0, and favor held at 1. Coverage fell 997 to 939; residents with food held at 186 and fountain access at 31. Farm workers held at 20, health rose 67 to 69, food stocks fell 4,900 to 4,700, and treasury fell from -937 to -1,076. Yearly collections remained zero. Health improved, while coverage, food reserves, and finances worsened; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T034810.627880Z_native-order-successor_0345bf68/`; forecast replay: `runs/tarraco/2026-12-08/20261208T034810.627880Z_native-order-successor_0345bf68/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T035537.056522Z_native-successor-replay_53b7e024/`.

D159 continued the D83 rebranch from audited D158 at tick 132,800. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_up` from the 8 legal roots. All 8 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 133,600, population fell from 1,038 to 1,033, culture held at 22, prosperity remained 0, and favor held at 1. Coverage rose 939 to 1,033, matching population; residents with food held at 186 and fountain access at 31. Farm workers held at 20, health rose 69 to 71, food stocks rose 4,700 to 4,900, and treasury fell from -1,076 to -1,220. Yearly collections remained zero. Health and reserves improved while population and finances worsened; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T040053.503147Z_native-order-successor_01cf0619/`; forecast replay: `runs/tarraco/2026-12-08/20261208T040053.503147Z_native-order-successor_01cf0619/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T040826.078190Z_native-successor-replay_01f12457/`.

D160 continued the D83 rebranch from audited D159 at tick 133,600. Its indexed PydanticAI response passed schema validation and selected `landscape_district_0` from the 8 legal roots. All 8 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 134,400, population held at 1,033, culture held at 22, prosperity remained 0, and favor fell from 1 to 0. Coverage rose 997 to 1,033, matching population; residents with food held at 186 and fountain access at 31. Farm workers held at 20, health rose 71 to 73, food stocks rose 4,900 to 5,000, and treasury fell from -1,220 to -1,377. Yearly collections remained zero. Coverage returned to population parity and health and reserves improved slightly, while favor and finances worsened; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T041340.804171Z_native-order-successor_f37c47d4/`; forecast replay: `runs/tarraco/2026-12-08/20261208T041340.804171Z_native-order-successor_f37c47d4/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T042109.016563Z_native-successor-replay_8ba3134e/`.

D161 continued the D83 rebranch from audited D160 at tick 134,400. Its indexed PydanticAI response passed schema validation and selected `send_lavish_gift` from the 7 legal roots. All 7 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 135,200, population held at 1,033, culture rose 22 to 24, prosperity remained 0, and favor rose from 0 to 10. Coverage held at 1,033, matching population; residents with food held at 186 and fountain access at 31. Farm workers held at 20, health rose 73 to 75, food stocks fell 5,000 to 3,600, and treasury fell from -1,377 to -1,523. Yearly collections remained zero. The gift coincided with higher favor and culture while consuming food reserves and worsening the deficit; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T042622.990760Z_native-order-successor_563a6692/`; forecast replay: `runs/tarraco/2026-12-08/20261208T042622.990760Z_native-order-successor_563a6692/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T043311.883586Z_native-successor-replay_4fdb321b/`.

D162 continued the D83 rebranch from audited D161 at tick 135,200. Its indexed PydanticAI response passed schema validation and selected `send_generous_gift` from the 6 legal roots. All 6 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 136,000, population held at 1,033, culture held at 24, prosperity remained 0, and favor fell from 10 to 3. Coverage fell 1,033 to 965; residents with food held at 186 and fountain access at 31. Farm workers held at 20, health rose 75 to 76, food stocks rose 3,600 to 3,700, and treasury fell from -1,523 to -1,670. Yearly collections remained zero. The gift maintained culture and increased reserves slightly, while favor, coverage, and finances fell; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T043820.358916Z_native-order-successor_1d5ab825/`; forecast replay: `runs/tarraco/2026-12-08/20261208T043820.358916Z_native-order-successor_1d5ab825/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T044429.785655Z_native-successor-replay_1118093d/`.

D163 continued the D83 rebranch from audited D162 at tick 136,000. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_down` from the 4 legal roots. All 4 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 136,800, population fell from 1,033 to 993, culture fell from 24 to 4, prosperity remained 0, and favor held at 3. Coverage fell 965 to 954; residents with food held at 186 and fountain access at 31. Farm workers held at 20, health fell 76 to 75, food stocks fell 3,700 to 3,600, and treasury fell from -1,670 to -1,801. Yearly collections remained zero. This was a severe population and culture setback alongside continued financial decline; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T044937.589260Z_native-order-successor_505af302/`; forecast replay: `runs/tarraco/2026-12-08/20261208T044937.589260Z_native-order-successor_505af302/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T045413.044711Z_native-successor-replay_56d25419/`.

D164 continued the D83 rebranch from audited D163 at tick 136,800. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_down` from the 5 legal roots. All 5 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 137,600, population fell from 993 to 866, culture fell from 4 to 1, prosperity remained 0, and favor held at 3. Coverage fell 954 to 839; residents with food fell from 186 to 134 and fountain access from 31 to 0. Farm workers held at 20, health rose 75 to 76, food stocks fell 3,600 to 1,300, and treasury fell from -1,801 to -1,922. Yearly collections remained zero. Population, culture, service access, and reserves declined sharply; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T045926.171952Z_native-order-successor_56cc0b66/`; forecast replay: `runs/tarraco/2026-12-08/20261208T045926.171952Z_native-order-successor_56cc0b66/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T050448.507286Z_native-successor-replay_8be110e0/`.

D165 continued the D83 rebranch from audited D164 at tick 137,600. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_down` from the 5 legal roots. All 5 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 138,400, population fell from 866 to 686, culture recovered from 1 to 4, prosperity remained 0, and favor held at 3. Coverage fell 839 to 574; residents with food fell 134 to 66 and fountain access remained 0. Farm workers held at 20, health fell 76 to 74, food stocks rose 1,300 to 1,400, and treasury fell from -1,922 to -2,016. Yearly collections remained zero. Population, coverage, food access, health, and finances deteriorated further; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T050959.705645Z_native-order-successor_81938806/`; forecast replay: `runs/tarraco/2026-12-08/20261208T050959.705645Z_native-order-successor_81938806/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T051522.099009Z_native-successor-replay_d74bebb5/`.

D166 continued the D83 rebranch from audited D165 at tick 138,400. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_down` from the 6 legal roots. All 6 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 139,200, population rose 686 to 688, culture held at 4, prosperity remained 0, and favor held at 3. Coverage fell 574 to 569; residents with food rose 66 to 68 and fountain access remained 0. Farm workers held at 20, health fell 74 to 72, food stocks rose 1,400 to 1,600, and treasury fell from -2,016 to -2,103. Yearly collections remained zero. Population and food access edged upward, but coverage, health, and finances worsened; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T052029.917087Z_native-order-successor_c6c2e3a7/`; forecast replay: `runs/tarraco/2026-12-08/20261208T052029.917087Z_native-order-successor_c6c2e3a7/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T052639.389521Z_native-successor-replay_75126c69/`.

D167 continued the D83 rebranch from audited D166 at tick 139,200. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_down` from the 6 legal roots. All 6 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 140,000, population fell 688 to 666, culture held at 4, prosperity remained 0, and favor held at 3. Coverage rose 569 to 632; residents with food fell 68 to 61 and fountain access remained 0. Farm workers held at 20, health fell 72 to 70, food stocks rose 1,600 to 1,700, and treasury fell from -2,103 to -2,189. Yearly collections remained zero. Coverage and reserves improved, but population, food access, health, and finances worsened; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T053150.215457Z_native-order-successor_42ea3a5b/`; forecast replay: `runs/tarraco/2026-12-08/20261208T053150.215457Z_native-order-successor_42ea3a5b/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T053829.026058Z_native-successor-replay_98fa1e3c/`.

D168 continued the D83 rebranch from audited D167 at tick 140,000. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_down` from the 6 legal roots. All 6 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 140,800, population fell 666 to 611, culture held at 4, prosperity remained 0, and favor held at 3. Coverage fell 632 to 518; residents with food held at 61 and fountain access remained 0. Farm workers held at 20, health fell 70 to 58, food stocks rose 1,700 to 1,900, and treasury fell from -2,189 to -2,273. Yearly collections remained zero. Population, coverage, health, and finances deteriorated sharply, while stored food increased; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T054338.995848Z_native-order-successor_7043ce72/`; forecast replay: `runs/tarraco/2026-12-08/20261208T054338.995848Z_native-order-successor_7043ce72/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T054948.274634Z_native-successor-replay_3a19b766/`.

D169 continued the D83 rebranch from audited D168 at tick 140,800. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_down` from the 7 legal roots. All 7 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 141,600, population fell 611 to 586, culture held at 4, prosperity remained 0, and favor held at 3. Coverage rose 518 to 537; residents with food held at 61 and fountain access remained 0. Farm workers held at 20, health rose 58 to 60, food stocks rose 1,900 to 2,000, and treasury fell from -2,273 to -2,357. Yearly collections remained zero. Coverage, health, and reserves improved, but population and finances continued to fall; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T055459.320479Z_native-order-successor_49fe343d/`; forecast replay: `runs/tarraco/2026-12-08/20261208T055459.320479Z_native-order-successor_49fe343d/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T060155.581912Z_native-successor-replay_60e0c923/`.

D170 continued the D83 rebranch from audited D169 at tick 141,600. Its indexed PydanticAI response passed schema validation and selected `landscape_district_3` from the 7 legal roots. All 7 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 142,400, population held at 586, culture held at 4, prosperity remained 0, and favor held at 3. Coverage rose 537 to 572; residents with food rose 61 to 76 and fountain access remained 0. Farm workers held at 20, health rose 60 to 62, food stocks rose 2,000 to 2,100, and treasury fell from -2,357 to -2,492. Yearly collections remained zero. Coverage, food access, health, and reserves improved, while finances worsened; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T060708.254887Z_native-order-successor_945494f6/`; forecast replay: `runs/tarraco/2026-12-08/20261208T060708.254887Z_native-order-successor_945494f6/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T061410.998624Z_native-successor-replay_f06f22e1/`.

D171 continued the D83 rebranch from audited D170 at tick 142,400. Its indexed PydanticAI response passed schema validation and selected `landscape_district_3` from the 7 legal roots. All 7 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 143,200, population fell 586 to 571, culture rose 4 to 6, prosperity remained 0, and favor held at 3. Coverage fell 572 to 459; residents with food fell 76 to 71 and fountain access remained 0. Farm workers held at 20, health rose 62 to 64, food stocks rose 2,100 to 2,300, and treasury fell from -2,492 to -2,626. Yearly collections remained zero. Culture, health, and reserves improved slightly, while population, coverage, food access, and finances worsened; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T061926.580783Z_native-order-successor_006c5893/`; forecast replay: `runs/tarraco/2026-12-08/20261208T061926.580783Z_native-order-successor_006c5893/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T062630.755807Z_native-successor-replay_89154bde/`.

D172 continued the D83 rebranch from audited D171 at tick 143,200. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_up` from the 7 legal roots. All 7 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 144,000, population rose 571 to 593, culture held at 6, prosperity remained 0, and favor fell from 3 to 0. Coverage rose 459 to 466; residents with food rose 71 to 81 and fountain access remained 0. Farm workers held at 20, health rose 64 to 66, food stocks rose 2,300 to 2,400, and treasury fell from -2,626 to -2,711. Yearly collections remained zero. Population, service coverage, food access, health, and reserves improved, but favor and finances worsened; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T063155.638251Z_native-order-successor_5935a56d/`; forecast replay: `runs/tarraco/2026-12-08/20261208T063155.638251Z_native-order-successor_5935a56d/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T063859.916480Z_native-successor-replay_e986b7cd/`.

D173 continued the D83 rebranch from audited D172 at tick 144,000. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down` from the 8 legal roots. All 8 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 144,800, population held at 593, culture fell from 6 to 4, prosperity remained 0, and favor held at 0. Coverage rose to 593, matching population; residents with food held at 81 and fountain access remained 0. Farm workers held at 20, health fell from 66 to 64, food stocks held at 2,400, and treasury fell from -2,711 to -2,799. Yearly collections remained zero. Coverage reached population parity while culture, health, and finances worsened; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T065012.225446Z_native-order-successor_dd8b6843/`; forecast replay: `runs/tarraco/2026-12-08/20261208T065012.225446Z_native-order-successor_dd8b6843/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T070404.473471Z_native-successor-replay_07858692/`.

D174 continued the D83 rebranch from audited D173 at tick 144,800. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_up` from the 7 legal roots. All 7 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 145,600, population fell from 593 to 573, culture held at 4, prosperity remained 0, and favor held at 0. Coverage fell from 593 to 524; residents with food held at 81 and fountain access remained 0. Farm workers held at 20, health fell from 64 to 62, food stocks held at 2,400, and treasury fell from -2,799 to -2,885. Yearly collections registered 2 denarii. Health, population, coverage, and finances worsened; food access and reserves held. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T071259.866184Z_native-order-successor_1d8b7c5e/`; forecast replay: `runs/tarraco/2026-12-08/20261208T071259.866184Z_native-order-successor_1d8b7c5e/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T072530.345901Z_native-successor-replay_9026357e/`.

D175 continued the D83 rebranch from audited D174 at tick 145,600. Its indexed PydanticAI response passed schema validation and selected `landscape_district_3` from the 8 legal roots. All 8 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 146,400, population fell from 573 to 543, culture held at 4, prosperity remained 0, and favor held at 0. Coverage fell from 524 to 469; residents with food rose from 81 to 123 and fountain access remained 0. Farm workers held at 20, health fell from 62 to 60, food stocks fell from 2,400 to 2,200, and treasury fell from -2,885 to -3,010. Yearly collections rose from 2 to 4 denarii; maximum house level rose from 2 to 3. Food access and maximum housing level improved while population, coverage, health, reserves, and finances worsened. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T073005.654861Z_native-order-successor_3f5a64d3/`; forecast replay: `runs/tarraco/2026-12-08/20261208T073005.654861Z_native-order-successor_3f5a64d3/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T073757.612597Z_native-successor-replay_675c1887/`.

D176 continued the D83 rebranch from audited D175 at tick 146,400. Its indexed PydanticAI response passed schema validation and selected `send_generous_gift` from the 7 legal roots. All 7 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 147,200, population fell from 543 to 506, culture held at 4, prosperity remained 0, and favor rose from 0 to 5. Coverage fell from 469 to 377; residents with food fell from 123 to 98 and fountain access remained 0. Farm workers fell from 20 to 10, health rose from 60 to 62, food stocks fell from 2,200 to 0, and treasury fell from -3,010 to -3,093. Yearly collections rose from 4 to 5 denarii; maximum house level held at 3. Favor and health improved while population, coverage, food access, staffing, reserves, and finances worsened; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T074302.633452Z_native-order-successor_d29e9a07/`; forecast replay: `runs/tarraco/2026-12-08/20261208T074302.633452Z_native-order-successor_d29e9a07/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T074956.473202Z_native-successor-replay_f8b1cdb7/`.

D177 continued the D83 rebranch from audited D176 at tick 147,200. Its indexed PydanticAI response passed schema validation and selected `send_modest_gift` from the 6 legal roots. All 6 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 148,000, population fell from 506 to 485, culture held at 4, prosperity remained 0, and favor fell from 5 to 3. Coverage rose from 377 to 427; residents with food fell from 98 to 96 and fountain access remained 0. Farm workers held at 10, health rose from 62 to 64, food stocks remained at 0, and treasury fell from -3,093 to -3,176. Yearly collections rose from 5 to 7 denarii; maximum house level held at 3. Coverage and health improved slightly while population, favor, food access, and finances worsened; food reserves remained exhausted. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T075508.934944Z_native-order-successor_6c3a2ea9/`; forecast replay: `runs/tarraco/2026-12-08/20261208T075508.934944Z_native-order-successor_6c3a2ea9/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T080122.653593Z_native-successor-replay_f429a709/`.

D178 continued the D83 rebranch from audited D177 at tick 148,000. Its indexed PydanticAI response passed schema validation and selected `send_modest_gift` from the 6 legal roots. All 6 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 148,800, population held at 485, culture held at 4, prosperity remained 0, and favor held at 3. Coverage rose from 427 to 439; residents with food held at 96 and fountain access remained 0. Farm workers held at 10, health rose from 64 to 66, food stocks remained at 0, and treasury fell from -3,176 to -3,257. Yearly collections rose from 7 to 9 denarii; maximum house level fell from 3 to 2. Coverage and health improved slightly, while the housing ceiling and finances worsened; food reserves remained exhausted. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T080631.981773Z_native-order-successor_4fb8f9d3/`; forecast replay: `runs/tarraco/2026-12-08/20261208T080631.981773Z_native-order-successor_4fb8f9d3/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T081247.674492Z_native-successor-replay_9399c1ce/`.

D179 continued the D83 rebranch from audited D178 at tick 148,800. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_down` from the 5 legal roots. All 5 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 149,600, population fell from 485 to 457, culture rose from 4 to 6, prosperity remained 0, and favor held at 3. Coverage fell from 439 to 346; residents with food fell from 96 to 73 and fountain access remained 0. Farm workers held at 10, health rose from 66 to 68, food stocks remained at 0, and treasury fell from -3,257 to -3,338. Yearly collections rose from 9 to 11 denarii; maximum house level held at 2. Culture and health improved while population, coverage, food access, and finances worsened; food reserves remained exhausted. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T081801.657144Z_native-order-successor_3904df9a/`; forecast replay: `runs/tarraco/2026-12-08/20261208T081801.657144Z_native-order-successor_3904df9a/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T082332.602226Z_native-successor-replay_917536c2/`.

D180 continued the D83 rebranch from audited D179 at tick 149,600. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_down` from the 6 legal roots. All 6 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 150,400, population fell from 457 to 361, culture rose from 6 to 15, prosperity remained 0, and favor held at 3. Coverage fell from 346 to 234; residents with food fell from 73 to 22 and fountain access remained 0. Farm workers held at 10, health rose from 68 to 70, food stocks remained at 0, and treasury fell from -3,338 to -3,415. Yearly collections rose from 11 to 12 denarii, native cached prosperity cap fell from 6 to 5, and maximum house level fell from 2 to 1. Culture and health improved while population, service coverage, food access, housing, and finances deteriorated sharply; food reserves remain exhausted. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T082847.273442Z_native-order-successor_f76eb083/`; forecast replay: `runs/tarraco/2026-12-08/20261208T082847.273442Z_native-order-successor_f76eb083/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T083505.476557Z_native-successor-replay_43b027de/`.

D181 continued the D83 rebranch from audited D180 at tick 150,400. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_down` from the 7 legal roots. All 7 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 151,200, population held at 361, culture held at 15, prosperity remained 0, and favor held at 3. Coverage rose from 234 to 300; residents with food held at 22 and fountain access remained 0. Farm workers held at 10, health fell from 70 to 62, food stocks remained at 0, and treasury fell from -3,415 to -3,490. Yearly collections rose from 12 to 13 denarii; native cached prosperity cap held at 5 and maximum house level at 1. Coverage improved, while health and finances worsened; food reserves remain exhausted. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T084019.550776Z_native-order-successor_5543ef47/`; forecast replay: `runs/tarraco/2026-12-08/20261208T084019.550776Z_native-order-successor_5543ef47/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T084726.186963Z_native-successor-replay_2528a4d3/`.

D182 continued the D83 rebranch from audited D181 at tick 151,200. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_down` from the 7 legal roots. All 7 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 152,000, population held at 361, culture held at 15, prosperity remained 0, and favor held at 3. Coverage rose from 300 to 349; residents with food held at 22 and fountain access remained 0. Farm workers held at 10, health rose from 62 to 64, food stocks remained at 0, and treasury fell from -3,490 to -3,565. Yearly collections rose from 13 to 14 denarii; native cached prosperity cap held at 5 and maximum house level at 1. Coverage and health improved slightly while finances worsened; population, food access, and reserves did not recover. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T085220.781260Z_native-order-successor_5358fe43/`; forecast replay: `runs/tarraco/2026-12-08/20261208T085220.781260Z_native-order-successor_5358fe43/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T085929.469663Z_native-successor-replay_2f089a86/`.

D183 continued the D83 rebranch from audited D182 at tick 152,000. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_down` from the 7 legal roots. All 7 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 152,800, population held at 361, culture held at 15, prosperity remained 0, and favor held at 3. Coverage fell from 349 to 346; residents with food held at 22 and fountain access remained 0. Farm workers held at 10, health rose from 64 to 66, food stocks remained at 0, and treasury fell from -3,565 to -3,640. Yearly collections rose from 14 to 15 denarii; native cached prosperity cap held at 5 and maximum house level at 1. Health improved slightly while coverage and finances worsened; population, food access, and food reserves remained unchanged at low or depleted levels. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T090449.208265Z_native-order-successor_293285b3/`; forecast replay: `runs/tarraco/2026-12-08/20261208T090449.208265Z_native-order-successor_293285b3/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T091159.247029Z_native-successor-replay_32a4e693/`.

D184 continued the D83 rebranch from audited D183 at tick 152,800. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_down` from the 7 legal roots. All 7 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 153,600, population fell from 361 to 356, culture held at 15, prosperity remained 0, and favor fell from 3 to 0. Coverage fell from 346 to 332; residents with food held at 22 and fountain access remained 0. Farm workers held at 10, health rose from 66 to 68, food stocks remained at 0, and treasury fell from -3,640 to -3,713. Yearly collections reset to 0 denarii; native cached prosperity cap held at 5 and maximum house level at 1. Health improved slightly, while population, coverage, favor, and finances worsened; food access and reserves did not recover. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T091701.321249Z_native-order-successor_ebf1423b/`; forecast replay: `runs/tarraco/2026-12-08/20261208T091701.321249Z_native-order-successor_ebf1423b/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T092410.241121Z_native-successor-replay_239c1ec6/`.

D185 continued the D83 rebranch from audited D184 at tick 153,600. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_down` from the 7 legal roots. All 7 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 154,400, population fell from 356 to 344, culture held at 15, prosperity remained 0, and favor held at 0. Coverage fell from 332 to 197; residents with food held at 22 and fountain access remained 0. Farm workers held at 10, health rose from 68 to 70, food stocks remained at 0, and treasury fell from -3,713 to -3,787. Yearly collections reset to 0 denarii; native cached prosperity cap held at 5 and maximum house level at 1. Health improved slightly while population, coverage, and finances worsened; food access and reserves did not recover. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T092921.950266Z_native-order-successor_238c227e/`; forecast replay: `runs/tarraco/2026-12-08/20261208T092921.950266Z_native-order-successor_238c227e/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T093633.759277Z_native-successor-replay_bde1b660/`.

D186 continued the D83 rebranch from audited D185 at tick 154,400. Its indexed PydanticAI response passed schema validation and selected `landscape_district_3` from the 8 legal roots. All 8 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 155,200, population held at 344, culture held at 15, prosperity remained 0, and favor held at 0. Coverage rose from 197 to 327; residents with food held at 22 and fountain access remained 0. Farm workers held at 10, health rose from 70 to 72, food stocks remained at 0, and treasury fell from -3,787 to -3,909. Yearly collections rose from 0 to 1 denarius; native cached prosperity cap held at 5 and maximum house level at 1. Coverage and health improved while finances worsened; population, food access, housing level, and reserves did not recover. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T094159.641494Z_native-order-successor_80b21315/`; forecast replay: `runs/tarraco/2026-12-08/20261208T094159.641494Z_native-order-successor_80b21315/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T095010.324316Z_native-successor-replay_df630aed/`.

D187 continued the D83 rebranch from audited D186 at tick 155,200. Its indexed PydanticAI response passed schema validation and selected `landscape_district_3` from the 8 legal roots. All 8 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 156,000, population held at 344, culture held at 15, prosperity remained 0, and favor held at 0. Coverage rose from 327 to 344, matching population; residents with food held at 22 and fountain access remained 0. Farm workers held at 10, health rose from 72 to 74, food stocks remained at 0, and treasury fell from -3,909 to -4,032. Yearly collections rose from 1 to 2 denarii; native cached prosperity cap held at 5 and maximum house level at 1. Coverage and health improved slightly while finances worsened; food access and food reserves did not recover. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T095516.315658Z_native-order-successor_b243dacb/`; forecast replay: `runs/tarraco/2026-12-08/20261208T095516.315658Z_native-order-successor_b243dacb/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T100351.917166Z_native-successor-replay_d821a35b/`.

D188 continued the D83 rebranch from audited D187 at tick 156,000. Its indexed PydanticAI response passed schema validation and selected `landscape_district_3` from the 8 legal roots. All 8 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 156,800, population fell from 344 to 339, culture held at 15, prosperity remained 0, and favor held at 0. Coverage fell from 344 to 329; residents with food held at 22 and fountain access remained 0. Farm workers held at 10, health rose from 74 to 76, food stocks remained at 0, and treasury fell from -4,032 to -4,156. Yearly collections rose from 2 to 3 denarii; native cached prosperity cap held at 5 and maximum house level at 1. Health improved slightly while population, coverage, and finances worsened; food access and reserves did not recover. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T100827.773864Z_native-order-successor_2c13d7ad/`; forecast replay: `runs/tarraco/2026-12-08/20261208T100827.773864Z_native-order-successor_2c13d7ad/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T101719.717733Z_native-successor-replay_b6605048/`.

D189 continued the D83 rebranch from audited D188 at tick 156,800. Its indexed PydanticAI response passed schema validation and selected `adjust_tax_down` from the 8 legal roots. All 8 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 157,600, population fell from 339 to 334, culture held at 15, prosperity remained 0, and favor held at 0. Coverage fell from 329 to 194; residents with food held at 22 and fountain access remained 0. Farm workers held at 10, health rose from 76 to 78, food stocks remained at 0, and treasury fell from -4,156 to -4,233. Yearly collections reset to 0 denarii; native cached prosperity cap held at 5 and maximum house level at 1. Health improved slightly while population, coverage, and finances worsened; food access and reserves did not recover. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T102155.532723Z_native-order-successor_c1919cc8/`; forecast replay: `runs/tarraco/2026-12-08/20261208T102155.532723Z_native-order-successor_c1919cc8/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T103022.337432Z_native-successor-replay_e0ad373e/`.

D190 continued the D83 rebranch from audited D189 at tick 157,600. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_down` from the 7 legal roots. All 7 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 158,400, population fell from 334 to 327, culture held at 15, prosperity remained 0, and favor held at 0. Coverage rose from 194 to 283; residents with food held at 22 and fountain access remained 0. Farm workers held at 10, health rose from 78 to 80, food stocks remained at 0, and treasury fell from -4,233 to -4,308. Yearly collections rose from 0 to 1 denarius; native cached prosperity cap held at 5 and maximum house level at 1. Coverage and health improved while population and finances worsened; food access and reserves did not recover. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T103455.581207Z_native-order-successor_079cb927/`; forecast replay: `runs/tarraco/2026-12-08/20261208T103455.581207Z_native-order-successor_079cb927/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T104227.148310Z_native-successor-replay_a3a2ada6/`.

D191 continued the D83 rebranch from audited D190 at tick 158,400. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_down` from the 7 legal roots. All 7 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 159,200, population held at 327, culture held at 15, prosperity remained 0, and favor held at 0. Coverage rose from 283 to 322; residents with food held at 22 and fountain access remained 0. Farm workers held at 10, health rose from 80 to 82, food stocks remained at 0, and treasury fell from -4,308 to -4,383. Yearly collections rose from 1 to 2 denarii; native cached prosperity cap held at 5 and maximum house level at 1. Coverage and health improved while finances worsened; population and food access held and food reserves remain exhausted. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T104731.153127Z_native-order-successor_778959ff/`; forecast replay: `runs/tarraco/2026-12-08/20261208T104731.153127Z_native-order-successor_778959ff/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T105454.572035Z_native-successor-replay_8d437e00/`.

D192 continued the D83 rebranch from audited D191 at tick 159,200. Its indexed PydanticAI response passed schema validation and selected `landscape_district_3` from the 7 legal roots. All 7 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 160,000, population held at 327, culture held at 15, prosperity remained 0, and favor held at 0. Coverage fell from 322 to 307; residents with food held at 22 and fountain access remained 0. Farm workers held at 10, health rose from 82 to 84, food stocks remained at 0, and treasury fell from -4,383 to -4,470. Yearly collections held at 3 denarii; native cached prosperity cap held at 5 and maximum house level at 1. Health improved while coverage and finances worsened; population and food access held, with food reserves still exhausted. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T110004.072995Z_native-order-successor_8d97aa30/`; forecast replay: `runs/tarraco/2026-12-08/20261208T110004.072995Z_native-order-successor_8d97aa30/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T110726.980241Z_native-successor-replay_1397b33c/`.

D193 continued the D83 rebranch from audited D192 at tick 160,000. Its indexed PydanticAI response passed schema validation and selected `send_generous_gift` from the 6 legal roots. All 6 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 160,800, population held at 327, culture held at 15, prosperity remained 0, and favor rose from 0 to 5. Coverage rose from 307 to 315; residents with food held at 22 and fountain access remained 0. Farm workers held at 10, health rose from 84 to 86, food stocks remained at 0, and treasury fell from -4,470 to -4,546. Yearly collections held at 3 denarii; native cached prosperity cap held at 5 and maximum house level at 1. Favor, coverage, and health improved slightly while finances worsened; population, food access, and reserves did not improve. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T111240.845627Z_native-order-successor_97fea47d/`; forecast replay: `runs/tarraco/2026-12-08/20261208T111240.845627Z_native-order-successor_97fea47d/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T111920.944759Z_native-successor-replay_36c571a1/`.

D194 continued the D83 rebranch from audited D193 at tick 160,800. Its indexed PydanticAI response passed schema validation and selected `send_modest_gift` from the 5 legal roots. All 5 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 161,600, population held at 327, culture held at 15, prosperity remained 0, and favor rose from 5 to 6. Coverage fell from 315 to 187; residents with food held at 22 and fountain access remained 0. Farm workers held at 10, health rose from 86 to 88, food stocks remained at 0, and treasury fell from -4,546 to -4,623. Yearly collections held at 3 denarii; native cached prosperity cap held at 5 and maximum house level at 1. Favor and health improved slightly while service coverage fell sharply and finances worsened; food access and reserves did not recover. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T112431.462914Z_native-order-successor_ceeffdae/`; forecast replay: `runs/tarraco/2026-12-08/20261208T112431.462914Z_native-order-successor_ceeffdae/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T113021.383154Z_native-successor-replay_26fe37d5/`.

D195 continued the D83 rebranch from audited D194 at tick 161,600. Its indexed PydanticAI response passed schema validation and selected `send_modest_gift` from the 5 legal roots. All 5 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 162,400, population held at 327, culture held at 15, prosperity remained 0, and favor held at 6. Coverage rose from 187 to 283; residents with food held at 22 and fountain access remained 0. Farm workers fell from 10 to 0, health rose from 88 to 90, food stocks remained at 0, and treasury fell from -4,623 to -4,700. Yearly collections held at 3 denarii; native cached prosperity cap held at 5 and maximum house level at 1. Coverage and health improved, while staffing and finances worsened; population, food access, and reserves did not recover. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T113537.794348Z_native-order-successor_99c4f909/`; forecast replay: `runs/tarraco/2026-12-08/20261208T113537.794348Z_native-order-successor_99c4f909/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T114127.494807Z_native-successor-replay_25974114/`.

D196 continued the D83 rebranch from audited D195 at tick 162,400. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_down` from the 4 legal roots. All 4 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 163,200, population rose from 327 to 329, culture held at 15, prosperity remained 0, and favor fell from 6 to 0. Coverage rose from 283 to 329, matching population; residents with food held at 22 and fountain access remained 0. Farm workers rose from 0 to 10, health rose from 90 to 92, food stocks remained at 0, and treasury fell from -4,700 to -4,776. Yearly collections reset from 3 to 0 denarii; native cached prosperity cap held at 5 and maximum house level at 1. Coverage, staffing, population, and health improved, while favor and finances worsened; food access and reserves did not recover. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T114726.670859Z_native-order-successor_7c42f2ae/`; forecast replay: `runs/tarraco/2026-12-08/20261208T114726.670859Z_native-order-successor_7c42f2ae/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T115406.254286Z_native-successor-replay_2ffbf5dd/`.

D197 continued the D83 rebranch from audited D196 at tick 163,200. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_down` from the 5 legal roots. All 5 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 164,000, population held at 329, culture held at 15, prosperity remained 0, and favor held at 0. Coverage fell from 329 to 307; residents with food held at 22 and fountain access remained 0. Farm workers held at 10, health rose from 92 to 94, food stocks remained at 0, and treasury fell from -4,776 to -4,853. Yearly collections remained 0 denarii; native cached prosperity cap held at 5 and maximum house level at 1. Health improved, while coverage and finances worsened; population, food access, staffing, and reserves held. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T115841.638047Z_native-order-successor_1d929ab6/`; forecast replay: `runs/tarraco/2026-12-08/20261208T115841.638047Z_native-order-successor_1d929ab6/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T120748.230338Z_native-successor-replay_a1ecec14/`.

D198 continued the D83 rebranch from audited D197 at tick 164,000. Its indexed PydanticAI response passed schema validation and again selected `adjust_wages_down` from the 5 legal roots. All 5 roots passed independent 4,800-tick native forecast replay. Native delivery completed 800 ticks; native replay and independent successor audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 164,800, population held at 329, culture held at 15, prosperity remained 0, and favor held at 0. Coverage fell from 307 to 283; residents with food held at 22 and fountain access remained 0. Farm workers fell from 10 to 0, health held at 94, food stocks remained at 0, and treasury fell from -4,853 to -4,928. Yearly collections remained 0 denarii; native cached prosperity cap held at 5 and maximum house level at 1. Coverage, staffing, and finances worsened; population, health, food access, and reserves held. Repeated selection of this root does not establish selection stability or policy improvement. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T121213.554624Z_native-order-successor_ff68e1e7/`; forecast replay: `runs/tarraco/2026-12-08/20261208T121213.554624Z_native-order-successor_ff68e1e7/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T122104.250823Z_native-successor-replay_474c5a4d/`.

D199 branched from audited D198 at tick 164,800. Its indexed PydanticAI response passed schema validation and selected `adjust_wages_down` from the 5 legal roots; all 5 passed independent 4,800-tick native forecast replay. The actual native run ended after 642 of 800 planned ticks at global tick 165,442 with the terminal message `Bankruptcy - treasury too low`; native victory remained false. Native replay and independent successor audit verified the terminal trace, model evidence, resource identity, and forecast evidence. At termination, population was 322, culture 15, prosperity 0, favor 0, health 96, treasury -5,002, food stocks 0, residents with food 22, coverage 192, and farm workers 0. This bankruptcy ends the D199 branch, so the next decision rebranches from the last nonterminal audited checkpoint D198. The selected action and the combined 642-tick changes do not establish single-action causality. Run:
`runs/tarraco/2026-12-08/20261208T122515.994496Z_native-order-successor_62bdaad2/`; forecast replay: `runs/tarraco/2026-12-08/20261208T122515.994496Z_native-order-successor_62bdaad2/case-00/forecast-replay.json`; terminal native replay: `runs/tarraco/2026-12-08/20261208T123606.661120Z_native-successor-replay_361459af/`.

D200 rebranched from the same audited D198 checkpoint at tick 164,800 after the D199 bankruptcy. It again selected `adjust_wages_down` from 5 legal roots; all 5 forecasts and rollback checks passed. As in D199, native gameplay ended after 642 ticks at tick 165,442 with `Bankruptcy - treasury too low`. Native replay and independent successor audit verified terminal trace, model evidence, resource identity, and forecasts. The terminal state exactly matched D199: population 322, culture 15, prosperity 0, favor 0, health 96, treasury -5,002, food stocks 0, residents with food 22, coverage 192, and farm workers 0. This repeated deterministic outcome is not a new campaign result or evidence of policy diversity. The next probe changes the indexed presentation order and starts again from audited D198. Run:
`runs/tarraco/2026-12-08/20261208T123911.626376Z_native-order-successor_c22d515a/`; forecast replay: `runs/tarraco/2026-12-08/20261208T123911.626376Z_native-order-successor_c22d515a/case-00/forecast-replay.json`; terminal native replay: `runs/tarraco/2026-12-08/20261208T124519.698693Z_native-successor-replay_13e97438/`.

D201 rebranched from audited D198 with `rotate_decision` indexed presentation order. The schema-valid response still selected `adjust_wages_down` from 5 legal roots; all forecasts and rollback checks passed. The native run again ended after 642 ticks at tick 165,442 with bankruptcy. Native replay and independent audit verified the terminal trace, model evidence, resource identity, and forecasts. The terminal state matched D199-D200 exactly. This order perturbation did not change the selected candidate or the terminal result. Run:
`runs/tarraco/2026-12-08/20261208T125006.622876Z_native-order-successor_b7beb645/`; forecast replay: `runs/tarraco/2026-12-08/20261208T125006.622876Z_native-order-successor_b7beb645/case-00/forecast-replay.json`; terminal native replay: `runs/tarraco/2026-12-08/20261208T125617.908286Z_native-successor-replay_b0eafcac/`.

D202 rebranched from audited D198 with `rotate_half` indexed presentation order. An initial startup attempt stopped before any model call because the previous Ollama placement had not unloaded; after confirming it unloaded, the retry completed all 5 root forecasts and rollback checks. Every legal-root forecast ended bankrupt at tick 642, with no later checkpoint. The schema-valid response again selected `adjust_wages_down`, and actual native gameplay ended after 642 ticks at tick 165,442 with bankruptcy. Native replay and independent audit verified terminal trace, model evidence, resource identity, and forecasts. Thus, the full five-root menu contains no candidate forecast that survives the next 642 ticks from this source, and neither tested order rotation changed the selected root. The D83 D198 checkpoint cannot make another 800-tick delivery under this menu; progress requires revisiting the action domain or branching from an earlier state. Run:
`runs/tarraco/2026-12-08/20261208T130058.945857Z_native-order-successor_047b93ea/`; forecast replay: `runs/tarraco/2026-12-08/20261208T130058.945857Z_native-order-successor_047b93ea/case-00/forecast-replay.json`; terminal native replay: `runs/tarraco/2026-12-08/20261208T130701.970757Z_native-successor-replay_0219f947/`. Zero-call startup attempt:
`runs/tarraco/2026-12-08/20261208T125904.075676Z_native-order-successor_aedada43/`.

D203 rebranched from audited D194 at tick 161,600 with `rotate_half` indexed presentation order. All 5 legal-root forecasts and rollback checks passed. The schema-valid response selected `send_modest_gift`; native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 162,400, population was 327, culture 15, prosperity 0, favor 6, health 90, treasury -4,700, food stocks 0, food access 22, coverage 283, and farm workers 0. The state exactly matches D195, so the rotated rebranch confirms reproducibility of that one-step continuation but does not demonstrate improvement or a position effect. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T131247.175918Z_native-order-successor_8c0e4ae5/`; forecast replay: `runs/tarraco/2026-12-08/20261208T131247.175918Z_native-order-successor_8c0e4ae5/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T131846.608857Z_native-successor-replay_9cd4c762/`.

D204 continued the D203 rebranch from tick 162,400 with `rotate_half` indexed presentation order. All 4 legal-root forecasts and rollback checks passed. The schema-valid response selected `adjust_wages_down`; native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 163,200, population rose from 327 to 329, culture held at 15, prosperity remained 0, and favor fell from 6 to 0. Coverage rose from 283 to 329; residents with food held at 22 and fountain access remained 0. Farm workers rose from 0 to 10, health rose from 90 to 92, food stocks remained at 0, and treasury fell from -4,700 to -4,776. Yearly collections reset from 3 to 0 denarii; native cached prosperity cap held at 5 and maximum house level at 1. This matches the earlier D196 endpoint; the one-step changes do not establish selection stability or causality. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T132342.912410Z_native-order-successor_58d5c098/`; forecast replay: `runs/tarraco/2026-12-08/20261208T132342.912410Z_native-order-successor_58d5c098/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T132847.082105Z_native-successor-replay_c3b23dc2/`. Zero-call startup attempt:
`runs/tarraco/2026-12-08/20261208T132149.593569Z_native-order-successor_517fea9e/`.

D205 continued from audited D204 at tick 163,200 with `rotate_half` indexed presentation order. All 5 legal-root forecasts, rollback checks, native replay, and independent audit passed. The schema-valid response selected `adjust_wages_down` and completed 800 native ticks. At tick 164,000, population held at 329, culture at 15, prosperity at 0, favor at 0, health rose from 92 to 94, treasury fell from -4,776 to -4,853, food stocks remained 0, food access held at 22, coverage fell from 329 to 307, and farm workers held at 10. The endpoint matches the earlier D197 state; this repeated continuation does not establish policy improvement. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T133351.718379Z_native-order-successor_064517bc/`; forecast replay: `runs/tarraco/2026-12-08/20261208T133351.718379Z_native-order-successor_064517bc/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T133937.966694Z_native-successor-replay_878c9209/`. Zero-call startup attempt:
`runs/tarraco/2026-12-08/20261208T133211.414769Z_native-order-successor_b35c31be/`.

D206 continued from audited D205 at tick 164,000 with `rotate_half` indexed presentation order. After a zero-call startup retry for the previous Ollama placement still being loaded, all 5 legal-root forecasts and rollback checks passed. The schema-valid response selected `adjust_wages_down`; native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 164,800, population was 329, culture 15, prosperity 0, favor 0, health 94, treasury -4,928, food stocks 0, food access 22, coverage 283, and farm workers 0—the exact D198 endpoint. All 5 forecast futures terminate from the D205 base: `adjust_tax_up`, `adjust_wages_down`, `send_modest_gift`, and `wait` reach bankruptcy after 1,442 total ticks from that base (global tick 165,442); `adjust_wages_up` reaches mission loss after 2,183 total ticks (global tick 166,183). No root forecasts a surviving continuation. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T134442.448789Z_native-order-successor_a6681708/`; forecast replay: `runs/tarraco/2026-12-08/20261208T134442.448789Z_native-order-successor_a6681708/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T135026.727168Z_native-successor-replay_dfa3b9cb/`. Zero-call startup attempt:
`runs/tarraco/2026-12-08/20261208T134305.411942Z_native-order-successor_9f63f105/`.

D207 rebranched from audited D170 at tick 142,400 with `rotate_half` indexed presentation order. All 7 legal-root forecasts and rollback checks passed. The schema-valid response selected `landscape_district_3`; native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 143,200, population was 571, culture 6, prosperity 0, favor 3, health 64, treasury -2,626, food stocks 2,300, residents with food 71, coverage 459, and farm workers 20. This exactly reproduces D171; selection stability and improvement remain unestablished. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T135604.180394Z_native-order-successor_7c7acd67/`; forecast replay: `runs/tarraco/2026-12-08/20261208T135604.180394Z_native-order-successor_7c7acd67/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T140314.136162Z_native-successor-replay_25729730/`.

D208 rebranched from the same audited D170 state using `rotate_one` indexed presentation order. All 7 legal-root forecasts and rollback checks passed. The schema-valid response selected `adjust_tax_up`, whereas D207's `rotate_half` call selected `landscape_district_3`. Native delivery completed 800 ticks; native replay and independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 143,200, population was 571, culture 6, prosperity 0, favor 3, health 64, treasury -2,576, food stocks 2,300, residents with food 71, coverage 459, and farm workers 20. Compared with D207's endpoint, treasury was 50 denarii higher and yearly collections were 2 rather than 0; the other city measures listed here matched. Relative to D170, population fell by 15, coverage by 113, and food access by 5 while stocks rose by 200 and health by 4. This paired result is consistent with presentation-order sensitivity, but two calls do not establish a stable position effect or policy improvement. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T140700.454590Z_native-order-successor_b62efeaf/`; forecast replay: `runs/tarraco/2026-12-08/20261208T140700.454590Z_native-order-successor_b62efeaf/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T141509.670908Z_native-successor-replay_c9a83eb1/`.

D209 continued from audited D208 at tick 143,200 with `rotate_one` indexed presentation order. All 8 legal-root forecasts and rollback checks passed. The schema-valid response again selected `adjust_tax_up`; native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 144,000, population rose from 571 to 577, culture held at 6, prosperity at 0, and favor fell from 3 to 0. Coverage rose from 459 to 460; residents with food rose from 71 to 77, fountain access remained 0, and farm workers held at 20. Health rose from 64 to 66, food stocks from 2,300 to 2,400, and treasury fell from -2,576 to -2,658. Yearly collections reset from 2 to 0 denarii; native cached prosperity cap held at 5 and maximum house level at 2. Population, food access, stocks, health, and coverage improved modestly; finances worsened and victory remains false. The two consecutive tax-up selections and two deliveries do not establish a stable policy effect. Run:
`runs/tarraco/2026-12-08/20261208T141913.246598Z_native-order-successor_f83ddaaf/`; forecast replay: `runs/tarraco/2026-12-08/20261208T141913.246598Z_native-order-successor_f83ddaaf/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T142721.134124Z_native-successor-replay_dfe438ca/`.

D210 continued from audited D209 at tick 144,000 with `rotate_one` indexed presentation order. All 8 legal-root forecasts and rollback checks passed. The schema-valid response again selected `adjust_tax_up`; native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 144,800, population held at 577, culture fell from 6 to 4, prosperity and favor remained 0, and coverage rose from 460 to 577, matching population. Residents with food held at 77, fountain access remained 0, and farm workers held at 20. Health held at 66, food stocks at 2,400, and treasury fell from -2,658 to -2,737. Yearly collections rose from 0 to 8 denarii; native cached prosperity cap held at 5 and maximum house level at 2. Service coverage and collections improved while culture and finances worsened; food access and stocks did not change. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T143116.527027Z_native-order-successor_135f06e5/`; forecast replay: `runs/tarraco/2026-12-08/20261208T143116.527027Z_native-order-successor_135f06e5/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T143906.421652Z_native-successor-replay_2a18b685/`.

D211 continued from audited D210 at tick 144,800 with `rotate_one` indexed presentation order. All 8 legal-root forecasts and rollback checks passed. The schema-valid response again selected `adjust_tax_up`; native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 145,600, population fell from 577 to 557, culture rose from 4 to 6, prosperity and favor remained 0, and coverage fell from 577 to 508. Residents with food held at 77, fountain access remained 0, and farm workers held at 20. Health fell from 66 to 64, food stocks held at 2,400, treasury fell from -2,737 to -2,815, and yearly collections rose from 8 to 18 denarii. Native cached prosperity cap held at 5 and maximum house level at 2. Collections rose while population, coverage, health, and finances declined; food access and stocks did not change. Native victory remains false. Three consecutive selections do not establish a stable policy effect. Run:
`runs/tarraco/2026-12-08/20261208T144342.345562Z_native-order-successor_99f8131d/`; forecast replay: `runs/tarraco/2026-12-08/20261208T144342.345562Z_native-order-successor_99f8131d/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T145137.335588Z_native-successor-replay_cddd1b91/`. Zero-call startup attempt:
`runs/tarraco/2026-12-08/20261208T144237.183027Z_native-order-successor_441b259e/`.


D212 continued from audited D211 at tick 145,600 with `rotate_one` indexed presentation order. The first launch stopped before a model call because the prior Ollama placement had not unloaded; retrying after unload completed normally. All 8 legal-root forecasts and rollback checks passed. The schema-valid response again selected `adjust_tax_up`; native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 146,400, population fell from 557 to 552, culture rose from 6 to 6 (held), prosperity and favor remained 0, and coverage fell from 508 to 478. Residents with food held at 77, fountain access remained 0, and farm workers held at 20. Health fell from 64 to 62, food stocks held at 2,400, treasury fell from -2,815 to -2,891, and yearly collections rose from 18 to 30 denarii. Native cached prosperity cap held at 5 and maximum house level at 2. Collections rose while population, coverage, health, and finances declined; food access and stocks did not change. Native victory remains false. Five consecutive tax-up selections do not establish a stable policy effect. Run:
`runs/tarraco/2026-12-08/20261208T145625.152177Z_native-order-successor_99ca92ff/`; forecast replay: `runs/tarraco/2026-12-08/20261208T145625.152177Z_native-order-successor_99ca92ff/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T150427.374832Z_native-successor-replay_51d0fcc3/`. Zero-call startup attempt: `runs/tarraco/2026-12-08/20261208T145516.903441Z_native-order-successor_d953d63a/`.


D213 continued from audited D212 at tick 146,400 with `rotate_one` indexed presentation order. All 8 legal-root forecasts and rollback checks passed. The schema-valid response again selected `adjust_tax_up`; native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 147,200, population held at 552, culture held at 6, prosperity and favor remained 0, and coverage fell from 478 to 423. Residents with food fell from 77 to 59, fountain access remained 0, and farm workers fell from 20 to 10. Health rose from 62 to 64, food stocks fell from 2,400 to 900, treasury fell from -2,891 to -2,965, and yearly collections rose from 30 to 42 denarii. Native cached prosperity cap held at 5 and maximum house level at 1. Health improved, while coverage, food access, food stocks, staffing, and finances worsened. Native victory remains false. Six consecutive tax-up selections do not establish a stable policy effect. Run:
`runs/tarraco/2026-12-08/20261208T150838.329325Z_native-order-successor_ac90e494/`; forecast replay: `runs/tarraco/2026-12-08/20261208T150838.329325Z_native-order-successor_ac90e494/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T151621.057423Z_native-successor-replay_cdd146d8/`.


D214 continued from audited D213 at tick 147,200 with `rotate_one` indexed presentation order. Its first launch stopped at the zero-call model-placement guard while the previous Ollama model was still loaded. After that placement expired, the same source and decision ID were retried successfully. All 8 legal-root forecasts and rollback checks passed. The schema-valid response again selected `adjust_tax_up`; native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 148,000, population fell from 552 to 546, culture held at 6, prosperity and favor remained 0, and coverage rose from 423 to 498. Residents with food fell from 59 to 57, fountain access remained 0, and farm workers held at 10. Health rose from 64 to 65, food stocks rose from 900 to 1,000, treasury fell from -2,965 to -3,035, and yearly collections rose from 42 to 59 denarii. Native cached prosperity cap held at 5 and maximum house level at 1. Coverage and collections improved while population, food access, and finances worsened. Native victory remains false. Seven consecutive tax-up selections do not establish a stable policy effect. Run:
`runs/tarraco/2026-12-08/20261208T152050.806166Z_native-order-successor_98566b11/`; forecast replay: `runs/tarraco/2026-12-08/20261208T152050.806166Z_native-order-successor_98566b11/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T152842.756106Z_native-successor-replay_b5ae735f/`. Zero-call startup attempt: `runs/tarraco/2026-12-08/20261208T151904.810661Z_native-order-successor_a351e112/`.


D215 continued from audited D214 at tick 148,000 with `rotate_one` indexed presentation order. Its first launch stopped at the zero-call model-placement guard while the previous Ollama model was still loaded; after that placement expired, the same source and decision ID were retried. All 8 legal-root forecasts and rollback checks passed. The schema-valid response selected `wait`, ending the seven-step run of `adjust_tax_up` selections. Native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 148,800, population held at 546, culture held at 6, prosperity and favor remained 0, and coverage rose from 498 to 546, matching population. Residents with food held at 57, fountain access remained 0, and farm workers held at 10. Health held at 65, food stocks rose from 1,000 to 1,100, treasury fell from -3,035 to -3,103, and yearly collections rose from 59 to 78 denarii. Native cached prosperity cap held at 5 and maximum house level at 1. Coverage, stocks, and collections improved while finances worsened; native victory remains false. The action selection and combined delivery do not establish causality. Run:
`runs/tarraco/2026-12-08/20261208T153346.436233Z_native-order-successor_681e38d1/`; forecast replay: `runs/tarraco/2026-12-08/20261208T153346.436233Z_native-order-successor_681e38d1/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T154138.524505Z_native-successor-replay_44008221/`. Zero-call startup attempt: `runs/tarraco/2026-12-08/20261208T153108.096986Z_native-order-successor_828a369f/`.


D216 continued from audited D215 at tick 148,800 with `rotate_one` indexed presentation order. Its first launch stopped at the zero-call model-placement guard while the previous Ollama model was still loaded; after that placement expired, the same source and decision ID were retried. All 8 legal-root forecasts and rollback checks passed. The schema-valid response again selected `wait`. Native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 149,600, population held at 546, culture held at 6, prosperity and favor remained 0, and coverage fell from 546 to 497. Residents with food held at 57, fountain access remained 0, and farm workers held at 10. Health held at 65, food stocks rose from 1,100 to 1,200, treasury fell from -3,103 to -3,173, and yearly collections rose from 78 to 96 denarii. Native cached prosperity cap held at 5 and maximum house level at 1. Stocks and collections improved while coverage and finances worsened; native victory remains false. Consecutive `wait` selections and these combined delivery changes do not establish causality. Run:
`runs/tarraco/2026-12-08/20261208T154636.916801Z_native-order-successor_95f9781c/`; forecast replay: `runs/tarraco/2026-12-08/20261208T154636.916801Z_native-order-successor_95f9781c/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T155443.192788Z_native-successor-replay_ed80bddf/`. Zero-call startup attempt: `runs/tarraco/2026-12-08/20261208T154404.458798Z_native-order-successor_0243db53/`.


D217 continued from audited D216 at tick 149,600 with `rotate_one` indexed presentation order. Its first launch stopped at the zero-call model-placement guard while the previous Ollama model was still loaded; after that placement expired, the same source and decision ID were retried. All 8 legal-root forecasts and rollback checks passed. The schema-valid response selected `send_modest_gift`. Native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 150,400, population fell from 546 to 541, culture held at 6, prosperity remained 0, favor rose from 0 to 3, and coverage fell from 497 to 414. Residents with food held at 57, fountain access remained 0, and farm workers held at 10. Health fell from 65 to 64, food stocks rose from 1,200 to 1,300, treasury fell from -3,173 to -3,246, and yearly collections rose from 96 to 111 denarii. Native cached prosperity cap held at 5 and maximum house level at 1. Favor, stocks, and collections improved while population, coverage, health, and finances worsened. Native victory remains false; the selected action and combined 800-tick changes do not establish causality. Run:
`runs/tarraco/2026-12-08/20261208T155929.687946Z_native-order-successor_e282db2d/`; forecast replay: `runs/tarraco/2026-12-08/20261208T155929.687946Z_native-order-successor_e282db2d/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T160728.693609Z_native-successor-replay_ce9b09ca/`. Zero-call startup attempt: `runs/tarraco/2026-12-08/20261208T155708.392028Z_native-order-successor_dd9eba40/`.


D218 continued from audited D217 at tick 150,400 with `rotate_one` indexed presentation order. All 8 legal-root forecasts and rollback checks passed. The schema-valid response again selected `send_modest_gift`. Native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 151,200, population held at 541, culture held at 6, prosperity remained 0, favor rose from 3 to 4, and coverage rose from 414 to 444. Residents with food held at 57, fountain access remained 0, and farm workers held at 10. Health held at 64, food stocks rose from 1,300 to 1,400, treasury fell from -3,246 to -3,321, and yearly collections rose from 111 to 125 denarii. Native cached prosperity cap held at 5 and maximum house level at 1. Favor, coverage, stocks, and collections improved while finances worsened; native victory remains false. Consecutive gift selections and combined delivery changes do not establish causality. Run:
`runs/tarraco/2026-12-08/20261208T161140.816214Z_native-order-successor_a5fab1ac/`; forecast replay: `runs/tarraco/2026-12-08/20261208T161140.816214Z_native-order-successor_a5fab1ac/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T161946.755597Z_native-successor-replay_1512f246/`.


D219 continued from audited D218 at tick 151,200 with `rotate_one` indexed presentation order. Its first launch stopped at the zero-call model-placement guard while the previous Ollama model was still loaded; after that placement expired, the same source and decision ID were retried. All 8 legal-root forecasts and rollback checks passed. The schema-valid response again selected `send_modest_gift`. Native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 152,000, population held at 541, culture held at 6, prosperity remained 0, favor held at 4, and coverage rose from 444 to 493. Residents with food held at 57, fountain access remained 0, and farm workers held at 10. Health held at 64, food stocks rose from 1,400 to 1,500, treasury fell from -3,321 to -3,393, and yearly collections rose from 125 to 142 denarii. Native cached prosperity cap held at 5 and maximum house level at 1. Coverage, stocks, and collections improved while treasury worsened; native victory remains false. Consecutive gift choices and combined delivery changes do not establish causality. Run:
`runs/tarraco/2026-12-08/20261208T162445.203122Z_native-order-successor_e9531e08/`; forecast replay: `runs/tarraco/2026-12-08/20261208T162445.203122Z_native-order-successor_e9531e08/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T163244.454153Z_native-successor-replay_3f19a54b/`. Zero-call startup attempt: `runs/tarraco/2026-12-08/20261208T162212.698367Z_native-order-successor_465261cb/`.


D220 continued from audited D219 at tick 152,000 with `rotate_one` indexed presentation order. Its first launch stopped at the zero-call model-placement guard while the previous Ollama model was still loaded; after that placement expired, the same source and decision ID were retried. All 8 legal-root forecasts and rollback checks passed. The schema-valid response again selected `send_modest_gift`. Native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 152,800, population held at 541, culture held at 6, prosperity remained 0, favor held at 4, and coverage rose from 493 to 531. Residents with food held at 57, fountain access remained 0, and farm workers held at 10. Health held at 64, food stocks rose from 1,500 to 1,600, treasury fell from -3,393 to -3,465, and yearly collections rose from 142 to 160 denarii. Native cached prosperity cap held at 5 and maximum house level at 1. Coverage, stocks, and collections improved while treasury worsened; native victory remains false. Repeated gift selections and combined delivery changes do not establish causality. Run:
`runs/tarraco/2026-12-08/20261208T163748.562351Z_native-order-successor_c5d543d4/`; forecast replay: `runs/tarraco/2026-12-08/20261208T163748.562351Z_native-order-successor_c5d543d4/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T164602.338749Z_native-successor-replay_f22904bc/`. Zero-call startup attempt: `runs/tarraco/2026-12-08/20261208T163512.158902Z_native-order-successor_14edd885/`.


D221 continued from audited D220 at tick 152,800 with `rotate_one` indexed presentation order. Its first launch stopped at the zero-call model-placement guard while the previous Ollama model was still loaded; after that placement expired, the same source and decision ID were retried. Seven legal-root forecasts and rollback checks passed. The schema-valid response selected `send_modest_gift`. Native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 153,600, population held at 541, culture held at 6, prosperity remained 0, favor fell from 4 to 0, and coverage fell from 531 to 517. Residents with food held at 57, fountain access remained 0, and farm workers held at 10. Health held at 64, food stocks fell from 1,600 to 100, treasury fell from -3,465 to -3,538, and yearly collections reset from 160 to 0 denarii. Native cached prosperity cap held at 5 and maximum house level at 1. The large stock and favor losses, collection reset, and coverage decline show continued deterioration in this branch; the selected action and combined delivery do not establish causality. Native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T165057.013352Z_native-order-successor_3e372cb6/`; forecast replay: `runs/tarraco/2026-12-08/20261208T165057.013352Z_native-order-successor_3e372cb6/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T165814.392243Z_native-successor-replay_42af9580/`. Zero-call startup attempt: `runs/tarraco/2026-12-08/20261208T164830.790041Z_native-order-successor_18821f37/`.


D222 continued from audited D221 at tick 153,600 with `rotate_one` indexed presentation order. Its first launch stopped at the zero-call model-placement guard while the previous Ollama model was still loaded; after that placement expired, the same source and decision ID were retried. Seven legal-root forecasts and rollback checks passed. The schema-valid response selected `send_modest_gift`. Native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 154,400, population fell from 541 to 536, culture held at 6, prosperity remained 0, favor held at 0, and coverage fell from 517 to 372. Residents with food held at 57, fountain access remained 0, and farm workers held at 10. Health held at 64, food stocks rose from 100 to 200, treasury fell from -3,538 to -3,616, and yearly collections rose from 0 to 13 denarii. Native cached prosperity cap held at 5 and maximum house level at 1. The stocks increased from the critically low D221 level, while coverage and finances continued deteriorating; native victory remains false. The action choice and combined delivery do not establish causality. Run:
`runs/tarraco/2026-12-08/20261208T170316.094338Z_native-order-successor_115cc60b/`; forecast replay: `runs/tarraco/2026-12-08/20261208T170316.094338Z_native-order-successor_115cc60b/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T171030.586955Z_native-successor-replay_4a6c54a2/`. Zero-call startup attempt: `runs/tarraco/2026-12-08/20261208T170040.348553Z_native-order-successor_a4a175fd/`.


D223 continued from audited D222 at tick 154,400 with `rotate_one` indexed presentation order. Its first launch stopped at the zero-call model-placement guard while the previous Ollama model was still loaded; after that placement expired, the same source and decision ID were retried. Six legal-root forecasts and rollback checks passed. The schema-valid response selected `landscape_district_3`. Native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 155,200, population fell from 536 to 526, culture held at 6, prosperity and favor remained 0, and coverage rose from 372 to 456. Residents with food held at 57, fountain access remained 0, and farm workers held at 10. Health fell from 64 to 63, food stocks rose from 200 to 300, treasury fell from -3,616 to -3,740, and yearly collections rose from 13 to 29 denarii. Native cached prosperity cap held at 5 and maximum house level at 1. Coverage and stocks rebounded, but population, health, and treasury worsened. Native victory remains false; the action and combined delivery do not establish causality. Run:
`runs/tarraco/2026-12-08/20261208T171535.952906Z_native-order-successor_4fe8fafb/`; forecast replay: `runs/tarraco/2026-12-08/20261208T171535.952906Z_native-order-successor_4fe8fafb/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T172206.191645Z_native-successor-replay_8a96cc91/`. Zero-call startup attempt: `runs/tarraco/2026-12-08/20261208T171256.999112Z_native-order-successor_8e862cb0/`.


D224 continued from audited D223 at tick 155,200 with `rotate_one` indexed presentation order. Its first launch stopped at the zero-call model-placement guard while the previous Ollama model was still loaded; after that placement expired, the same source and decision ID were retried. Six legal-root forecasts and rollback checks passed. The schema-valid response selected `send_modest_gift`. Native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 156,000, population fell from 526 to 411, culture rose from 6 to 10, prosperity remained 0, favor held at 0, and coverage fell from 456 to 342. Residents with food fell from 57 to 27, fountain access remained 0, and farm workers held at 10. Health rose from 63 to 65, food stocks fell from 300 to 0, treasury fell from -3,740 to -3,814, and yearly collections rose from 29 to 41 denarii. Native cached prosperity cap held at 5 and maximum house level at 1. The large one-step population, coverage, and food-access losses with empty stocks put the branch near terminal failure; native victory remains false. The selected action and combined changes do not establish causality. Run:
`runs/tarraco/2026-12-08/20261208T172707.550898Z_native-order-successor_7f7ea9fd/`; forecast replay: `runs/tarraco/2026-12-08/20261208T172707.550898Z_native-order-successor_7f7ea9fd/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T173337.326674Z_native-successor-replay_ee517079/`. Zero-call startup attempt: `runs/tarraco/2026-12-08/20261208T172428.975347Z_native-order-successor_68a40942/`.


D225 continued from audited D224 at tick 156,000 with `rotate_one` indexed presentation order. Its first launch stopped at the zero-call model-placement guard while the previous Ollama model was still loaded; after that placement expired, the same source and decision ID were retried. Five legal-root forecasts and rollback checks passed. The schema-valid response selected `wait`. Native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 156,800, population fell from 411 to 361, culture rose from 10 to 15, prosperity and favor remained 0, and coverage fell from 342 to 332. Residents with food held at 27, fountain access remained 0, and farm workers held at 10. Health rose from 65 to 67, food stocks remained at 0, treasury fell from -3,814 to -3,889, and yearly collections rose from 41 to 52 denarii. Native cached prosperity cap held at 5 and maximum house level at 1. The city continued losing population with empty stocks but did not yet reach a terminal state; native victory remains false. The selected wait and combined delivery do not establish causality. Run:
`runs/tarraco/2026-12-08/20261208T173841.518519Z_native-order-successor_5eb1ec14/`; forecast replay: `runs/tarraco/2026-12-08/20261208T173841.518519Z_native-order-successor_5eb1ec14/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T174426.644706Z_native-successor-replay_444dae23/`. Zero-call startup attempt: `runs/tarraco/2026-12-08/20261208T173602.064917Z_native-order-successor_793aab62/`.


D226 continued from audited D225 at tick 156,800 with `rotate_one` indexed presentation order. Its first launch stopped at the zero-call model-placement guard while the previous Ollama model was still loaded; after that placement expired, the same source and decision ID were retried. Six legal-root forecasts and rollback checks passed. The schema-valid response selected `wait`. Native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 157,600, population held at 361, culture held at 15, prosperity and favor remained 0, and coverage fell from 332 to 202. Residents with food held at 27, fountain access remained 0, and farm workers held at 10. Health rose from 67 to 69, food stocks remained at 0, treasury fell from -3,889 to -3,966, and yearly collections rose from 52 to 61 denarii. Native cached prosperity cap held at 5 and maximum house level at 1. Despite stable population and improved health, service coverage and finances worsened; the city remains nonterminal and has no win. The selected wait and combined changes do not establish causality. Run:
`runs/tarraco/2026-12-08/20261208T174924.072273Z_native-order-successor_c7790b49/`; forecast replay: `runs/tarraco/2026-12-08/20261208T174924.072273Z_native-order-successor_c7790b49/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T175558.518603Z_native-successor-replay_b50f7ae6/`. Zero-call startup attempt: `runs/tarraco/2026-12-08/20261208T174645.106940Z_native-order-successor_6a5937ff/`.


D227 continued from audited D226 at tick 157,600 with `rotate_one` indexed presentation order. Its first launch stopped at the zero-call model-placement guard while the previous Ollama model was still loaded; after that placement expired, the same source and decision ID were retried. Seven legal-root forecasts and rollback checks passed. The schema-valid response selected `landscape_district_3`. Native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 158,400, population held at 361, culture held at 15, prosperity and favor remained 0, and coverage rose from 202 to 332. Residents with food held at 27, fountain access remained 0, and farm workers held at 10. Health rose from 69 to 71, food stocks remained at 0, treasury fell from -3,966 to -4,092, and yearly collections rose from 61 to 70 denarii. Native cached prosperity cap held at 5 and maximum house level at 1. Coverage rebounded to the D225 level, but population and food access stayed depressed and treasury declined; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T180100.662343Z_native-order-successor_974100bb/`; forecast replay: `runs/tarraco/2026-12-08/20261208T180100.662343Z_native-order-successor_974100bb/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T180826.527176Z_native-successor-replay_e46f8c09/`. Zero-call startup attempt: `runs/tarraco/2026-12-08/20261208T175823.750262Z_native-order-successor_e3666da4/`.


D228 continued from audited D227 at tick 158,400 with `rotate_one` indexed presentation order. Its first launch stopped at the zero-call model-placement guard while the previous Ollama model was still loaded; after that placement expired, the same source and decision ID were retried. Seven legal-root forecasts and rollback checks passed. The schema-valid response selected `landscape_district_3`. Native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 159,200, population fell from 361 to 354, culture held at 15, prosperity and favor remained 0, and coverage rose from 332 to 342. Residents with food held at 27, fountain access remained 0, and farm workers held at 10. Health fell from 71 to 63, food stocks remained at 0, treasury fell from -4,092 to -4,217, and yearly collections rose from 70 to 81 denarii. Native cached prosperity cap held at 5 and maximum house level at 1. Coverage improved slightly while population, health, and finances worsened; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T181331.082930Z_native-order-successor_84b31a38/`; forecast replay: `runs/tarraco/2026-12-08/20261208T181331.082930Z_native-order-successor_84b31a38/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T182122.133576Z_native-successor-replay_180b76a6/`. Zero-call startup attempt: `runs/tarraco/2026-12-08/20261208T181104.536775Z_native-order-successor_9efd585f/`.


D229 continued from audited D228 at tick 159,200 with `rotate_one` indexed presentation order. Its first launch stopped at the zero-call model-placement guard while the previous Ollama model was still loaded; after that placement expired, the same source and decision ID were retried. Seven legal-root forecasts and rollback checks passed. The schema-valid response selected `landscape_district_3`. Native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 160,000, population fell from 354 to 344, culture held at 15, prosperity and favor remained 0, and coverage fell from 342 to 334. Residents with food fell from 27 to 22, fountain access remained 0, and farm workers held at 10. Health rose from 63 to 65, food stocks remained at 0, treasury fell from -4,217 to -4,343, and yearly collections rose from 81 to 92 denarii. Native cached prosperity cap held at 5 and maximum house level at 1. Health improved slightly, but population, food access, and finances worsened; native victory remains false and no terminal state was reached. Run:
`runs/tarraco/2026-12-08/20261208T182622.713891Z_native-order-successor_5e003f67/`; forecast replay: `runs/tarraco/2026-12-08/20261208T182622.713891Z_native-order-successor_5e003f67/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T183525.197483Z_native-successor-replay_d1498201/`. Zero-call startup attempt: `runs/tarraco/2026-12-08/20261208T182353.575586Z_native-order-successor_5befefb8/`.


D230 continued from audited D229 at tick 160,000 with `rotate_one` indexed presentation order. Its first launch stopped at the zero-call model-placement guard while the previous Ollama model was still loaded; after that placement expired, the same source and decision ID were retried. Seven legal-root forecasts and rollback checks passed. The schema-valid response selected `landscape_district_3`. Native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 160,800, population held at 344, culture held at 15, prosperity and favor remained 0, and coverage held at 332. Residents with food held at 22, fountain access remained 0, and farm workers held at 10. Health rose from 65 to 67, food stocks remained at 0, treasury fell from -4,343 to -4,469, and yearly collections rose from 92 to 104 denarii. Native cached prosperity cap held at 5 and maximum house level at 1. Health improved and population/coverage stabilized for one step, but finances worsened and food stocks remained empty; native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T184014.711294Z_native-order-successor_9e51d17f/`; forecast replay: `runs/tarraco/2026-12-08/20261208T184014.711294Z_native-order-successor_9e51d17f/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T184855.265366Z_native-successor-replay_c5e85460/`. Zero-call startup attempt: `runs/tarraco/2026-12-08/20261208T183827.558154Z_native-order-successor_8199356e/`.


D231 continued from audited D230 at tick 160,800 with `rotate_one` indexed presentation order. Its first launch stopped at the zero-call model-placement guard while the previous Ollama model was still loaded; after that placement expired, the same source and decision ID were retried. Seven legal-root forecasts and rollback checks passed. The schema-valid response selected `adjust_tax_up`. Native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 161,600, population held at 344, culture held at 15, prosperity and favor remained 0, and coverage fell from 332 to 209. Residents with food held at 22, fountain access remained 0, and farm workers held at 10. Health rose from 67 to 69, food stocks remained at 0, treasury fell from -4,469 to -4,552, and yearly collections rose from 104 to 112 denarii. Native cached prosperity cap held at 5 and maximum house level at 1. Health improved, while coverage and finances worsened; native victory remains false and the city is still nonterminal. Run:
`runs/tarraco/2026-12-08/20261208T185337.574136Z_native-order-successor_f66624f0/`; forecast replay: `runs/tarraco/2026-12-08/20261208T185337.574136Z_native-order-successor_f66624f0/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T190158.278873Z_native-successor-replay_27637fe9/`. Zero-call startup attempt: `runs/tarraco/2026-12-08/20261208T185134.602921Z_native-order-successor_89952c2e/`.


D232 continued from audited D231 at tick 161,600 with `rotate_one` indexed presentation order. Its first launch stopped at the zero-call model-placement guard while the previous Ollama model was still loaded; after that placement expired, the same source and decision ID were retried. Eight legal-root forecasts and rollback checks passed, one more root than D231. The schema-valid response selected `adjust_tax_up`. Native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 162,400, population held at 344, culture held at 15, prosperity and favor remained 0, and coverage rose from 209 to 337. Residents with food held at 22, fountain access remained 0, and farm workers held at 10. Health rose from 69 to 71, food stocks remained at 0, treasury fell from -4,552 to -4,629, and yearly collections rose from 112 to 127 denarii. Native cached prosperity cap held at 5 and maximum house level at 1. The legal menu expanded and coverage/health improved, but food access and stocks remained poor, finances worsened, and native victory remains false. Run:
`runs/tarraco/2026-12-08/20261208T190645.956416Z_native-order-successor_7758c200/`; forecast replay: `runs/tarraco/2026-12-08/20261208T190645.956416Z_native-order-successor_7758c200/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T191527.088972Z_native-successor-replay_52d93686/`. Zero-call startup attempt: `runs/tarraco/2026-12-08/20261208T190440.262501Z_native-order-successor_e3d9028b/`.


D233 continued from audited D232 at tick 162,400 with `rotate_one` indexed presentation order. Its first launch stopped at the zero-call model-placement guard while the previous Ollama model was still loaded; after that placement expired, the same source and decision ID were retried. Eight legal-root forecasts and rollback checks passed. The schema-valid response selected `adjust_tax_up`. Native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 163,200, population held at 344, culture held at 15, prosperity and favor remained 0, and coverage held at 337 after the forecast rebranch. Residents with food held at 22, fountain access remained 0, and farm workers held at 10. Health rose from 71 to 73, food stocks remained at 0, treasury fell from -4,629 to -4,705, and yearly collections reset from 127 to 0 denarii. Native cached prosperity cap held at 5 and maximum house level at 1. Health improved, but the empty-stock, low-food-access, negative-treasury state remains unresolved; native victory remains false and no terminal state has occurred. Run:
`runs/tarraco/2026-12-08/20261208T192028.516225Z_native-order-successor_85e9fc31/`; forecast replay: `runs/tarraco/2026-12-08/20261208T192028.516225Z_native-order-successor_85e9fc31/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T193138.808917Z_native-successor-replay_be113032/`. Zero-call startup attempt: `runs/tarraco/2026-12-08/20261208T191825.644558Z_native-order-successor_fb02b91f/`.


D234 continued from audited D233 at tick 163,200 with `rotate_one` indexed presentation order. Its first launch stopped at the zero-call model-placement guard while the previous Ollama model was still loaded; after that placement expired, the same source and decision ID were retried. Eight legal-root forecasts and rollback checks passed. The schema-valid response selected `adjust_tax_up`. Native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 164,000, population fell from 344 to 327, culture held at 15, prosperity and favor remained 0, and coverage fell from 337 to 317. Residents with food held at 22, fountain access remained 0, and farm workers held at 10. Health rose from 73 to 75, food stocks remained at 0, treasury fell from -4,705 to -4,781, and yearly collections rose from 0 to 17 denarii. Native cached prosperity cap held at 5 and maximum house level at 1. Health improved, but population, coverage, and treasury worsened; native victory remains false and no terminal state occurred. The state is nearing the D198 terminal failure range. Run:
`runs/tarraco/2026-12-08/20261208T193628.020682Z_native-order-successor_ab98d073/`; forecast replay: `runs/tarraco/2026-12-08/20261208T193628.020682Z_native-order-successor_ab98d073/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T194537.215941Z_native-successor-replay_98502808/`. Zero-call startup attempt: `runs/tarraco/2026-12-08/20261208T193425.642400Z_native-order-successor_9086b58f/`.


D235 continued from audited D234 at tick 164,000 with `rotate_one` indexed presentation order. Its first launch stopped at the zero-call model-placement guard while the previous Ollama model was still loaded; after that placement expired, the same source and decision ID were retried. Eight legal-root forecasts and rollback checks passed. The schema-valid response selected `adjust_tax_up`. Native delivery completed 800 ticks, and native replay plus independent audit verified model evidence, trace, endpoint, diagnostics, maps, and resource identity. At tick 164,800, population fell from 327 to 300, culture held at 15, prosperity and favor remained 0, and coverage fell from 317 to 167. Residents with food held at 22, fountain access remained 0, and farm workers fell from 10 to 0. Health rose from 75 to 77, food stocks remained at 0, treasury fell from -4,781 to -4,860, and yearly collections rose from 17 to 29 denarii. Native cached prosperity cap held at 5 and maximum house level at 1. The collapse in farm staffing, population, and coverage leaves this branch about 70 denarii from the D198 bankruptcy threshold; native victory remains false and the run has not yet terminated. Run:
`runs/tarraco/2026-12-08/20261208T195023.273567Z_native-order-successor_81d35977/`; forecast replay: `runs/tarraco/2026-12-08/20261208T195023.273567Z_native-order-successor_81d35977/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T195845.848611Z_native-successor-replay_3c66bf5e/`. Zero-call startup attempt: `runs/tarraco/2026-12-08/20261208T194809.782122Z_native-order-successor_4d3303cd/`.


D236 continued from audited D235 at tick 164,800 with `rotate_one` indexed presentation order. Its first launch stopped at the zero-call model-placement guard while the previous Ollama model was still loaded; the retry passed the model call and returned schema-valid candidate index 5 (`adjust_tax_up`). All eight legal-root forecasts and rollback checks passed; every root forecast the same defeat after 333 ticks. Native delivery ended early with `Defeat - scenario lost` at tick 165,133, 333 ticks into the planned 800-tick interval, so the successor wrapper marked the run as an error instead of a completed decision. Native replay verified the actual trace, endpoint, six diagnostics, and saved maps. At defeat, population was 260, culture 15, favor 0, health 77, treasury -4,860, food stocks 0, food access 22, and coverage 152; no native win occurred. All eight candidate branches reached the same terminal tick, so this result does not isolate a root-specific cause. This terminal endpoint cannot continue, so the next useful experiment should branch from the last audited nonterminal checkpoint D234 rather than invent a post-defeat action. Run: `runs/tarraco/2026-12-08/20261208T200347.140684Z_native-order-successor_5a8628e0/`; forecast replay: `runs/tarraco/2026-12-08/20261208T200347.140684Z_native-order-successor_5a8628e0/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-08/20261208T201223.865683Z_native-successor-replay_26543f29/`. Zero-call startup attempt: `runs/tarraco/2026-12-08/20261208T200128.786806Z_native-order-successor_9dd775e4/`.


D237 first stopped before a model call because Ollama was unavailable. Retrying the same decision ID from audited D234 at tick 164,000 after the service responded passed all eight root forecasts, schema validation, native delivery, replay, and independent audit. The model selected `adjust_tax_up`; all eight forecasts from that state predicted defeat after 1,133 ticks. Native delivery completed 800 ticks and exactly reproduced D235’s trace and tick-164,800 endpoint, confirming the late branch’s reproducibility but not its viability. Run: `runs/tarraco/2026-12-24/20261224T155847.264646Z_native-order-successor_f49b0cb8/`; forecast replay: `runs/tarraco/2026-12-24/20261224T155847.264646Z_native-order-successor_f49b0cb8/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-24/20261224T160720.113919Z_native-successor-replay_de919a88/`. Initial no-call attempt: `runs/tarraco/2026-12-24/20261224T155259.082167Z_native-order-successor_17336189/`.


D238 rebranched from audited D230’s tick-160,800 endpoint using `rotate_half`. All seven roots forecast defeat at the same global tick, 165,133. The schema-valid response selected `landscape_district_3`; native delivery completed 800 ticks and reached tick 161,600 with population 344, culture 15, favor 0, health 69, treasury -4,601, stocks 0, food access 22, and coverage 209. Native replay and independent audit verified the trace, endpoint, diagnostics, maps, model evidence, and resource identity. D231 selected `adjust_tax_up` from the same source under `rotate_one`; the different roots changed treasury but neither forecast a later terminal date. Run: `runs/tarraco/2026-12-24/20261224T161750.068564Z_native-order-successor_e33245c7/`; forecast replay: `runs/tarraco/2026-12-24/20261224T161750.068564Z_native-order-successor_e33245c7/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-24/20261224T162529.421367Z_native-successor-replay_7ec1ccc6/`.


D240 rebranched from audited D170 at tick 142,400 with `rotate_decision` and indexed output. All seven forecasts completed 4,800 ticks without a terminal event. The schema-valid response selected `landscape_district_3`; native delivery, replay, and independent audit passed. At tick 143,200 the state exactly reproduced D207: population 571, culture 6, favor 3, health 64, treasury -2,626, stocks 2,300, food access 71, coverage 459, and farm workers 20. Victory remains false and the result does not establish selection stability. Run: `runs/tarraco/2026-12-24/20261224T163046.471500Z_native-order-successor_a84be541/`; forecast replay: `runs/tarraco/2026-12-24/20261224T163046.471500Z_native-order-successor_a84be541/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-24/20261224T163833.197400Z_native-successor-replay_dc90b28f/`.


D241 continued from audited D240 at tick 143,200 with `rotate_one`. Its first launch stopped before a model call because the previous Ollama alias had not unloaded; the retry after unload passed all seven forecasts and rollback checks. The schema-valid response selected `landscape_district_3`. Native delivery completed 800 ticks, and replay plus independent audit verified the trace, endpoint, diagnostics, maps, model evidence, and resource identity. At tick 144,000, population rose from 571 to 593, culture held at 6, favor at 3, health rose from 64 to 66, treasury fell from -2,626 to -2,751, stocks rose from 2,300 to 2,400, food access rose from 71 to 81, coverage rose from 459 to 466, and farm workers held at 20. Native victory remains false. Run: `runs/tarraco/2026-12-24/20261224T164415.206489Z_native-order-successor_c23d60b8/`; forecast replay: `runs/tarraco/2026-12-24/20261224T164415.206489Z_native-order-successor_c23d60b8/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-24/20261224T165058.485520Z_native-successor-replay_ef51f7e4/`. Zero-call startup attempt: `runs/tarraco/2026-12-24/20261224T164036.054047Z_native-order-successor_4e69fe5a/`.


D242 continued from audited D241 at tick 144,000 with `rotate_one`. All six legal-root forecasts and rollback checks passed. The schema-valid response selected `send_modest_gift`; native delivery completed 800 ticks, and replay plus independent audit verified the trace, endpoint, diagnostics, maps, model evidence, and resource identity. At tick 144,800, population held at 593, culture at 6, and favor at 3. Health fell from 66 to 64, treasury from -2,751 to -2,839, stocks held at 2,400, residents with food at 81, coverage rose from 466 to 593, and farm workers held at 20. Coverage now matches population, but health and treasury declined and native victory remains false. Run: `runs/tarraco/2026-12-24/20261224T165526.799902Z_native-order-successor_16df2ebd/`; forecast replay: `runs/tarraco/2026-12-24/20261224T165526.799902Z_native-order-successor_16df2ebd/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-24/20261224T170129.623340Z_native-successor-replay_99ce188a/`.


D243 continued from audited D242 at tick 144,800 with `rotate_one`. All six legal-root forecasts and rollback checks passed. The schema-valid response selected `send_modest_gift`; native delivery completed 800 ticks, and replay plus independent audit verified the trace, endpoint, diagnostics, maps, model evidence, and resource identity. At tick 145,600, population fell from 593 to 573, culture held at 6, favor at 3, health fell from 64 to 62, treasury fell from -2,839 to -2,928, food stocks held at 2,400, food access held at 81, coverage fell from 593 to 524, and farm workers held at 20. No native victory occurred. Run: `runs/tarraco/2026-12-24/20261224T170637.148604Z_native-order-successor_bdfffa46/`; forecast replay: `runs/tarraco/2026-12-24/20261224T170637.148604Z_native-order-successor_bdfffa46/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-24/20261224T171240.067412Z_native-successor-replay_d3613ab1/`. Initial no-call attempt: `runs/tarraco/2026-12-24/20261224T170503.887772Z_native-order-successor_80946475/`.


D244 continued from audited D243 at tick 145,600 with `rotate_one`. All five legal-root forecasts and rollback checks passed. The schema-valid response selected `send_modest_gift`; native delivery completed 800 ticks, and replay plus independent audit verified the trace, endpoint, diagnostics, maps, model evidence, and resource identity. At tick 146,400, population fell from 573 to 543, culture from 6 to 4, favor from 3 to 0, and health from 62 to 60. Treasury fell from -2,928 to -3,017, stocks from 2,400 to 2,200, residents with food rose from 81 to 123, coverage fell from 524 to 469, and farm workers held at 20. Native victory remains false. Run: `runs/tarraco/2026-12-24/20261224T171639.709951Z_native-order-successor_eaed1eb5/`; forecast replay: `runs/tarraco/2026-12-24/20261224T171639.709951Z_native-order-successor_eaed1eb5/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-24/20261224T172214.277353Z_native-successor-replay_e159aebb/`.


D245 continued from audited D244 at tick 146,400 with `rotate_one`. All five legal-root forecasts and rollback checks passed. The schema-valid response selected `send_modest_gift`; native delivery completed 800 ticks, and replay plus independent audit verified the trace, endpoint, diagnostics, maps, model evidence, and resource identity. At tick 147,200, population fell from 543 to 506, culture held at 4, favor at 0, health rose from 60 to 62, treasury fell from -3,017 to -3,101, food stocks fell from 2,200 to 0, residents with food fell from 123 to 98, coverage fell from 469 to 377, and farm workers fell from 20 to 10. Native victory remains false. Run: `runs/tarraco/2026-12-24/20261224T172645.185232Z_native-order-successor_2b7ccd98/`; forecast replay: `runs/tarraco/2026-12-24/20261224T172645.185232Z_native-order-successor_2b7ccd98/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-24/20261224T173211.838608Z_native-successor-replay_5fed2e1d/`. Initial no-call attempt: `runs/tarraco/2026-12-24/20261224T172546.681569Z_native-order-successor_64eaf586/`.


D246 continued from audited D245 at tick 147,200 with `rotate_one`. Four legal-root forecasts and rollback checks passed. The schema-valid response selected `wait`; native delivery completed 800 ticks, and replay plus independent audit verified the trace, endpoint, diagnostics, maps, model evidence, and resource identity. At tick 148,000, population fell from 506 to 485, culture held at 4, favor at 0, health rose from 62 to 64, treasury fell from -3,101 to -3,186, food stocks remained at 0, residents with food fell from 98 to 96, coverage rose from 377 to 427, and farm workers held at 10. Native victory remains false. Run: `runs/tarraco/2026-12-24/20261224T173647.815844Z_native-order-successor_a7b3baba/`; forecast replay: `runs/tarraco/2026-12-24/20261224T173647.815844Z_native-order-successor_a7b3baba/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-24/20261224T174134.548990Z_native-successor-replay_363e1631/`.


D247 continued from audited D246 at tick 148,000 with `rotate_one`. All five legal-root forecasts and rollback checks passed. The schema-valid response selected `wait`; native delivery completed 800 ticks, and replay plus independent audit verified the trace, endpoint, diagnostics, maps, model evidence, and resource identity. At tick 148,800, population held at 485, culture at 4, favor at 0, health rose from 64 to 66, treasury fell from -3,186 to -3,269, stocks remained at 0, residents with food held at 96, coverage rose from 427 to 439, and farm workers held at 10. Native victory remains false. Run: `runs/tarraco/2026-12-24/20261224T174632.409255Z_native-order-successor_f5b8d44f/`; forecast replay: `runs/tarraco/2026-12-24/20261224T174632.409255Z_native-order-successor_f5b8d44f/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-24/20261224T175202.429021Z_native-successor-replay_1cedc5a4/`. Initial no-call attempt: `runs/tarraco/2026-12-24/20261224T174510.503343Z_native-order-successor_3d503d8e/`.


D248 continued from audited D247 at tick 148,800 with `rotate_one`. All five legal-root forecasts and rollback checks passed. The schema-valid response selected `wait`; native delivery completed 800 ticks, and replay plus independent audit verified the trace, endpoint, diagnostics, maps, model evidence, and resource identity. At tick 149,600, population fell from 485 to 457, culture rose from 4 to 6, favor held at 0, health rose from 66 to 68, treasury fell from -3,269 to -3,353, stocks remained at 0, residents with food fell from 96 to 73, coverage fell from 439 to 346, and farm workers held at 10. Native victory remains false. Run: `runs/tarraco/2026-12-24/20261224T175636.785173Z_native-order-successor_fdcc7625/`; forecast replay: `runs/tarraco/2026-12-24/20261224T175636.785173Z_native-order-successor_fdcc7625/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-24/20261224T180158.390634Z_native-successor-replay_b43f4cee/`.


D249 continued from audited D248 at tick 149,600 with `rotate_one`. All five legal-root forecasts and rollback checks passed. The schema-valid response selected `wait`; native delivery completed 800 ticks, and replay plus independent audit verified the trace, endpoint, diagnostics, maps, model evidence, and resource identity. At tick 150,400, population fell from 457 to 361, culture rose from 6 to 15, favor held at 0, health rose from 68 to 70, treasury fell from -3,353 to -3,433, stocks remained at 0, residents with food fell from 73 to 22, coverage fell from 346 to 234, and farm workers held at 10. Native victory remains false. Run: `runs/tarraco/2026-12-24/20261224T180635.747238Z_native-order-successor_5756be3e/`; forecast replay: `runs/tarraco/2026-12-24/20261224T180635.747238Z_native-order-successor_5756be3e/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-24/20261224T181201.585783Z_native-successor-replay_0fc2dda3/`. Initial no-call attempt: `runs/tarraco/2026-12-24/20261224T180502.430187Z_native-order-successor_5ac4cacb/`.


D250 continued from audited D249 at tick 150,400 with `rotate_one`. All six legal-root forecasts and rollback checks passed. The indexed PydanticAI response passed schema validation and selected `wait`; native delivery completed 800 ticks. Native replay and independent successor audit verified the trace, endpoint, diagnostics, maps, model evidence, and resource identity. At tick 151,200, population held at 361 and culture at 15, while favor remained 0. Health fell from 70 to 62, treasury from -3,433 to -3,513, stocks remained at 0, residents with food held at 22, coverage rose from 234 to 300, and farm workers held at 10. Native victory remains false. Run: `runs/tarraco/2026-12-24/20261224T181640.136754Z_native-order-successor_f81b1999/`; forecast replay: `runs/tarraco/2026-12-24/20261224T181640.136754Z_native-order-successor_f81b1999/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-24/20261224T182414.415310Z_native-successor-replay_9e572cb4/`. Initial no-call attempt: `runs/tarraco/2026-12-24/20261224T181508.000772Z_native-order-successor_9a319492/`.


D251 continued from audited D250 at tick 151,200 with `rotate_one`. All six legal-root forecasts and rollback checks passed, followed by independent forecast replay with zero errors. The indexed PydanticAI response passed schema validation and selected `wait`; native delivery completed 800 ticks. Native replay and independent successor audit verified the trace, endpoint, diagnostics, maps, model evidence, and resource identity. At tick 152,000, population held at 361 and culture at 15, favor remained 0, and health rose from 62 to 64. Treasury fell from -3,513 to -3,594, stocks remained at 0, residents with food held at 22, coverage rose from 300 to 349, and farm workers held at 10. Native victory remains false. Run: `runs/tarraco/2026-12-24/20261224T183005.565254Z_native-order-successor_c469aced/`; forecast replay: `runs/tarraco/2026-12-24/20261224T183135.517017Z_native-order-forecast-replay_f47e3752/`; native replay: `runs/tarraco/2026-12-24/20261224T184104.541706Z_native-successor-replay_45683795/`.


D252 continued from audited D251 at tick 152,000 with `rotate_one`. All seven legal-root forecasts and rollback checks passed, followed by independent forecast replay with zero errors. The indexed PydanticAI response passed schema validation and selected `adjust_tax_up`; native delivery completed 800 ticks. Native replay and independent successor audit verified the trace, endpoint, diagnostics, maps, model evidence, and resource identity. At tick 152,800, population held at 361 and culture at 15, favor remained 0, and health rose from 64 to 66. Treasury fell from -3,594 to -3,675, stocks remained at 0, residents with food held at 22, coverage slipped from 349 to 346, and farm workers held at 10. Native victory remains false. Run: `runs/tarraco/2026-12-24/20261224T184530.394274Z_native-order-successor_a04e743c/`; forecast replay: `runs/tarraco/2026-12-24/20261224T184655.603300Z_native-order-forecast-replay_24935603/`; native replay: `runs/tarraco/2026-12-24/20261224T185617.170198Z_native-successor-replay_e20d6c04/`.


D253 continued from audited D252 at tick 152,800 with `rotate_one`. All eight legal-root forecasts and rollback checks passed, followed by independent forecast replay with zero errors. The indexed PydanticAI response passed schema validation and selected `adjust_tax_up`; native delivery completed 800 ticks. Native replay and independent successor audit verified the trace, endpoint, diagnostics, maps, model evidence, and resource identity. At tick 153,600, population fell from 361 to 356 while culture held at 15 and favor at 0. Health rose from 66 to 68, treasury fell from -3,675 to -3,754, stocks remained at 0, residents with food held at 22, coverage fell from 346 to 332, and farm workers held at 10. Native victory remains false. Run: `runs/tarraco/2026-12-24/20261224T190102.927261Z_native-order-successor_565b7ff3/`; forecast replay: `runs/tarraco/2026-12-24/20261224T190237.297681Z_native-order-forecast-replay_bd943eb7/`; native replay: `runs/tarraco/2026-12-24/20261224T191223.553699Z_native-successor-replay_cb3261f3/`.


D254 continued from audited D253 at tick 153,600 with `rotate_one`. All eight legal-root forecasts and rollback checks passed, followed by independent forecast replay with zero errors. The indexed PydanticAI response passed schema validation and selected `wait`; native delivery completed 800 ticks. Native replay and independent successor audit verified the trace, endpoint, diagnostics, maps, model evidence, and resource identity. At tick 154,400, population fell from 356 to 344 while culture held at 15 and favor at 0. Health rose from 68 to 70, treasury fell from -3,754 to -3,836, stocks remained at 0, residents with food held at 22, coverage fell from 332 to 197, and farm workers held at 10. Native victory remains false. Run: `runs/tarraco/2026-12-24/20261224T191720.348446Z_native-order-successor_fe94c44e/`; forecast replay: `runs/tarraco/2026-12-24/20261224T191809.707617Z_native-order-forecast-replay_10e7ecd7/`; native replay: `runs/tarraco/2026-12-24/20261224T192529.456774Z_native-successor-replay_be9e138d/`.


D255 continued from audited D254 at tick 154,400 with `rotate_one`. All eight legal-root forecasts and rollback checks passed, followed by independent forecast replay with zero errors. The indexed PydanticAI response passed schema validation and selected `wait`; native delivery completed 800 ticks. Native replay and independent successor audit verified the trace, endpoint, diagnostics, maps, model evidence, and resource identity. At tick 155,200, population held at 344 and culture at 15, favor remained 0. Health rose from 70 to 72, treasury fell from -3,836 to -3,917, stocks remained at 0, residents with food held at 22, coverage rose from 197 to 327, and farm workers held at 10. Native victory remains false. Run: `runs/tarraco/2026-12-24/20261224T193004.828415Z_native-order-successor_4a6c9929/`; forecast replay: `runs/tarraco/2026-12-24/20261224T193053.470958Z_native-order-forecast-replay_d40f4c08/`; native replay: `runs/tarraco/2026-12-24/20261224T193802.738652Z_native-successor-replay_3a156255/`.


D256 continued from audited D255 at tick 155,200 with `rotate_one`. All eight legal-root forecasts and rollback checks passed, followed by independent forecast replay with zero errors. The indexed PydanticAI response passed schema validation and selected `send_modest_gift`; native delivery completed 800 ticks. Native replay and independent successor audit verified the trace, endpoint, diagnostics, maps, model evidence, and resource identity. At tick 156,000, population held at 344 and culture at 15, favor remained 0. Health rose from 72 to 74, treasury fell from -3,917 to -3,998, stocks remained at 0, residents with food held at 22, coverage rose from 327 to 344, and farm workers held at 10. Native victory remains false. Run: `runs/tarraco/2026-12-24/20261224T194244.289432Z_native-order-successor_ba01a339/`; forecast replay: `runs/tarraco/2026-12-24/20261224T194333.892930Z_native-order-forecast-replay_335cfc57/`; native replay: `runs/tarraco/2026-12-24/20261224T195102.332140Z_native-successor-replay_93bf7847/`.


D257 continued from audited D256 at tick 156,000 with `rotate_one`. All eight legal-root forecasts and rollback checks passed, followed by independent forecast replay with zero errors. The indexed PydanticAI response passed schema validation and selected `send_modest_gift`; native delivery completed 800 ticks. Native replay and independent successor audit verified the trace, endpoint, diagnostics, maps, model evidence, and resource identity. At tick 156,800, population fell from 344 to 339 while culture held at 15 and favor at 0. Health rose from 74 to 76, treasury fell from -3,998 to -4,080, stocks remained at 0, residents with food held at 22, coverage fell from 344 to 329, and farm workers held at 10. Native victory remains false. Run: `runs/tarraco/2026-12-24/20261224T195535.927537Z_native-order-successor_4b583bb4/`; forecast replay: `runs/tarraco/2026-12-24/20261224T195626.405249Z_native-order-forecast-replay_fb906bc8/`; native replay: `runs/tarraco/2026-12-24/20261224T200329.903525Z_native-successor-replay_41c551e4/`.


D258 continued from audited D257 at tick 156,800 with `rotate_one`. All seven legal-root forecasts and rollback checks passed, followed by independent forecast replay with zero errors. The indexed PydanticAI response passed schema validation and selected `send_modest_gift`; native delivery completed 800 ticks. Native replay and independent successor audit verified the trace, endpoint, diagnostics, maps, model evidence, and resource identity. At tick 157,600, population fell from 339 to 334 while culture held at 15 and favor at 0. Health rose from 76 to 78, treasury fell from -4,080 to -4,164, stocks remained at 0, residents with food held at 22, coverage fell from 329 to 194, and farm workers held at 10. Native victory remains false. Run: `runs/tarraco/2026-12-24/20261224T200821.626868Z_native-order-successor_03c74796/`; forecast replay: `runs/tarraco/2026-12-24/20261224T200910.510316Z_native-order-forecast-replay_a4ee9ff9/`; native replay: `runs/tarraco/2026-12-24/20261224T201551.312854Z_native-successor-replay_bfdeb4e2/`.


D259 continued from audited D258 at tick 157,600 with `rotate_one`. All seven legal-root forecasts and rollback checks passed, followed by independent forecast replay with zero errors. The indexed PydanticAI response passed schema validation and selected `send_modest_gift`; native delivery completed 800 ticks. Native replay and independent successor audit verified the trace, endpoint, diagnostics, maps, model evidence, and resource identity. At tick 158,400, population fell from 334 to 327 while culture held at 15 and favor at 0. Health rose from 78 to 80, treasury fell from -4,164 to -4,248, stocks remained at 0, residents with food held at 22, coverage rose from 194 to 283, and farm workers held at 10. Native victory remains false. Run: `runs/tarraco/2026-12-24/20261224T202022.015290Z_native-order-successor_64ce62d8/`; forecast replay: `runs/tarraco/2026-12-24/20261224T202110.461396Z_native-order-forecast-replay_9c0b8e58/`; native replay: `runs/tarraco/2026-12-24/20261224T202754.435741Z_native-successor-replay_78c3e718/`.


D260 continued from audited D259 at tick 158,400 with `rotate_one`. All six legal-root forecasts and rollback checks passed, followed by independent forecast replay with zero errors. The indexed PydanticAI response passed schema validation and selected `landscape_district_3`; native delivery completed 800 ticks. Native replay and independent successor audit verified the trace, endpoint, diagnostics, maps, model evidence, and resource identity. At tick 159,200, population held at 327 and culture at 15, favor remained 0. Health rose from 80 to 82, treasury fell from -4,248 to -4,380, stocks remained at 0, residents with food held at 22, coverage rose from 283 to 322, and farm workers held at 10. Native victory remains false. Run: `runs/tarraco/2026-12-24/20261224T203225.439804Z_native-order-successor_7f9155ac/`; forecast replay: `runs/tarraco/2026-12-24/20261224T203313.313719Z_native-order-forecast-replay_f64ed2bc/`; native replay: `runs/tarraco/2026-12-24/20261224T203908.234177Z_native-successor-replay_23c7c59a/`.


D261 continued from audited D260 at tick 159,200 with `rotate_one`. All seven legal-root forecasts and rollback checks passed, followed by independent forecast replay with zero errors. The indexed PydanticAI response passed schema validation and selected `landscape_district_3`; native delivery completed 800 ticks. Native replay and independent successor audit verified the trace, endpoint, diagnostics, maps, model evidence, and resource identity. At tick 160,000, population held at 327 and culture at 15, favor remained 0. Health rose from 82 to 84, treasury fell from -4,380 to -4,513, stocks remained at 0, residents with food held at 22, coverage fell from 322 to 307, and farm workers held at 10. Native victory remains false. Run: `runs/tarraco/2026-12-24/20261224T204341.142099Z_native-order-successor_348e56cc/`; forecast replay: `runs/tarraco/2026-12-24/20261224T204430.181587Z_native-order-forecast-replay_6c071fcc/`; native replay: `runs/tarraco/2026-12-24/20261224T205116.588068Z_native-successor-replay_b97cccf4/`.


D262 continued from audited D261 at tick 160,000 with `rotate_one`. All seven legal-root forecasts and rollback checks passed, followed by independent forecast replay with zero errors. The indexed PydanticAI response passed schema validation and selected `adjust_tax_up`; native delivery completed 800 ticks. Native replay and independent successor audit verified the trace, endpoint, diagnostics, maps, model evidence, and resource identity. At tick 160,800, population held at 327 and culture at 15, favor remained 0. Health rose from 84 to 86, treasury fell from -4,513 to -4,597, stocks remained at 0, residents with food held at 22, coverage rose from 307 to 315, and farm workers held at 10. Native victory remains false. Run: `runs/tarraco/2026-12-24/20261224T205552.301285Z_native-order-successor_6705df95/`; forecast replay: `runs/tarraco/2026-12-24/20261224T205641.114658Z_native-order-forecast-replay_4e587d3e/`; native replay: `runs/tarraco/2026-12-24/20261224T210317.261381Z_native-successor-replay_ea4e99ed/`.


D263 continued from audited D262 at tick 160,800 with `rotate_one`. All seven legal-root forecasts and rollback checks passed, followed by independent forecast replay with zero errors. The indexed PydanticAI response passed schema validation and selected `landscape_district_3`; native delivery completed 800 ticks. Native replay and independent successor audit verified the trace, endpoint, diagnostics, maps, model evidence, and resource identity. At tick 161,600, population held at 327 and culture at 15, favor remained 0. Health rose from 86 to 88, treasury fell from -4,597 to -4,733, stocks remained at 0, residents with food held at 22, coverage fell from 315 to 187, and farm workers held at 10. Native victory remains false. Run: `runs/tarraco/2026-12-24/20261224T210759.203987Z_native-order-successor_0205c0be/`; forecast replay: `runs/tarraco/2026-12-24/20261224T210847.297333Z_native-order-forecast-replay_71fbe08a/`; native replay: `runs/tarraco/2026-12-24/20261224T211543.913973Z_native-successor-replay_3f72abe1/`.


D264 continued from audited D263 at tick 161,600 with `rotate_one`. All seven legal-root forecasts and rollback checks passed, followed by independent forecast replay with zero errors. The indexed PydanticAI response passed schema validation and selected `wait`; native delivery completed 800 ticks. Native replay and independent successor audit verified the trace, endpoint, diagnostics, maps, model evidence, and resource identity. At tick 162,400, population held at 327 and culture at 15, favor remained 0. Health rose from 88 to 90, treasury fell from -4,733 to -4,820, stocks remained at 0, residents with food held at 22, coverage rose from 187 to 283, and farm workers fell from 10 to 0. Native victory remains false. Run: `runs/tarraco/2026-12-24/20261224T212010.129624Z_native-order-successor_9a185502/`; forecast replay: `runs/tarraco/2026-12-24/20261224T212056.288055Z_native-order-forecast-replay_b316fa0d/`; native replay: `runs/tarraco/2026-12-24/20261224T212742.821224Z_native-successor-replay_ac6e2035/`.


D265 continued from audited D264 at tick 162,400 with `rotate_one`. All seven legal-root forecasts and rollback checks passed, followed by independent forecast replay with zero errors. The indexed PydanticAI response passed schema validation and selected `send_modest_gift`; native delivery completed 800 ticks. Native replay and independent successor audit verified the trace, endpoint, diagnostics, maps, model evidence, and resource identity. At tick 163,200, population rose from 327 to 329 while culture held at 15 and favor at 0. Health rose from 90 to 92, treasury fell from -4,820 to -4,905, stocks remained at 0, residents with food held at 22, coverage rose from 283 to 329, and farm workers rose from 0 to 10. Native victory remains false. Run: `runs/tarraco/2026-12-24/20261224T213213.850239Z_native-order-successor_59dcd0ad/`; forecast replay: `runs/tarraco/2026-12-24/20261224T213259.524408Z_native-order-forecast-replay_831fd93d/`; native replay: `runs/tarraco/2026-12-24/20261224T213920.383827Z_native-successor-replay_67f66577/`.


D266 continued from audited D265 at tick 163,200 with `rotate_one`. All seven legal-root forecasts and rollback checks passed, followed by independent forecast replay with zero errors. The indexed PydanticAI response passed schema validation and selected `send_modest_gift`; native delivery completed 800 ticks. Native replay and independent successor audit verified the trace, endpoint, diagnostics, maps, model evidence, and resource identity. At tick 164,000, population held at 329 and culture at 15, favor remained 0. Health rose from 92 to 94, treasury fell from -4,905 to -4,993, stocks remained at 0, residents with food held at 22, coverage fell from 329 to 307, and farm workers held at 10. Native victory remains false. Run: `runs/tarraco/2026-12-24/20261224T214410.185494Z_native-order-successor_2db97752/`; forecast replay: `runs/tarraco/2026-12-24/20261224T214454.169206Z_native-order-forecast-replay_380575f3/`; native replay: `runs/tarraco/2026-12-24/20261224T215126.768738Z_native-successor-replay_dae83947/`.


D267 continued from audited D266 at tick 164,000 with `rotate_one`. All six legal-root forecasts and rollback checks passed, followed by independent forecast replay with zero errors. Every tested root (`adjust_tax_up`, `adjust_tax_down`, `adjust_wages_up`, `adjust_wages_down`, `send_modest_gift`, and `wait`) forecast bankruptcy after 642 ticks, at global tick 164,642. The indexed PydanticAI response passed schema validation and selected `send_modest_gift`; native delivery independently reached the same bankruptcy at tick 164,642 after 642 of 800 planned ticks. Native replay and independent successor audit verified the trace, terminal outcome, six diagnostics, maps, model evidence, and resource identity. At bankruptcy, population was 329, culture 15, favor 0, health 94, treasury -5,071, food stocks 0, residents with food 22, coverage 288, and farm workers 0. Native victory remains false. D266's seven-root forecasts also all ended in bankruptcy (one at tick 163,842, the other six at tick 164,642), so none of the tested legal roots from these two late checkpoints survives its forecast. This is bounded evidence for these states and menus, not proof that every earlier campaign branch fails. Run: `runs/tarraco/2026-12-24/20261224T215617.713927Z_native-order-successor_5c310cbf/`; forecast replay: `runs/tarraco/2026-12-24/20261224T215700.479381Z_native-order-forecast-replay_9ebcb866/`; native replay: `runs/tarraco/2026-12-24/20261224T220335.142658Z_native-successor-replay_4a57ea78/`.


D268 rebranched from audited D263 at tick 161,600. All seven legal roots forecast bankruptcy: `landscape_district_3` at tick 163,842 and the other six at tick 164,642. Independent forecast replay passed. The schema-valid response selected `adjust_tax_up`; native replay and successor audit verified its 800-tick delivery to tick 162,400. The endpoint had population 327, culture 15, health 90, treasury -4,819, stocks 0, food access 22, coverage 283, and farm workers 0. Victory remains false. Run: `runs/tarraco/2026-12-24/20261224T221054.190094Z_native-order-successor_bbf7de6e/`; forecast replay: `runs/tarraco/2026-12-24/20261224T221139.259446Z_native-order-forecast-replay_10662514/`; native replay: `runs/tarraco/2026-12-24/20261224T221825.300957Z_native-successor-replay_04994c72/`.


D269 continued the D268 fork at tick 162,400. All seven roots and their independent forecast replay predicted bankruptcy at tick 164,642. The model selected `landscape_district_3`; native replay and independent audit verified 800 ticks to tick 163,200. Population was 329, culture 15, health 92, treasury -4,914, stocks 0, food access 22, coverage 329, and farms 10. Victory remains false. One initial runner attempt was rejected before model dispatch because the preceding Ollama alias had not unloaded; the successful retry followed after unload. Run: `runs/tarraco/2026-12-24/20261224T222306.143393Z_native-order-successor_842a9952/`; forecast replay: `runs/tarraco/2026-12-24/20261224T222349.922585Z_native-order-forecast-replay_69c5fee5/`; native replay: `runs/tarraco/2026-12-24/20261224T223016.228513Z_native-successor-replay_9fae0407/`.


D270 opened a fresh fork from audited D252 at tick 152,800. All eight roots completed and independently replayed the full 4,800-tick horizon without terminal outcomes. The indexed response selected `adjust_tax_up`; native replay and independent audit verified delivery to tick 153,600. Population held at 356, culture at 15, health rose to 68, treasury fell to -3,754, stocks stayed at 0, food access at 22, coverage ended at 332, and farm workers at 10. Victory remains false. Run: `runs/tarraco/2026-12-24/20261224T223509.929966Z_native-order-successor_4f8daa06/`; forecast replay: `runs/tarraco/2026-12-24/20261224T223559.341352Z_native-order-forecast-replay_95c32f2c/`; native replay: `runs/tarraco/2026-12-24/20261224T224309.127603Z_native-successor-replay_6676aa26/`.


D271 continued the D252 fork at tick 153,600. Eight-root forecasts and independent replay again passed the complete 4,800-tick horizon. The response selected `adjust_tax_up`; native replay and independent audit verified delivery to tick 154,400. Population fell to 344, culture stayed at 15, health rose to 70, treasury fell to -3,835, stocks stayed at 0, food access at 22, coverage at 197, and farms at 10. Victory remains false. Run: `runs/tarraco/2026-12-24/20261224T224807.839390Z_native-order-successor_e0cbb6c4/`; forecast replay: `runs/tarraco/2026-12-24/20261224T224854.869425Z_native-order-forecast-replay_b4006c4b/`; native replay: `runs/tarraco/2026-12-24/20261224T225546.516236Z_native-successor-replay_7fe69f03/`.


D272 continued at tick 154,400. All eight roots and independent forecast replay completed the 4,800-tick nonterminal horizon. The schema-valid model chose `adjust_tax_up`; native replay and successor audit passed at tick 155,200. Population held at 344, culture at 15, health rose to 72, treasury fell to -3,913, food access stayed 22, stocks 0, coverage rose to 327, and farms stayed 10. Victory remains false. Run: `runs/tarraco/2026-12-24/20261224T230046.870664Z_native-order-successor_ccb7d564/`; forecast replay: `runs/tarraco/2026-12-24/20261224T230133.789035Z_native-order-forecast-replay_e9945f40/`; native replay: `runs/tarraco/2026-12-24/20261224T230818.619990Z_native-successor-replay_e556aacc/`.


D273 continued at tick 155,200. The eight legal roots and independent replay passed the full 4,800-tick forecast horizon. `adjust_tax_up` was selected; native replay and independent audit verified delivery to tick 156,000. Population was 344, culture 15, health 74, treasury -3,989, food access 22, stocks 0, coverage 344, and farms 10. Victory remains false. Run: `runs/tarraco/2026-12-24/20261224T231320.770860Z_native-order-successor_dc6912c8/`; forecast replay: `runs/tarraco/2026-12-24/20261224T231408.077846Z_native-order-forecast-replay_92ab8450/`; native replay: `runs/tarraco/2026-12-24/20261224T232103.180388Z_native-successor-replay_033274c3/`.


D274 continued at tick 156,000. All eight roots forecast and independently replayed 4,800 nonterminal ticks. The model selected `adjust_tax_up`; native replay and successor audit passed at tick 156,800. Population fell to 339, culture held at 15, health rose to 76, treasury fell to -4,065, food access stayed 22, stocks 0, coverage fell to 329, and farms stayed 10. Victory remains false. Run: `runs/tarraco/2026-12-24/20261224T232556.974362Z_native-order-successor_fe2673c1/`; forecast replay: `runs/tarraco/2026-12-24/20261224T232644.711360Z_native-order-forecast-replay_0d0307ae/`; native replay: `runs/tarraco/2026-12-24/20261224T233343.231215Z_native-successor-replay_c41e1a32/`.


D275 continued at tick 156,800. The eight-root menu completed and independently replayed 4,800 ticks without a terminal outcome. The indexed model response selected `adjust_tax_up`; native replay and successor audit verified delivery to tick 157,600. Population fell to 334, culture stayed at 15, health rose to 78, treasury fell to -4,142, food access stayed at 22, stocks 0, coverage fell to 194, and farms stayed at 10. Victory remains false. Run: `runs/tarraco/2026-12-24/20261224T233837.174476Z_native-order-successor_930c95f3/`; forecast replay: `runs/tarraco/2026-12-24/20261224T233924.857827Z_native-order-forecast-replay_5e7cc04d/`; native replay: `runs/tarraco/2026-12-24/20261224T234616.761320Z_native-successor-replay_b68dbbe6/`.


D276 continued the D252 rebranch from tick 157,600. All eight legal roots completed and independently replayed 4,800 forecast ticks without a terminal outcome. The schema-valid indexed response selected `wait`; native replay and independent successor audit verified 800 delivered ticks to tick 158,400. Population fell from 334 to 327, culture held at 15, health rose from 78 to 80, treasury fell from -4,142 to -4,220, food stocks stayed at 0, residents with food at 22, coverage rose from 194 to 283, and farm workers stayed at 10. Native victory remains false. Run: `runs/tarraco/2026-12-24/20261224T235224.460189Z_native-order-successor_624c69f5/`; forecast replay: `runs/tarraco/2026-12-24/20261224T235312.518521Z_native-order-forecast-replay_699383ae/`; native replay: `runs/tarraco/2026-12-25/20261225T000010.393754Z_native-successor-replay_14cab960/`.


D277 continued from D276 at tick 158,400. All eight legal roots completed and independently replayed the full 4,800-tick forecast without terminal outcomes. The indexed model selected `send_modest_gift`; native replay and independent successor audit verified 800 ticks to tick 159,200. Population held at 327, culture at 15, health rose to 82, treasury fell to -4,295, food stocks stayed at 0, residents with food at 22, coverage rose to 322, farm workers stayed at 10, and favor rose to 3. Native victory remains false. Run: `runs/tarraco/2026-12-25/20261225T000509.925345Z_native-order-successor_50641e6f/`; forecast replay: `runs/tarraco/2026-12-25/20261225T000558.130263Z_native-order-forecast-replay_77ff781b/`; native replay: `runs/tarraco/2026-12-25/20261225T001310.569092Z_native-successor-replay_2d3fc6b8/`.


D278 continued from D277 at tick 159,200. All eight legal roots completed and independently replayed 4,800 forecast ticks without terminal outcomes. The indexed response selected `send_modest_gift`; native replay and independent successor audit verified delivery to tick 160,000. Population held at 327, culture at 15, health rose to 84, treasury fell to -4,372, stocks stayed at 0, food access at 22, coverage fell to 307, farm workers stayed at 10, and favor rose to 4. Native victory remains false. Run: `runs/tarraco/2026-12-25/20261225T001813.530815Z_native-order-successor_7326c33d/`; forecast replay: `runs/tarraco/2026-12-25/20261225T001901.880701Z_native-order-forecast-replay_c0d50cdc/`; native replay: `runs/tarraco/2026-12-25/20261225T002602.341685Z_native-successor-replay_2048c749/`.


D279 continued from D278 at tick 160,000. All eight roots independently replayed a complete 4,800-tick forecast without terminal outcomes. The indexed response selected `send_modest_gift`; native replay and independent successor audit verified 800 ticks to tick 160,800. Population held at 327, culture at 15, health rose to 86, treasury fell to -4,448, stocks stayed at 0, food access at 22, coverage rose to 315, farm workers stayed at 10, and favor held at 4. Native victory remains false. Run: `runs/tarraco/2026-12-25/20261225T003104.880875Z_native-order-successor_29db38af/`; forecast replay: `runs/tarraco/2026-12-25/20261225T003155.629360Z_native-order-forecast-replay_bd6daf83/`; native replay: `runs/tarraco/2026-12-25/20261225T003908.523028Z_native-successor-replay_7d522766/`.


D280 continued from D279 at tick 160,800. All seven legal roots completed and independently replayed the 4,800-tick forecast without terminal outcomes. The indexed response selected `send_modest_gift`; native replay and independent successor audit verified the 800-tick delivery to tick 161,600. Population held at 327, culture at 15, health rose to 88, treasury fell to -4,530, food stocks stayed at 0, residents with food at 22, coverage fell to 187, farm workers stayed at 10, and favor held at 4. Native victory remains false. Run: `runs/tarraco/2026-12-25/20261225T004408.747392Z_native-order-successor_68085fa2/`; forecast replay: `runs/tarraco/2026-12-25/20261225T004455.946353Z_native-order-forecast-replay_c4092460/`; native replay: `runs/tarraco/2026-12-25/20261225T005113.330495Z_native-successor-replay_4432e368/`.


D281 continued from D280 at tick 161,600. All seven legal roots forecast native campaign defeat after 4,583 ticks, at global tick 166,183; independent forecast replay verified all terminal branches. The indexed response selected `send_modest_gift`, and native replay plus independent successor audit verified delivery of 800 ticks to tick 162,400. Population held at 327, culture at 15, health rose to 90, treasury fell to -4,612, stocks stayed at 0, food access remained 22, coverage rose to 283, farm workers fell to 0, and favor held at 4. Victory remains false. This is a native mission-loss forecast, distinct from the bankruptcy branches at tick 164,642 in D266-D269. Run: `runs/tarraco/2026-12-25/20261225T005616.441139Z_native-order-successor_61f0807b/`; forecast replay: `runs/tarraco/2026-12-25/20261225T005704.158384Z_native-order-forecast-replay_b741e836/`; native replay: `runs/tarraco/2026-12-25/20261225T010328.862532Z_native-successor-replay_b8a854bf/`.


D282 continued from D281 at tick 162,400. All seven legal roots forecast native campaign defeat 3,783 ticks later at the same global tick 166,183, and independent forecast replay verified all branches. `send_modest_gift` was selected; native replay and independent successor audit verified 800 ticks to tick 163,200. Population was 329, culture 15, health 92, treasury -4,688, stocks 0, food access 22, coverage 329, farms 10, and favor 0. Native victory remains false. The repeated absolute loss tick across D281 and D282 indicates the forecast is tied to the mission deadline rather than a fixed number of ticks after each checkpoint. Run: `runs/tarraco/2026-12-25/20261225T010827.151440Z_native-order-successor_80f8aa41/`; forecast replay: `runs/tarraco/2026-12-25/20261225T010913.470952Z_native-order-forecast-replay_98a8aca0/`; native replay: `runs/tarraco/2026-12-25/20261225T011525.911936Z_native-successor-replay_34f48e23/`.


D283 continued from D282 at tick 163,200. All six legal roots forecast native campaign defeat after 2,983 ticks, again at global tick 166,183; independent forecast replay verified all terminal branches. The schema-valid response selected `landscape_district_3`; native replay and independent successor audit verified 800 delivered ticks to tick 164,000. Population was 329, culture 15, health 94, treasury -4,816, stocks 0, food access 22, coverage 307, and farms 10. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T012030.300987Z_native-order-successor_3c63e95d/`; forecast replay: `runs/tarraco/2026-12-25/20261225T012114.774919Z_native-order-forecast-replay_01e21762/`; native replay: `runs/tarraco/2026-12-25/20261225T012644.150004Z_native-successor-replay_10f201c6/`.


D284 continued from D283 at tick 164,000. Its six legal roots split across terminal outcomes: `landscape_district_3` forecast bankruptcy after 1,442 ticks at global tick 165,442, while the other five forecast native campaign defeat after 2,183 ticks at tick 166,183. Independent forecast replay verified the distinction. The indexed response selected `landscape_district_3`; native replay and independent successor audit verified delivery to tick 164,800. Population was 329, culture 15, health 94, treasury -4,943, stocks 0, food access 22, coverage 283, and farms 0. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T013150.295939Z_native-order-successor_986d617d/`; forecast replay: `runs/tarraco/2026-12-25/20261225T013233.929651Z_native-order-forecast-replay_dfecb014/`; native replay: `runs/tarraco/2026-12-25/20261225T013800.968589Z_native-successor-replay_620bfb56/`.


D285 continued from D284 at tick 164,800. All seven roots forecast bankruptcy after 642 ticks at global tick 165,442; independent forecast replay verified every branch. The indexed PydanticAI response was accepted and resolved to `adjust_tax_up`. Native execution reached the same bankruptcy after 642 of 800 planned ticks. The runner records `error` because the native terminal event stopped the delivery early; independent native replay and successor audit verified the trace, model binding, terminal outcome, diagnostics, maps, and resources. At tick 165,442, population was 322, culture 15, health 96, treasury -5,018, food stocks 0, food access 22, coverage 192, and farm workers 0. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T014308.692465Z_native-order-successor_567c058a/`; forecast replay: `runs/tarraco/2026-12-25/20261225T014350.442978Z_native-order-forecast-replay_c2de1b68/`; native replay: `runs/tarraco/2026-12-25/20261225T015035.596839Z_native-successor-replay_83759ea3/`.


D286 rebranched from audited D252 at tick 152,800, changing the candidate presentation order to `rotate_half` while keeping the model and state fixed. All eight roots completed the 4,800-tick horizon, and independent forecast replay verified all eight with zero errors. The indexed PydanticAI response selected `adjust_tax_up`, the same root selected by the earlier `rotate_one` run D270. Native replay and independent successor audit passed for the 800-tick delivery to tick 153,600. Population was 356, culture 15, health 68, treasury -3,754, stocks 0, food access 22, coverage 332, and farms 10. Victory remains false. This single-state order contrast did not change the selected root. Run: `runs/tarraco/2026-12-25/20261225T015524.458696Z_native-order-successor_a5327306/`; forecast replay: `runs/tarraco/2026-12-25/20261225T015611.514599Z_native-order-forecast-replay_9f44b5a5/`; native replay: `runs/tarraco/2026-12-25/20261225T020318.092665Z_native-successor-replay_e845b674/`.


D287 continued from D286 at tick 153,600. All eight roots forecast and independently replayed the full 4,800-tick nonterminal horizon. The schema-valid response selected `adjust_tax_up` again; native replay and independent successor audit verified delivery to tick 154,400. Population fell from 356 to 344, culture held at 15, health rose from 68 to 70, treasury fell from -3,754 to -3,835, stocks stayed at 0, food access remained 22, coverage fell to 197, and farms stayed at 10. Victory remains false. This continues the repeated action pattern without improving the tracked campaign objectives. Run: `runs/tarraco/2026-12-25/20261225T020733.261554Z_native-order-successor_e87753d1/`; forecast replay: `runs/tarraco/2026-12-25/20261225T020822.323621Z_native-order-forecast-replay_3226b3d9/`; native replay: `runs/tarraco/2026-12-25/20261225T021524.670953Z_native-successor-replay_31fdcf9d/`.


D288 continued from D287 at tick 154,400. All eight roots forecast and independently replayed 4,800 nonterminal ticks. The schema-valid response selected `adjust_tax_up` for a third consecutive decision; native replay and independent successor audit verified delivery to tick 155,200. Population held at 344, culture at 15, health rose to 72, treasury fell to -3,913, stocks stayed at 0, food access stayed at 22, coverage rose to 327, and farms stayed at 10. Victory remains false. The repeated choice is observed selector behavior on this branch; it does not establish policy quality. Run: `runs/tarraco/2026-12-25/20261225T022016.813967Z_native-order-successor_e7f44ff9/`; forecast replay: `runs/tarraco/2026-12-25/20261225T022103.841083Z_native-order-forecast-replay_1ba6ef4c/`; native replay: `runs/tarraco/2026-12-25/20261225T022759.495591Z_native-successor-replay_7b5623a1/`.


D289 continued from D288 at tick 155,200. All eight roots forecast and independently replayed 4,800 nonterminal ticks. The schema-valid response selected `adjust_tax_up` for a fourth consecutive decision; native replay and independent successor audit verified delivery to tick 156,000. Population held at 344, culture at 15, health rose to 74, treasury fell to -3,989, stocks stayed at 0, food access stayed at 22, coverage rose to 344, farms stayed at 10, and yearly collected denarii rose from 8 to 16. Victory remains false. Collections increased, but treasury still declined; this is observed at this state and does not establish the cause of the deficit. Run: `runs/tarraco/2026-12-25/20261225T023250.936416Z_native-order-successor_b254b66f/`; forecast replay: `runs/tarraco/2026-12-25/20261225T023340.251225Z_native-order-forecast-replay_28e68e25/`; native replay: `runs/tarraco/2026-12-25/20261225T024054.374675Z_native-successor-replay_447a289d/`.


D290 continued from D289 at tick 156,000. All eight roots forecast and independently replayed 4,800 nonterminal ticks. The schema-valid response selected `adjust_tax_up` for a fifth consecutive decision; native replay and independent successor audit verified delivery to tick 156,800. Population fell to 339, culture stayed at 15, health rose to 76, treasury fell to -4,065, stocks stayed at 0, food access stayed at 22, coverage fell to 329, farms stayed at 10, and yearly collected denarii rose to 25. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T024624.249611Z_native-order-successor_d9e409dd/`; forecast replay: `runs/tarraco/2026-12-25/20261225T024712.311089Z_native-order-forecast-replay_7abf5612/`; native replay: `runs/tarraco/2026-12-25/20261225T025357.281023Z_native-successor-replay_e288ff70/`.


D291 continued from D290 at tick 156,800. All eight roots forecast and independently replayed 4,800 nonterminal ticks. The schema-valid response selected `adjust_tax_up` for a sixth consecutive decision; native replay and independent successor audit verified delivery to tick 157,600. Population fell to 334, culture stayed at 15, health rose to 78, treasury fell to -4,142, stocks stayed at 0, food access stayed at 22, coverage fell to 194, farms stayed at 10, and yearly collected denarii rose to 34. Victory remains false. This branch shows sustained collection growth alongside a falling treasury and no culture progress. Run: `runs/tarraco/2026-12-25/20261225T025849.204121Z_native-order-successor_1c50787c/`; forecast replay: `runs/tarraco/2026-12-25/20261225T025937.480108Z_native-order-forecast-replay_e957fd66/`; native replay: `runs/tarraco/2026-12-25/20261225T030626.164078Z_native-successor-replay_59683766/`.


D292 rebranched from audited D252 at tick 152,800 with `rotate_decision` candidate ordering. All eight roots forecast and independently replayed the full 4,800-tick horizon. The schema-valid response selected `adjust_tax_up`, matching D270's `rotate_one` and D286's `rotate_half` presentations on the same source state. Native replay and independent successor audit verified delivery to tick 153,600. Population was 356, culture 15, health 68, treasury -3,754, stocks 0, food access 22, coverage 332, and farms 10. Victory remains false. Across these three one-state order comparisons, the selected root did not change. Run: `runs/tarraco/2026-12-25/20261225T031134.880018Z_native-order-successor_0514cf53/`; forecast replay: `runs/tarraco/2026-12-25/20261225T031222.153097Z_native-order-forecast-replay_2b79d3cb/`; native replay: `runs/tarraco/2026-12-25/20261225T031902.899184Z_native-successor-replay_54db3bae/`.


D293 rebranched from the identical D252 checkpoint with `--omit-recent-history`, preserving the native candidate order. All eight roots forecast and independently replayed the 4,800-tick horizon. The schema-valid response selected `send_generous_gift`, unlike the `adjust_tax_up` selected by D270, D286, and D292 with recent history present. Native replay and independent successor audit verified delivery to tick 153,600. Population was 356, culture 15, health 68, treasury -3,756, stocks 0, food access 22, coverage 332, farms 10, and personal savings 15 (versus 83 on the tax branch). This one-state ablation changed the selected action but did not improve population or culture and reduced personal savings. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T032401.905312Z_native-order-successor_58b475b4/`; forecast replay: `runs/tarraco/2026-12-25/20261225T032448.639622Z_native-order-forecast-replay_910a28a2/`; native replay: `runs/tarraco/2026-12-25/20261225T033124.256479Z_native-successor-replay_91ffdb68/`.


D294 continued from D293 with recent history still omitted. Its six legal roots and independent forecast replay passed the full 4,800-tick horizon. The schema-valid response selected `adjust_wages_down`. Native replay and independent successor audit verified delivery to tick 154,400. Population was 344, culture 15, health 70, treasury -3,838, stocks 0, food access 22, coverage 197, farms 10, and personal savings 23. Victory remains false; the next action did not produce culture progress or a solvent treasury. Run: `runs/tarraco/2026-12-25/20261225T033624.730272Z_native-order-successor_20ed52a0/`; forecast replay: `runs/tarraco/2026-12-25/20261225T033709.566332Z_native-order-forecast-replay_c70834ae/`; native replay: `runs/tarraco/2026-12-25/20261225T034221.586540Z_native-successor-replay_6e50c56f/`.


D295 continued from D294 with recent history omitted. Seven legal roots and their independent forecast replay passed 4,800 ticks. The schema-valid response selected `send_modest_gift`; native replay and independent successor audit verified delivery to tick 155,200. Population was 344, culture 15, health 72, treasury -3,920, stocks 0, food access 22, coverage 327, farms 10, and personal savings 9. Victory remains false. The gift produced no culture or favor gain in this endpoint and reduced savings further. Run: `runs/tarraco/2026-12-25/20261225T034707.645141Z_native-order-successor_f69544da/`; forecast replay: `runs/tarraco/2026-12-25/20261225T034753.391669Z_native-order-forecast-replay_182ffb4e/`; native replay: `runs/tarraco/2026-12-25/20261225T035351.954228Z_native-successor-replay_30791990/`.


D296 continued from D295 with recent history omitted. Six legal roots and independent forecast replay passed the 4,800-tick horizon. The schema-valid response selected `adjust_wages_down` again; native replay and independent successor audit verified delivery to tick 156,000. Population was 344, culture 15, health 74, treasury -4,002, stocks 0, food access 22, coverage 344, farms 10, and personal savings 17. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T035836.390337Z_native-order-successor_0ef6207a/`; forecast replay: `runs/tarraco/2026-12-25/20261225T035921.499019Z_native-order-forecast-replay_737ac7a7/`; native replay: `runs/tarraco/2026-12-25/20261225T040446.979578Z_native-successor-replay_99c16977/`.


D297 continued from D296 with recent history omitted. Six legal roots and independent forecast replay passed the 4,800-tick horizon. The schema-valid response selected `adjust_wages_down` again; native replay and independent successor audit verified delivery to tick 156,800. Population fell to 339, culture stayed at 15, health rose to 76, treasury fell to -4,082, stocks stayed at 0, food access stayed at 22, coverage fell to 329, farms stayed at 10, and personal savings rose to 25. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T040925.369007Z_native-order-successor_1fe8adb3/`; forecast replay: `runs/tarraco/2026-12-25/20261225T041010.310862Z_native-order-forecast-replay_3f0b4fa9/`; native replay: `runs/tarraco/2026-12-25/20261225T041525.764193Z_native-successor-replay_f493c09d/`.


D298 continued from D297 with recent history omitted. Seven legal roots and independent forecast replay passed the 4,800-tick horizon. The schema-valid response selected `send_modest_gift`; native replay and independent successor audit verified delivery to tick 157,600. Population fell to 334, culture stayed at 15, health rose to 78, treasury fell to -4,163, stocks stayed at 0, food access stayed at 22, coverage fell to 194, farms stayed at 10, and personal savings was 10. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T042009.110858Z_native-order-successor_2b0ecab3/`; forecast replay: `runs/tarraco/2026-12-25/20261225T042055.512219Z_native-order-forecast-replay_03822731/`; native replay: `runs/tarraco/2026-12-25/20261225T042656.192405Z_native-successor-replay_2f145aba/`.


D299 continued from D298 with recent history omitted. Six legal roots and independent forecast replay passed the full 4,800-tick horizon. The schema-valid response selected `adjust_wages_down` again; native replay and independent successor audit verified delivery to tick 158,400. Population fell to 327, culture stayed at 15, health rose to 80, treasury fell to -4,243, stocks stayed at 0, food access stayed at 22, coverage fell to 283, farms stayed at 10, and personal savings was 18. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T043141.532043Z_native-order-successor_47814a3f/`; forecast replay: `runs/tarraco/2026-12-25/20261225T043228.052455Z_native-order-forecast-replay_55654034/`; native replay: `runs/tarraco/2026-12-25/20261225T043747.710689Z_native-successor-replay_4734d967/`.


D300 continued from D299 with recent history omitted. Six legal roots and independent forecast replay passed the 4,800-tick horizon. The schema-valid response selected `adjust_wages_down` again; native replay and independent successor audit verified delivery to tick 159,200. Population held at 327, culture at 15, health rose to 82, treasury fell to -4,321, stocks stayed at 0, food access stayed at 22, coverage rose to 322, farms stayed at 10, and personal savings rose to 26. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T044228.047151Z_native-order-successor_8cff4f12/`; forecast replay: `runs/tarraco/2026-12-25/20261225T044313.626267Z_native-order-forecast-replay_c7135861/`; native replay: `runs/tarraco/2026-12-25/20261225T044840.665380Z_native-successor-replay_572f6f0f/`.


D301 continued from D300 with recent history omitted. Seven legal roots and independent forecast replay passed the 4,800-tick horizon. The schema-valid response selected `send_modest_gift`; native replay and independent successor audit verified delivery to tick 160,000. Population stayed at 327, culture at 15, health rose to 84, treasury fell to -4,400, stocks stayed at 0, food access stayed at 22, coverage fell to 307, farms stayed at 10, and personal savings was 11. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T045325.504578Z_native-order-successor_fbbf09c1/`; forecast replay: `runs/tarraco/2026-12-25/20261225T045412.692376Z_native-order-forecast-replay_3ec9d873/`; native replay: `runs/tarraco/2026-12-25/20261225T050017.568278Z_native-successor-replay_3542235a/`.


D302 continued from D301 with recent history omitted. Six legal roots and independent forecast replay passed the full 4,800-tick horizon. The schema-valid response selected `adjust_wages_down` for a third consecutive decision; native replay and independent successor audit verified delivery to tick 160,800. Population stayed at 327, culture at 15, health rose to 86, treasury fell to -4,478, stocks stayed at 0, food access stayed at 22, coverage rose to 315, farms stayed at 10, and personal savings was 19. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T050505.032893Z_native-order-successor_d2392315/`; forecast replay: `runs/tarraco/2026-12-25/20261225T050551.015507Z_native-order-forecast-replay_f1756fee/`; native replay: `runs/tarraco/2026-12-25/20261225T051117.698607Z_native-successor-replay_990978e1/`.


D303 continued from D302 with recent history omitted. Six legal roots and independent forecast replay passed the 4,800-tick horizon. The schema-valid response selected `adjust_tax_down`, changing from the prior wage-cut/gift cycle. Native replay and independent successor audit verified delivery to tick 161,600. Population stayed at 327, culture at 15, health rose to 88, treasury fell to -4,558, stocks stayed at 0, food access stayed at 22, coverage fell to 187, farms stayed at 10, personal savings was 27, and yearly collected denarii was 8. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T051601.339166Z_native-order-successor_60ea756c/`; forecast replay: `runs/tarraco/2026-12-25/20261225T051647.673290Z_native-order-forecast-replay_1563eaff/`; native replay: `runs/tarraco/2026-12-25/20261225T052212.400260Z_native-successor-replay_4df076f9/`.


D304 continued from D303 with recent history omitted. Six legal roots and independent forecast replay passed the full 4,800-tick horizon. The schema-valid response selected `send_modest_gift`; native replay and independent successor audit verified delivery to tick 162,400. Population stayed at 327, culture at 15, health rose to 90, treasury fell to -4,639, stocks stayed at 0, food access stayed at 22, coverage rose to 283, farms fell to 0, and personal savings was 12. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T052656.198363Z_native-order-successor_58a1edf3/`; forecast replay: `runs/tarraco/2026-12-25/20261225T052742.213232Z_native-order-forecast-replay_982965c2/`; native replay: `runs/tarraco/2026-12-25/20261225T053313.755310Z_native-successor-replay_5d9f948e/`.


D305 continued from D304 with recent history omitted. Five legal roots and independent forecast replay passed the 4,800-tick horizon. The schema-valid response selected `adjust_wages_up`; native replay and independent successor audit verified delivery to tick 163,200. Population rose from 327 to 329, culture stayed at 15, health rose to 92, treasury fell to -4,720, stocks stayed at 0, food access stayed at 22, coverage rose to 329, farms stayed at 10, and personal savings was 20. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T053801.173653Z_native-order-successor_51c3b3c3/`; forecast replay: `runs/tarraco/2026-12-25/20261225T053844.731635Z_native-order-forecast-replay_20e9f967/`; native replay: `runs/tarraco/2026-12-25/20261225T054324.879825Z_native-successor-replay_3eb27a70/`.


D306 continued from D305 with recent history omitted. Five legal roots and independent forecast replay passed the full 4,800-tick horizon. The schema-valid response selected `adjust_wages_up` again; native replay and independent successor audit verified delivery to tick 164,000. Population stayed at 329, culture at 15, health rose to 94, treasury fell to -4,805, stocks stayed at 0, food access stayed at 22, coverage fell to 307, farms stayed at 10, and personal savings was 28. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T054805.925300Z_native-order-successor_bebaa3e6/`; forecast replay: `runs/tarraco/2026-12-25/20261225T054849.248872Z_native-order-forecast-replay_ec379435/`; native replay: `runs/tarraco/2026-12-25/20261225T055331.276586Z_native-successor-replay_31d20d25/`.


D307 continued from D306 with recent history omitted. Six legal roots and independent forecast replay passed the full 4,800-tick horizon. The schema-valid response selected `send_modest_gift`; native replay and independent successor audit verified delivery to tick 164,800. Population stayed at 329, culture at 15, health rose to 94, treasury fell to -4,890, stocks stayed at 0, food access stayed at 22, coverage fell to 283, farms fell to 0, and personal savings was 13. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T055819.636591Z_native-order-successor_24e853da/`; forecast replay: `runs/tarraco/2026-12-25/20261225T055902.434076Z_native-order-forecast-replay_d5c22411/`; native replay: `runs/tarraco/2026-12-25/20261225T060425.185092Z_native-successor-replay_852468b7/`.


D308 continued from D307 with recent history omitted. Five legal roots and independent forecast replay passed the full 4,800-tick horizon. The schema-valid response selected `adjust_wages_up` again; native replay and independent successor audit verified delivery to tick 165,600. Population fell to 322, culture stayed at 15, health rose to 96, treasury fell to -4,977, stocks stayed at 0, food access stayed at 22, coverage fell to 216, farms stayed at 0, and personal savings was 21. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T060909.120570Z_native-order-successor_160a4781/`; forecast replay: `runs/tarraco/2026-12-25/20261225T060951.282017Z_native-order-forecast-replay_79f0a82b/`; native replay: `runs/tarraco/2026-12-25/20261225T061431.129404Z_native-successor-replay_edf23180/`.


D309 continued from D308 with recent history omitted. Four legal roots passed independent forecast replay and all ended at the predicted campaign defeat tick 166,183, 583 ticks into the interval. The first model attempt timed out without a response; after Ollama unloaded, a retry returned a schema-valid `adjust_wages_down` choice. Native replay independently verified the recorded 583-tick sequence and terminal defeat, with population 260 and treasury -4,977. The standard successor audit did not certify this as a completed delivery because the runner correctly marked the early terminal interval as an error; no 800-tick successor delivery was claimed. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T063214.873394Z_native-order-successor_2f753113/`; forecast replay: `runs/tarraco/2026-12-25/20261225T063255.644785Z_native-order-forecast-replay_9ec13054/`; native replay: `runs/tarraco/2026-12-25/20261225T063724.246057Z_native-successor-replay_61d498c9/`.


D310 rebranched from the audited D291 endpoint at tick 157,600, with recent history retained. Eight legal roots independently replayed the full 4,800-tick forecast horizon. The schema-valid response selected `landscape_district_3`; independent native replay and successor audit verified 800 delivered ticks to tick 158,400. Population stayed at 327, culture at 15, health was 80, treasury fell from -4,142 to -4,269, food stocks stayed at 0, and personal savings rose to 131. Victory remains false. This branch has not yet reached D309's terminal time. Run: `runs/tarraco/2026-12-25/20261225T064153.236464Z_native-order-successor_5790b48f/`; forecast replay: `runs/tarraco/2026-12-25/20261225T064241.844317Z_native-order-forecast-replay_e810c208/`; native replay: `runs/tarraco/2026-12-25/20261225T064953.674550Z_native-successor-replay_fa05193b/`.


D311 continued from D310. Eight legal roots independently replayed the full 4,800-tick forecast horizon. The schema-valid response selected `adjust_tax_down`; independent native replay and successor audit verified 800 delivered ticks to tick 159,200. Population stayed at 327, culture stayed at 15, health rose to 82, treasury fell from -4,269 to -4,346, coverage rose to 322, and personal savings rose from 131 to 139. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T065454.489225Z_native-order-successor_934dbb9f/`; forecast replay: `runs/tarraco/2026-12-25/20261225T065542.174974Z_native-order-forecast-replay_7e8e6c29/`; native replay: `runs/tarraco/2026-12-25/20261225T070307.222415Z_native-successor-replay_84164665/`.


D312 continued from D311. Eight legal roots independently replayed the full 4,800-tick forecast horizon. The schema-valid response again selected `adjust_tax_down`; independent native replay and successor audit verified 800 delivered ticks to tick 160,000. Population stayed at 327, culture stayed at 15, health rose to 84, treasury fell from -4,346 to -4,426, coverage was 307, and personal savings rose from 139 to 147. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T070758.212226Z_native-order-successor_9ae0dd75/`; forecast replay: `runs/tarraco/2026-12-25/20261225T070848.871467Z_native-order-forecast-replay_9129559e/`; native replay: `runs/tarraco/2026-12-25/20261225T071558.340781Z_native-successor-replay_16501900/`.


D313 continued from D312. Eight legal roots independently replayed the full 4,800-tick forecast horizon. The schema-valid response selected `adjust_tax_down` for a third consecutive decision; independent native replay and successor audit verified 800 delivered ticks to tick 160,800. Population stayed at 327, culture stayed at 15, health rose to 86, treasury fell from -4,426 to -4,508, coverage rose to 315, and personal savings rose from 147 to 155. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T072049.105046Z_native-order-successor_44297eb4/`; forecast replay: `runs/tarraco/2026-12-25/20261225T072137.731691Z_native-order-forecast-replay_3eaf4bbb/`; native replay: `runs/tarraco/2026-12-25/20261225T072904.128961Z_native-successor-replay_af0184f5/`.


D314 continued from D313. Eight legal roots independently replayed the full 4,800-tick forecast horizon. The schema-valid response selected `adjust_tax_down` for a fourth consecutive decision; independent native replay and successor audit verified 800 delivered ticks to tick 161,600. Population stayed at 327, culture stayed at 15, health rose to 88, treasury fell from -4,508 to -4,594, coverage fell to 187, and personal savings rose from 155 to 163. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T073353.996485Z_native-order-successor_6d84f5bf/`; forecast replay: `runs/tarraco/2026-12-25/20261225T073445.615634Z_native-order-forecast-replay_9890e8cd/`; native replay: `runs/tarraco/2026-12-25/20261225T074211.396038Z_native-successor-replay_07c127b3/`.


D315 continued from D314. Eight legal roots independently replayed the full 4,800-tick forecast horizon. The schema-valid response selected `adjust_tax_down` for a fifth consecutive decision; independent native replay and successor audit verified 800 delivered ticks to tick 162,400. Population stayed at 327, culture stayed at 15, health rose to 90, treasury fell from -4,594 to -4,681, coverage rose to 283, and personal savings rose from 163 to 171. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T074700.622018Z_native-order-successor_63a87fe4/`; forecast replay: `runs/tarraco/2026-12-25/20261225T074748.049490Z_native-order-forecast-replay_12e027a4/`; native replay: `runs/tarraco/2026-12-25/20261225T075505.413008Z_native-successor-replay_8f924640/`.


D316 continued from D315. Eight legal roots independently replayed the full 4,800-tick forecast horizon. The schema-valid response selected `adjust_tax_down` for a sixth consecutive decision; independent native replay and successor audit verified 800 delivered ticks to tick 163,200. Population rose from 327 to 329, culture stayed at 15, health rose to 92, treasury fell from -4,681 to -4,768, coverage rose to 329, and personal savings rose from 171 to 179. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T075955.022596Z_native-order-successor_b2138381/`; forecast replay: `runs/tarraco/2026-12-25/20261225T080040.529000Z_native-order-forecast-replay_817732a7/`; native replay: `runs/tarraco/2026-12-25/20261225T080755.153750Z_native-successor-replay_508dd677/`.


D317 continued from D316. Eight legal roots independently replayed the full 4,800-tick forecast horizon. The schema-valid response selected `adjust_tax_down` for a seventh consecutive decision; independent native replay and successor audit verified 800 delivered ticks to tick 164,000. Population stayed at 329, culture stayed at 15, health rose to 94, treasury fell from -4,768 to -4,859, coverage fell to 307, and personal savings rose from 179 to 187. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T081241.910789Z_native-order-successor_8d3f9d76/`; forecast replay: `runs/tarraco/2026-12-25/20261225T081326.340092Z_native-order-forecast-replay_2ba8e469/`; native replay: `runs/tarraco/2026-12-25/20261225T082039.589266Z_native-successor-replay_60e702e8/`.


D318 continued from D317. Seven legal roots independently replayed the full 4,800-tick forecast horizon. The schema-valid response switched from `adjust_tax_down` to `adjust_wages_down`; independent native replay and successor audit verified 800 delivered ticks to tick 164,800. Population stayed at 329, culture stayed at 15, health stayed at 94, treasury fell from -4,859 to -4,947, coverage fell to 283, and personal savings rose from 187 to 195. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T082529.007330Z_native-order-successor_fb276d09/`; forecast replay: `runs/tarraco/2026-12-25/20261225T082611.368209Z_native-order-forecast-replay_c45c1d24/`; native replay: `runs/tarraco/2026-12-25/20261225T083235.735928Z_native-successor-replay_406f6835/`.


D319 continued from D318. Seven legal roots independently replayed and all reached bankruptcy at tick 165,442, 642 ticks into the interval. The schema-valid response selected `adjust_wages_down`; native replay and the successor evidence audit verified the observed terminal. The runner status remains `error` because the interval ended before 800 ticks, so this is recorded as a forecast-matched bankruptcy, not a completed delivery. At terminal, population was 322, culture 15, treasury -5,027, health 96, and personal savings 195. Run: `runs/tarraco/2026-12-25/20261225T083728.935436Z_native-order-successor_525a60ba/`; forecast replay: `runs/tarraco/2026-12-25/20261225T083810.222753Z_native-order-forecast-replay_527d0d61/`; native replay: `runs/tarraco/2026-12-25/20261225T084443.663113Z_native-successor-replay_a0dff874/`.


D320 rebranched from the audited D291 endpoint at tick 157,600, with recent history omitted. Eight legal roots independently replayed the full 4,800-tick forecast horizon. Against D310's history-retained choice of `landscape_district_3` from the same base, the schema-valid response selected `send_generous_gift`; native replay and successor audit verified 800 ticks to 158,400. Population stayed at 327, culture at 15, favor rose to 5, treasury fell to -4,220, health was 80, and personal savings were 51. This paired rebranch shows that omitting recent history changed the selected candidate; it does not establish that the gift improves campaign outcomes. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T084924.306161Z_native-order-successor_c67781e4/`; forecast replay: `runs/tarraco/2026-12-25/20261225T085012.677374Z_native-order-forecast-replay_a504040b/`; native replay: `runs/tarraco/2026-12-25/20261225T085728.609093Z_native-successor-replay_0e758fb8/`.


D321 continued from D320 with recent history omitted. Seven legal roots independently replayed the full 4,800-tick forecast horizon. The schema-valid response selected `send_modest_gift`; native replay and successor audit verified 800 ticks to 159,200. Population stayed at 327, culture stayed at 15, favor rose to 6, treasury fell to -4,295, health was 82, and personal savings were 33. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T090219.187612Z_native-order-successor_a1c28021/`; forecast replay: `runs/tarraco/2026-12-25/20261225T090306.809156Z_native-order-forecast-replay_dffc5ab4/`; native replay: `runs/tarraco/2026-12-25/20261225T090937.622944Z_native-successor-replay_b14e5b56/`.


D322 continued from D321 with recent history omitted. Seven legal roots independently replayed the full 4,800-tick forecast horizon. The schema-valid response again selected `send_modest_gift`; native replay and successor audit verified 800 ticks to 160,000. Population stayed at 327, culture stayed at 15, favor stayed at 6, treasury fell to -4,372, health rose to 84, coverage was 307, and personal savings fell to 17. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T091416.938089Z_native-order-successor_9490059a/`; forecast replay: `runs/tarraco/2026-12-25/20261225T091504.531095Z_native-order-forecast-replay_c3783d98/`; native replay: `runs/tarraco/2026-12-25/20261225T092125.720612Z_native-successor-replay_8b330665/`.


D323 continued from D322 with recent history omitted. Six legal roots independently replayed the full 4,800-tick forecast horizon. The schema-valid response selected `adjust_wages_down`; native replay and successor audit verified 800 ticks to 160,800. Population stayed at 327, culture stayed at 15, favor stayed at 6, treasury fell to -4,446, health rose to 86, coverage rose to 315, and personal savings rose to 25. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T092614.358498Z_native-order-successor_f9b2fec1/`; forecast replay: `runs/tarraco/2026-12-25/20261225T092700.664467Z_native-order-forecast-replay_975f3e05/`; native replay: `runs/tarraco/2026-12-25/20261225T093233.212479Z_native-successor-replay_9077f168/`.


D324 continued from D323 with recent history omitted. Seven legal roots independently replayed the full 4,800-tick forecast horizon. The schema-valid response selected `send_modest_gift` again; native replay and successor audit verified 800 ticks to 161,600. Population stayed at 327, culture stayed at 15, favor stayed at 6, treasury fell to -4,526, health rose to 88, coverage fell to 187, and personal savings fell to 10. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T093914.253647Z_native-order-successor_032105f1/`; forecast replay: `runs/tarraco/2026-12-25/20261225T094001.863399Z_native-order-forecast-replay_33c4777f/`; native replay: `runs/tarraco/2026-12-25/20261225T094624.911346Z_native-successor-replay_04e17c90/`.


D325 continued from D324 with recent history omitted. Six legal roots independently replayed the full 4,800-tick forecast horizon. The schema-valid response selected `adjust_tax_up`; native replay and successor audit verified 800 ticks to 162,400. Population stayed at 327, culture stayed at 15, favor stayed at 6, treasury fell to -4,603, health rose to 90, coverage rose to 283, and personal savings rose to 18. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T095107.807826Z_native-order-successor_6b0136a7/`; forecast replay: `runs/tarraco/2026-12-25/20261225T095153.875807Z_native-order-forecast-replay_900e5507/`; native replay: `runs/tarraco/2026-12-25/20261225T095729.615999Z_native-successor-replay_2b878c81/`.


D326 continued from D325 with recent history omitted. Six legal roots independently replayed the full 4,800-tick forecast horizon. The schema-valid response again selected `adjust_tax_up`; native replay and successor audit verified 800 ticks to 163,200. Population rose from 327 to 329, culture stayed at 15, favor was 0, treasury fell to -4,675, health rose to 92, coverage was 329, and personal savings rose to 26. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T100216.089618Z_native-order-successor_490cf4bb/`; forecast replay: `runs/tarraco/2026-12-25/20261225T100302.128472Z_native-order-forecast-replay_c7f5325e/`; native replay: `runs/tarraco/2026-12-25/20261225T100840.798064Z_native-successor-replay_436105a3/`.


D327 continued from D326 with recent history omitted. Seven legal roots independently replayed the full 4,800-tick forecast horizon. The schema-valid response selected `send_modest_gift`; native replay and successor audit verified 800 ticks to 164,000. Population stayed at 329, culture stayed at 15, favor was 0, treasury fell to -4,750, health rose to 94, coverage fell to 307, and personal savings fell to 11. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T101329.492080Z_native-order-successor_1f7462d6/`; forecast replay: `runs/tarraco/2026-12-25/20261225T101415.211806Z_native-order-forecast-replay_19daedb4/`; native replay: `runs/tarraco/2026-12-25/20261225T102040.297215Z_native-successor-replay_c1903784/`.


D328 continued from D327 with recent history omitted. Six legal roots independently replayed the full 4,800-tick forecast horizon. The schema-valid response selected `adjust_tax_up`; native replay and successor audit verified 800 ticks to 164,800. Population stayed at 329, culture stayed at 15, favor was 0, treasury fell to -4,823, health stayed at 94, coverage was 283, and personal savings rose to 19. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T102527.478555Z_native-order-successor_0bd10d4e/`; forecast replay: `runs/tarraco/2026-12-25/20261225T102611.264849Z_native-order-forecast-replay_1b6e5ac7/`; native replay: `runs/tarraco/2026-12-25/20261225T103147.782633Z_native-successor-replay_47ed2c67/`.


D329 continued from D328 with recent history omitted. Six legal roots independently replayed the full 4,800-tick forecast horizon. The schema-valid response selected `adjust_tax_up` again; native replay and successor audit verified 800 ticks to 165,600. Population fell from 329 to 322, culture stayed at 15, favor was 0, treasury fell from -4,823 to -4,901, health rose to 96, coverage fell to 216, and personal savings rose to 27. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T103631.688598Z_native-order-successor_0ff40029/`; forecast replay: `runs/tarraco/2026-12-25/20261225T103714.345178Z_native-order-forecast-replay_0a15cef0/`; native replay: `runs/tarraco/2026-12-25/20261225T104306.311740Z_native-successor-replay_7420366d/`.


D330 continued from D329 with recent history omitted. Seven legal roots independently replayed and all reached campaign defeat at tick 166,183, 583 ticks into the interval. The schema-valid response selected `send_modest_gift`; independent native replay verified the observed defeat. The successor audit did not certify this as a completed delivery because the runner status is `error` on early terminal; no 800-tick delivery is claimed. At defeat, population was 260. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T104735.258931Z_native-order-successor_40d01cfa/`; forecast replay: `runs/tarraco/2026-12-25/20261225T104816.690525Z_native-order-forecast-replay_6d411253/`; native replay: `runs/tarraco/2026-12-25/20261225T105451.665159Z_native-successor-replay_22cb0aa3/`.


D331 rebranched from audited D291 at tick 157,600 with recent history retained and `rotate_half` presentation order. Eight legal roots independently replayed the full 4,800-tick forecast horizon. The schema-valid response selected `adjust_tax_up`; native replay and successor audit verified 800 ticks to 158,400. From the same base and history, D310's native presentation selected `landscape_district_3`; this ordering change selected a tax action instead. Population stayed at 327, culture at 15, health was 80, treasury fell to -4,218, and personal savings were 131. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T105924.607857Z_native-order-successor_d79ba87d/`; forecast replay: `runs/tarraco/2026-12-25/20261225T110012.767122Z_native-order-forecast-replay_e37334f9/`; native replay: `runs/tarraco/2026-12-25/20261225T110721.030789Z_native-successor-replay_59516d14/`.


D332 continued D331 with the same recent history and `rotate_half` order. Eight legal roots independently replayed the full 4,800-tick horizon. The schema-valid response again selected `adjust_tax_up`; native replay and successor audit verified 800 ticks to 159,200. Population stayed at 327, culture at 15, health rose to 82, treasury fell from -4,218 to -4,290, and personal savings rose from 131 to 139. This is a second consecutive selection of the same tax root under the rotated presentation; it does not establish whole-policy improvement. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T111216.797401Z_native-order-successor_e3ade01b/`; forecast replay: `runs/tarraco/2026-12-25/20261225T111305.683265Z_native-order-forecast-replay_1f1e7418/`; native replay: `runs/tarraco/2026-12-25/20261225T112033.028457Z_native-successor-replay_837bdf73/`.


D333 continued D332 with recent history retained and `rotate_half` order. All eight legal roots passed independent 4,800-tick replay. The schema-valid response selected `adjust_tax_up` for a third consecutive decision; native replay and successor audit verified 800 ticks to 160,000. Population stayed at 327, culture at 15, health rose to 84, treasury fell from -4,290 to -4,361, personal savings rose from 139 to 147, and covered population fell from 322 to 307. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T112512.262582Z_native-order-successor_4f61a9bc/`; forecast replay: `runs/tarraco/2026-12-25/20261225T112600.691793Z_native-order-forecast-replay_0741e9f1/`; native replay: `runs/tarraco/2026-12-25/20261225T113323.734049Z_native-successor-replay_9ecde59c/`.


D334 continued D333 with recent history retained and `rotate_half` order. All eight legal roots passed independent 4,800-tick replay. The schema-valid response selected `adjust_tax_up` for a fourth consecutive decision; native replay and successor audit verified 800 ticks to 160,800. Population stayed at 327, culture at 15, health rose to 86, treasury fell from -4,361 to -4,431, personal savings rose from 147 to 155, and covered population rose to 315. Victory remains false. One earlier D334 attempt stopped at preflight because the preceding Ollama model was still resident; it issued zero model calls and no actions. After the model unloaded, the retry passed. Run: `runs/tarraco/2026-12-25/20261225T113816.358422Z_native-order-successor_4eb42293/`; forecast replay: `runs/tarraco/2026-12-25/20261225T113907.213678Z_native-order-forecast-replay_69c437cc/`; native replay: `runs/tarraco/2026-12-25/20261225T114632.137231Z_native-successor-replay_6dce9573/`.


D335 continued D334 with recent history retained and `rotate_half` order. All eight legal roots passed independent 4,800-tick replay. The schema-valid response selected `adjust_tax_up` for a fifth consecutive decision; native replay and successor audit verified 800 ticks to 161,600. Population stayed at 327, culture at 15, health rose to 88, treasury fell from -4,431 to -4,509, personal savings rose from 155 to 163, and covered population plunged from 315 to 187. This is a sharp deterioration in that service-coverage metric during a repeated tax-increase sequence; it does not establish that the tax actions caused the change. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T115125.536763Z_native-order-successor_7afd7901/`; forecast replay: `runs/tarraco/2026-12-25/20261225T115214.335730Z_native-order-forecast-replay_a44e3b8c/`; native replay: `runs/tarraco/2026-12-25/20261225T115955.865772Z_native-successor-replay_ff8f2c57/`.


D336 continued D335 with recent history retained and native candidate order. All eight legal roots independently replayed to campaign defeat at tick 166,183, 4,583 ticks after the base; this includes `landscape_district_3`, both tax changes, both wage changes, both gifts, and wait. The schema-valid response selected `landscape_district_3`, changing from D335's `adjust_tax_up` under `rotate_half`; native replay and successor audit verified the delivered 800 ticks to 162,400. Population stayed at 327, culture at 15, health rose to 90, treasury fell from -4,509 to -4,633, savings rose to 171, and covered population rose to 283. The delivery itself did not reach the forecast terminal. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T120453.262645Z_native-order-successor_c6414d76/`; forecast replay: `runs/tarraco/2026-12-25/20261225T120542.880540Z_native-order-forecast-replay_98036855/`; native replay: `runs/tarraco/2026-12-25/20261225T121307.635373Z_native-successor-replay_c3cc5d6d/`.


D337 continued D336 with recent history retained and native candidate order. All eight legal roots again independently replayed to campaign defeat at tick 166,183, now 3,783 ticks after the base. The schema-valid response selected `adjust_tax_down`; native replay and successor audit verified 800 ticks to 163,200. Population rose to 329, culture stayed at 15, health rose to 92, treasury fell from -4,633 to -4,703, personal savings rose from 171 to 179, and covered population reached 329. Native-order decisions D336 and D337 selected landscaping and then tax down, after D335's tax up under `rotate_half`; this small sequence shows order-sensitive choices, not a reliable policy improvement. The delivery itself did not reach the forecast terminal. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T121807.637256Z_native-order-successor_9dcb6462/`; forecast replay: `runs/tarraco/2026-12-25/20261225T121855.953665Z_native-order-forecast-replay_63df69c1/`; native replay: `runs/tarraco/2026-12-25/20261225T122611.873090Z_native-successor-replay_d8ca6351/`.


D338 continued D337 with recent history retained and native candidate order. All eight legal roots again independently replayed to campaign defeat at tick 166,183, now 2,983 ticks after the base. The schema-valid response again selected `adjust_tax_down`; native replay and successor audit verified 800 ticks to 164,000. Population stayed at 329, culture at 15, health rose to 94, treasury fell from -4,703 to -4,778, personal savings rose from 179 to 187, and covered population fell from 329 to 307. The native-order choice repeated, but campaign victory remains false and all roots still forecast the same terminal. Run: `runs/tarraco/2026-12-25/20261225T123106.923516Z_native-order-successor_15cc936a/`; forecast replay: `runs/tarraco/2026-12-25/20261225T123153.433603Z_native-order-forecast-replay_656e7ecb/`; native replay: `runs/tarraco/2026-12-25/20261225T123909.686279Z_native-successor-replay_c8cd759f/`.


D339 continued D338 with recent history retained and native candidate order. All eight legal roots again independently replayed to campaign defeat at tick 166,183, now 2,183 ticks after the base. The schema-valid response again selected `adjust_tax_down`; native replay and successor audit verified 800 ticks to 164,800. Population stayed at 329, culture at 15, health stayed at 94, treasury fell from -4,778 to -4,855, personal savings rose from 187 to 195, and covered population fell from 307 to 283. The tax-down choice repeated, but all roots still forecast the same terminal. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T124404.370199Z_native-order-successor_354b30d4/`; forecast replay: `runs/tarraco/2026-12-25/20261225T124449.819120Z_native-order-forecast-replay_9f213a89/`; native replay: `runs/tarraco/2026-12-25/20261225T125155.459455Z_native-successor-replay_d4e11f1e/`.


D340 continued D339 with recent history retained and native candidate order. All eight legal roots independently replayed to campaign defeat at tick 166,183, 1,383 ticks after the base. The schema-valid response again selected `adjust_tax_down`; native replay and successor audit verified 800 ticks to 165,600. Population fell from 329 to 322, culture stayed at 15, health rose to 96, treasury fell from -4,855 to -4,937, personal savings rose to 203, and covered population fell from 283 to 216. The delivered state remains short of the common forecast terminal by 583 ticks. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T125700.308964Z_native-order-successor_b7a77af9/`; forecast replay: `runs/tarraco/2026-12-25/20261225T125743.251450Z_native-order-forecast-replay_98c1fb25/`; native replay: `runs/tarraco/2026-12-25/20261225T130452.963368Z_native-successor-replay_170c27a2/`.


D341 continued D340 with native candidate order. All nine legal roots, including `send_lavish_gift`, independently forecast defeat at tick 166,183, 583 ticks after the base. The schema-valid response selected `adjust_tax_down`; the runner stopped at the forecast terminal and marked the interval as an error because it could not deliver 800 ticks. Native replay independently reproduced the action trace and final defeat at tick 166,183 with population 260 and victory state -1. No completed delivery is claimed, and the successor audit did not certify the early-terminal run. Run: `runs/tarraco/2026-12-25/20261225T130948.464311Z_native-order-successor_d7934b43/`; forecast replay: `runs/tarraco/2026-12-25/20261225T131031.233196Z_native-order-forecast-replay_b6492e35/`; native replay: `runs/tarraco/2026-12-25/20261225T131849.776498Z_native-successor-replay_71bb7d9d/`.


D342 rebranched from audited D291 at tick 157,600 with recent history retained and `rotate_one` order. Eight legal roots independently replayed the full 4,800-tick horizon. The schema-valid response selected `adjust_tax_up`, matching D331's `rotate_half` selection from the same base and history; D310's native order selected `landscape_district_3`. Native replay and successor audit verified 800 ticks to 158,400. The resulting population (327), culture (15), health (80), treasury (-4,218), savings (131), and coverage (283) match D331. The paired ordering results support a presentation-sensitive choice on this state, not general reliability or policy improvement. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T132445.872009Z_native-order-successor_a3877943/`; forecast replay: `runs/tarraco/2026-12-25/20261225T132534.662482Z_native-order-forecast-replay_cc182de5/`; native replay: `runs/tarraco/2026-12-25/20261225T133244.402888Z_native-successor-replay_b771c36d/`.


D343 continued D342 with recent history retained and `rotate_one` order. Eight legal roots independently replayed the full 4,800-tick horizon. The schema-valid response selected `adjust_tax_up`; native replay and successor audit verified 800 ticks to 159,200. The final population (327), culture (15), health (82), treasury (-4,290), savings (139), and coverage (322) exactly match D332, the parallel continuation from D331 under `rotate_half`. Across these two matched branches, the first two choices and resulting states agree under rotate-one and rotate-half. This is narrow paired evidence, not a whole-policy improvement. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T133738.121649Z_native-order-successor_c87c1a83/`; forecast replay: `runs/tarraco/2026-12-25/20261225T133827.242285Z_native-order-forecast-replay_2836b86b/`; native replay: `runs/tarraco/2026-12-25/20261225T134540.053094Z_native-successor-replay_7c399d35/`.


D344 continued D343 with recent history retained and `rotate_one` order. Eight legal roots independently replayed the full 4,800-tick horizon. The schema-valid response selected `adjust_tax_up` again; native replay and successor audit verified 800 ticks to 160,000. The final population (327), culture (15), health (84), treasury (-4,361), savings (147), and coverage (307) exactly match D333, the third delivery in the parallel `rotate_half` branch. D331-D333 and D342-D344 therefore match in their first three choices and resulting states across these two presentation orders. The paired sequence does not show a whole-policy improvement. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T135036.410183Z_native-order-successor_6e598a3b/`; forecast replay: `runs/tarraco/2026-12-25/20261225T135124.651648Z_native-order-forecast-replay_5a93c3fe/`; native replay: `runs/tarraco/2026-12-25/20261225T135836.321154Z_native-successor-replay_fb80d9f1/`.


D345 continued D344 with recent history retained and `rotate_one` order. Eight legal roots independently replayed the full 4,800-tick horizon. The schema-valid response selected `wait`; native replay and successor audit verified 800 ticks to 160,800. This is a paired contrast with D334: both start from the same D333/D344 state, while D334 selected `adjust_tax_up`. Their other delivered metrics match; D334 ended with an 11% tax rate and treasury -4,431, while D345 ended at 10% and treasury -4,432. Over this one interval the tax increase changed treasury by one denarius and the tax-rate field by one point, with no difference in population, health, or coverage. This is a single-state action comparison, not a general policy result. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T140331.280484Z_native-order-successor_5cd09ae4/`; forecast replay: `runs/tarraco/2026-12-25/20261225T140420.280038Z_native-order-forecast-replay_622cc28a/`; native replay: `runs/tarraco/2026-12-25/20261225T141134.765125Z_native-successor-replay_63fdd663/`.


D346 continued D345 with recent history retained and `rotate_one` order. Eight legal roots independently replayed the full 4,800-tick horizon. The schema-valid response selected `adjust_tax_up`; native replay and successor audit verified 800 ticks to 161,600. This endpoint matches D335 from the parallel `rotate_half` continuation in population (327), health (88), savings (163), and coverage (187); treasury is one denarius lower at -4,510, carrying forward the D345/D334 one-denarius paired difference. Thus D331-D335 and D342-D346 agree in their first three and fifth choices and nearly all resulting metrics, with D345's wait choice producing only a one-denarius separation from D334. This remains limited paired evidence, not a general policy result. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T141643.200970Z_native-order-successor_dcf54e58/`; forecast replay: `runs/tarraco/2026-12-25/20261225T141734.044211Z_native-order-forecast-replay_2a84cc54/`; native replay: `runs/tarraco/2026-12-25/20261225T142504.341186Z_native-successor-replay_2da54047/`.


D347 continued D346 with recent history retained and `rotate_one` order. All eight legal roots independently replayed to campaign defeat at tick 166,183, 4,583 ticks after the base. The schema-valid response selected `adjust_tax_up`; native replay and successor audit verified 800 ticks to 162,400. This is a near-matched comparison with D336 from the parallel `rotate_half` branch: the starting endpoints differ by one denarius, native order selected `landscape_district_3`, and rotate-one selected tax up. Both delivered states have population 327, health 90, coverage 283, and a 12% tax rate; D347's treasury was -4,585 versus D336's -4,633. Presentation order changed the selected root and short-run fiscal outcome on this near-matched state, but not the common terminal forecast or service metrics. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T143000.143965Z_native-order-successor_59597bc3/`; forecast replay: `runs/tarraco/2026-12-25/20261225T143048.968514Z_native-order-forecast-replay_30a243ac/`; native replay: `runs/tarraco/2026-12-25/20261225T143830.157566Z_native-successor-replay_2806d854/`.


D348 continued D347 with recent history retained and `rotate_one` order. All eight legal roots independently replayed to campaign defeat at tick 166,183, 3,783 ticks after the base. The schema-valid response selected `adjust_tax_up`; native replay and successor audit verified 800 ticks to 163,200. Population rose from 327 to 329, health from 90 to 92, and coverage from 283 to 329; treasury fell from -4,585 to -4,651, savings rose to 179, and the tax rate reached 13%. This is a strong one-interval recovery in the observed population and coverage metrics while finances worsened; it does not change the all-root terminal forecast. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T144317.912384Z_native-order-successor_1f81e006/`; forecast replay: `runs/tarraco/2026-12-25/20261225T144405.410972Z_native-order-forecast-replay_d3390329/`; native replay: `runs/tarraco/2026-12-25/20261225T145120.442780Z_native-successor-replay_ec9a228b/`.


D349 continued D348 with recent history retained and `rotate_one` order. All eight legal roots independently replayed to campaign defeat at tick 166,183, 2,983 ticks after the base. The schema-valid response selected `adjust_tax_up`; native replay and successor audit verified 800 ticks to 164,000. Population stayed at 329, health rose from 92 to 94, coverage fell from 329 to 307, treasury fell from -4,651 to -4,719, savings rose to 187, and the tax rate reached 14%. Health improved while service coverage and treasury declined; all roots still forecast the same terminal. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T145604.837310Z_native-order-successor_0b902fa1/`; forecast replay: `runs/tarraco/2026-12-25/20261225T145650.564020Z_native-order-forecast-replay_4792a1e7/`; native replay: `runs/tarraco/2026-12-25/20261225T150420.318734Z_native-successor-replay_f69b5048/`.


D350 continued from D349 at tick 164,000 with recent history retained and `rotate_one` order. All eight legal roots independently replayed 2,183 ticks to campaign defeat at tick 166,183. The model call did not return within the 170-second deadline: one API call, zero responses, zero accepted choices, and zero delivered policy ticks. The native replay independently verified the unchanged 164,000-tick endpoint, but the standard successor audit declined certification because the timed-out call had no response classification. This is a prompt-latency failure, not a delivered action or an observed campaign defeat. Run: `runs/tarraco/2026-12-25/20261225T151039.603790Z_native-order-successor_4ca70301/`; forecast replay: `runs/tarraco/2026-12-25/20261225T151134.175816Z_native-order-forecast-replay_f2443c66/`; native replay: `runs/tarraco/2026-12-25/20261225T152220.184031Z_native-successor-replay_bc593bf1/`.


D351 repeated the D349 decision state with recent-history text omitted and `rotate_one` order. All eight legal roots independently replayed 2,183 ticks to the same defeat forecast at tick 166,183. With the shorter prompt, the schema-valid model response selected `send_generous_gift`; native replay and successor audit verified delivery of 800 ticks to 164,800. Population stayed at 329 and health at 94, coverage fell to 283, treasury to -4,787, savings to 99, and favor rose to 5. Compared with D350, omitting recent-history text let the bounded call complete, but the selected action and one-interval outcomes do not establish a general prompt or policy improvement. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T152712.565385Z_native-order-successor_45a8dffd/`; forecast replay: `runs/tarraco/2026-12-25/20261225T152757.970183Z_native-order-forecast-replay_2c99b499/`; native replay: `runs/tarraco/2026-12-25/20261225T153517.039489Z_native-successor-replay_c19e90f0/`.


D352 continued D351 with recent history retained and `rotate_one` order. All eight legal roots independently replayed 1,383 ticks to campaign defeat at tick 166,183. The schema-valid response again selected `send_generous_gift`; native replay and successor audit verified 800 ticks to 165,600. Population fell from 329 to 322, health rose from 94 to 96, coverage fell from 283 to 216, treasury fell from -4,787 to -4,863, savings fell from 99 to 33, and favor rose from 5 to 8. D350's timeout did not recur with recent history present, so the D350/D351 timing contrast is inconclusive and does not support attributing the timeout to prompt length. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T153954.540514Z_native-order-successor_8a9d708f/`; forecast replay: `runs/tarraco/2026-12-25/20261225T154037.971930Z_native-order-forecast-replay_22e37fa7/`; native replay: `runs/tarraco/2026-12-25/20261225T154751.378498Z_native-successor-replay_e4975bbb/`.


D353 continued D352 at tick 165,600 with recent history retained and `rotate_one` order. The seven legal roots independently replayed 583 ticks to campaign defeat at tick 166,183. The schema-valid response selected `send_modest_gift`; native execution reached the forecasted defeat after 583 ticks, and native replay verified the terminal trace. The successor runner marked the interval as an error because it ended before the 800-tick delivery checkpoint, so the standard audit did not certify a completed decision. The branch ended with population 260 and victory false. This is a forecast-matched observed defeat, not an 800-tick delivery. Run: `runs/tarraco/2026-12-25/20261225T155244.256783Z_native-order-successor_2b4f126b/`; forecast replay: `runs/tarraco/2026-12-25/20261225T155325.978444Z_native-order-forecast-replay_7c4c521f/`; native replay: `runs/tarraco/2026-12-25/20261225T160010.311631Z_native-successor-replay_11576ec2/`.


D354 rebranched from D253 at tick 153,600 with `rotate_half` order. Eight legal roots independently replayed the full 4,800-tick horizon. The schema-valid response selected `adjust_tax_up`; native replay and successor audit verified 800 ticks to 154,400. This is a near-matched presentation-order comparison with D254, which started from the same D253 endpoint using `rotate_one` and selected `wait`. Both endpoints have population 344, health 70, and coverage 197; D354's treasury is -3,835 versus D254's -3,836. The order changed the selected action and treasury by one denarius on this state, with no difference in those population and service metrics. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T160544.590156Z_native-order-successor_fa297949/`; forecast replay: `runs/tarraco/2026-12-25/20261225T160631.373546Z_native-order-forecast-replay_c9246f74/`; native replay: `runs/tarraco/2026-12-25/20261225T161336.936273Z_native-successor-replay_f1e476a5/`.


D355 continued D354 with recent history retained and `rotate_half` order. Eight legal roots independently replayed the full 4,800-tick horizon. The schema-valid response again selected `adjust_tax_up`; native replay and successor audit verified delivery of 800 ticks to 155,200. Population stayed at 344, health rose to 72, coverage rose to 327, treasury fell to -3,913, and personal savings rose to 99. This is a near-matched follow-up to D255 from D254's endpoint: D255 selected `wait`, and the two endpoints match in population, health, and coverage; D355's treasury is four denarii higher, from starting treasuries one denarius apart. The small fiscal difference does not establish a general action advantage. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T161827.106807Z_native-order-successor_2d435c45/`; forecast replay: `runs/tarraco/2026-12-25/20261225T161914.421361Z_native-order-forecast-replay_178c32c0/`; native replay: `runs/tarraco/2026-12-25/20261225T162622.828788Z_native-successor-replay_2c73ccc0/`.


D356 continued D355 with recent history retained and `rotate_half` order. Eight legal roots independently replayed the full 4,800-tick horizon. The schema-valid response selected `adjust_tax_up` again; native replay and successor audit verified delivery of 800 ticks to 156,000. Population stayed at 344, health rose to 74, coverage rose to 344, treasury fell to -3,989, and personal savings rose to 107. This extends the rotate-half tax-up branch, with a short-run coverage recovery while treasury continues to decline. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T163100.307944Z_native-order-successor_8666e64d/`; forecast replay: `runs/tarraco/2026-12-25/20261225T163152.094863Z_native-order-forecast-replay_7b1d6b82/`; native replay: `runs/tarraco/2026-12-25/20261225T163907.967453Z_native-successor-replay_ffcdbd65/`.


D357 continued D356 with recent history retained and `rotate_half` order. Eight legal roots independently replayed the full 4,800-tick horizon. The schema-valid response selected `adjust_tax_up` for a third consecutive decision; native replay and successor audit verified delivery of 800 ticks to 156,800. Population fell from 344 to 339, health rose to 76, coverage fell from 344 to 329, treasury fell to -4,065, and savings rose to 115. The repeated tax choice continued to improve health while population, coverage, and treasury declined. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T164345.513470Z_native-order-successor_782aa787/`; forecast replay: `runs/tarraco/2026-12-25/20261225T164433.225421Z_native-order-forecast-replay_7e6fc822/`; native replay: `runs/tarraco/2026-12-25/20261225T165121.172225Z_native-successor-replay_eaabbc56/`.


D358 continued D357 with recent history retained and `rotate_half` order. Eight legal roots independently replayed the full 4,800-tick horizon. The schema-valid response selected `adjust_tax_up` for a fourth consecutive decision; native replay and successor audit verified delivery of 800 ticks to 157,600. Population fell to 334, health rose to 78, coverage fell to 194, treasury fell to -4,142, and savings rose to 123. D258 ended with the same population, health, and coverage but treasury -4,164 after a different action sequence. This is a close endpoint comparison, not evidence that one sequence is generally better. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T165631.016087Z_native-order-successor_f34aa81b/`; forecast replay: `runs/tarraco/2026-12-25/20261225T165719.384982Z_native-order-forecast-replay_a12a627b/`; native replay: `runs/tarraco/2026-12-25/20261225T170420.200646Z_native-successor-replay_80cb860d/`.


D359 continued D358 with recent history retained and `rotate_half` order. Eight legal roots independently replayed the full 4,800-tick horizon. The schema-valid response selected `adjust_tax_up` for a fifth consecutive decision; native replay and successor audit verified delivery of 800 ticks to 158,400. Population fell from 334 to 327, health rose to 80, coverage rose from 194 to 283, treasury fell to -4,218, and savings rose to 131. Across D355-D359, health improved while treasury declined on every delivery; the continuing coverage fluctuations do not yet offset the negative fiscal trend. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T170925.056931Z_native-order-successor_64049e3c/`; forecast replay: `runs/tarraco/2026-12-25/20261225T171013.791524Z_native-order-forecast-replay_8774d0ce/`; native replay: `runs/tarraco/2026-12-25/20261225T171705.332483Z_native-successor-replay_203f216c/`.


D360 continued D359 with recent history retained and `rotate_half` order. Eight legal roots independently replayed the full 4,800-tick horizon. The schema-valid response selected `adjust_tax_up` for a sixth consecutive decision; native replay and successor audit verified delivery of 800 ticks to 159,200. Population held at 327, health rose to 82, coverage rose to 322, treasury fell to -4,290, and savings rose to 139. Health and coverage improved in this interval while the treasury continued its steady decline. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T172211.809056Z_native-order-successor_70edca0a/`; forecast replay: `runs/tarraco/2026-12-25/20261225T172300.381468Z_native-order-forecast-replay_6067250c/`; native replay: `runs/tarraco/2026-12-25/20261225T172959.766230Z_native-successor-replay_d943591f/`.


D361 continued D360 with recent history retained and `rotate_half` order. Eight legal roots independently replayed the full 4,800-tick horizon. The schema-valid response selected `adjust_tax_up` for a seventh consecutive decision; native replay and successor audit verified delivery of 800 ticks to 160,000. Population held at 327, health rose to 84, coverage fell to 307, treasury fell to -4,361, and savings rose to 147. Across D355-D361, health rose steadily while treasury fell on every delivery; the latest coverage pullback accompanies a continued lack of victory progress. This sequence is evidence about one presentation-order path, not a general causal result or policy improvement. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T173531.960138Z_native-order-successor_7db59ce4/`; forecast replay: `runs/tarraco/2026-12-25/20261225T173623.610440Z_native-order-forecast-replay_6eabb124/`; native replay: `runs/tarraco/2026-12-25/20261225T174338.315374Z_native-successor-replay_d1becd1f/`.


D362 continued D361 with recent history retained and `rotate_half` order. Eight legal roots independently replayed the full 4,800-tick horizon. The schema-valid response selected `adjust_tax_up` for an eighth consecutive decision; native replay and successor audit verified delivery of 800 ticks to 160,800. Population held at 327, health rose to 86, coverage rose to 315, treasury fell to -4,431, savings rose to 155, and yearly collections rose to 89. This one path continues its health and treasury trends while showing a coverage recovery; victory remains false and policy improvement is not established. Run: `runs/tarraco/2026-12-25/20261225T174840.401224Z_native-order-successor_d982c0ff/`; forecast replay: `runs/tarraco/2026-12-25/20261225T174840.401224Z_native-order-successor_d982c0ff/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-25/20261225T175632.988938Z_native-successor-replay_06b6cb8c/`.

D363 continued D362 with recent history retained and `rotate_half` order. Eight legal roots independently replayed the full 4,800-tick horizon. The schema-valid response selected `adjust_tax_up` for a tenth consecutive decision; native replay and successor audit verified delivery of 800 ticks to 161,600. Population held at 327, health rose to 88, coverage fell from 315 to 187, treasury fell to -4,509, savings rose to 163, and yearly collections rose to 99. The sharp coverage decline alongside further health improvement is another mixed endpoint; the ongoing tax sequence has not improved the victory state, and this single path does not establish causality or policy improvement. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T180144.283124Z_native-order-successor_49961379/`; forecast replay: `runs/tarraco/2026-12-25/20261225T180144.283124Z_native-order-successor_49961379/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-25/20261225T180940.847590Z_native-successor-replay_69ffe294/`.

D364 continued D363 with recent history retained and `rotate_half` order. Eight legal roots passed independent forecast replay. The successor audit identifies the schema-valid response as `adjust_tax_up` for an eleventh consecutive decision; native replay and audit verified delivery of 800 ticks to 162,400. The raw `actual.json` leaves `selected_candidate` null, but the independently verified audit records the selected action and model evidence. Population held at 327, health rose to 90, coverage rose to 283, treasury fell to -4,583, savings rose to 171, yearly collections rose to 113, and farm workers fell from 10 to 0. This mixed endpoint still does not improve victory state or establish policy improvement. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T181458.586003Z_native-order-successor_304c8d7f/`; forecast replay: `runs/tarraco/2026-12-25/20261225T181458.586003Z_native-order-successor_304c8d7f/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-25/20261225T182306.793365Z_native-successor-replay_3d049c31/`.

D365 continued D364 with recent history retained and `rotate_half` order. Eight legal roots independently passed the full 4,800-tick forecast replay. The schema-valid response selected `adjust_tax_up` for a twelfth consecutive decision; native replay and successor audit verified delivery of 800 ticks to 163,200. Population rose from 327 to 329, health rose to 92, coverage rose to 329, treasury fell to -4,648, savings rose to 179, yearly collections read 0, and farm workers returned from 0 to 10. The service and worker rebound is useful endpoint evidence, but does not establish cause or policy improvement; victory remains false. Run: `runs/tarraco/2026-12-25/20261225T182801.571815Z_native-order-successor_fd267557/`; forecast replay: `runs/tarraco/2026-12-25/20261225T182801.571815Z_native-order-successor_fd267557/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-25/20261225T183553.526049Z_native-successor-replay_a9dd84e3/`.

D366 continued D365 with recent history retained and `rotate_half` order. Eight legal roots independently passed the full 4,800-tick forecast replay. The schema-valid response selected `adjust_tax_up` for a thirteenth consecutive decision; native replay and successor audit verified delivery of 800 ticks to 164,000. Population held at 329, health rose to 94, coverage fell from 329 to 307, treasury fell to -4,715, savings rose to 187, yearly collections were 22, and farm workers held at 10. This path continues its health and fiscal trends while service coverage reverses; victory remains false and policy improvement is not established. Run: `runs/tarraco/2026-12-25/20261225T184059.753021Z_native-order-successor_c0e82dcd/`; forecast replay: `runs/tarraco/2026-12-25/20261225T184059.753021Z_native-order-successor_c0e82dcd/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-25/20261225T184848.089333Z_native-successor-replay_15e0e8a9/`.

D367 continued D366 with recent history retained and `rotate_half` order. Eight legal roots independently passed the full 4,800-tick forecast replay. The successor audit identifies the schema-valid response as `adjust_tax_up` for a fourteenth consecutive decision; native replay and audit verified delivery of 800 ticks to 164,800. As in D364, D365, and D366, raw `actual.json` has a null `selected_candidate`; independent audit verifies the selected action and model evidence. Population held at 329, health at 94, coverage fell to 283, treasury to -4,780, savings rose to 195, yearly collections were 45, and farm workers returned to 0. This path continues to show tradeoffs rather than victory progress; no policy improvement is established. Run: `runs/tarraco/2026-12-25/20261225T185349.409676Z_native-order-successor_bae7662c/`; forecast replay: `runs/tarraco/2026-12-25/20261225T185349.409676Z_native-order-successor_bae7662c/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-25/20261225T190207.568297Z_native-successor-replay_af82c2c2/`.

D368 continued D367 with recent history retained and `rotate_half` order. Eight legal roots independently passed the full 4,800-tick forecast replay. The successor audit identifies the schema-valid response as `adjust_tax_up` for a fifteenth consecutive decision; native replay and audit verified delivery of 800 ticks to 165,600. The raw `actual.json` again has a null `selected_candidate`, while independent audit verifies the action and model evidence. Population fell to 322, health rose to 96, coverage fell to 216, treasury to -4,853, savings rose to 203, yearly collections were 61, and farm workers remained 0. These results show continued health gains alongside worsening population, coverage, and fiscal state; victory remains false and policy improvement is not established. Run: `runs/tarraco/2026-12-25/20261225T190700.779908Z_native-order-successor_4a29428e/`; forecast replay: `runs/tarraco/2026-12-25/20261225T190745.003204Z_native-order-forecast-replay_585ea73b/`; native replay: `runs/tarraco/2026-12-25/20261225T191500.068885Z_native-successor-replay_d4f50cca/`.

D369 continued D368 from tick 165,600 with recent history retained and `rotate_half` order. All nine legal roots independently replayed campaign defeat 583 ticks later at tick 166,183; root rollbacks passed. The model returned one indexed response, but native delivery terminated before any policy decision executed, so no selected action or 800-tick delivery is claimed. Independent native replay verified the terminal trace with zero errors and no delivered checkpoints. The standard successor audit did not certify a delivery because the runner marked the early terminal as an interval error; its summary confirms population 260 and victory false. This reaffirms that the current nine-root menu cannot avert the observed terminal from this checkpoint. Run: `runs/tarraco/2026-12-25/20261225T191946.950826Z_native-order-successor_a76174fb/`; forecast replay: `runs/tarraco/2026-12-25/20261225T191946.950826Z_native-order-successor_a76174fb/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-25/20261225T193028.344690Z_native-successor-replay_a926f489/`.

D370 rebranched from the same audited D365 endpoint used for D366, but restored native candidate presentation order instead of `rotate_half`. Eight legal roots passed forecast replay. The schema-valid response selected `landscape_district_3`; native replay and successor audit verified 800 ticks to 164,000. D366 from this same base under `rotate_half` selected `adjust_tax_up`. Both endpoints match on population 329, health 94, coverage 307, and savings 187; D370 ended with treasury -4,765 versus D366 at -4,715, and yearly collections 21 versus 22. This controlled one-state order contrast changed the model choice but does not establish selection stability or policy improvement. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T193454.850659Z_native-order-successor_bc1799e3/`; forecast replay: `runs/tarraco/2026-12-25/20261225T193454.850659Z_native-order-successor_bc1799e3/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-25/20261225T194305.988008Z_native-successor-replay_e783fd89/`.

D371 continued D370 with recent history retained and native candidate order. Eight legal roots passed forecast replay; the schema-valid response again selected `landscape_district_3`. Native replay and successor audit verified delivery of 800 ticks to 164,800. Population held at 329, health at 94, coverage fell from 307 to 283, treasury fell to -4,882, savings rose to 195, yearly collections were 41, and farm workers fell to 0. This is a second consecutive landscape choice on the D365 native-order branch, but two decisions do not establish selection stability or policy improvement. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T194801.532247Z_native-order-successor_cf443de8/`; forecast replay: `runs/tarraco/2026-12-25/20261225T194801.532247Z_native-order-successor_cf443de8/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-25/20261225T195603.962561Z_native-successor-replay_9c9d605f/`.

D372 continued D371 with recent history retained and native candidate order. Eight legal roots passed forecast replay; the schema-valid response selected `adjust_tax_down` after D370 and D371 selected `landscape_district_3`. Native replay and successor audit verified 800 ticks to 165,600. Population fell to 322, health rose to 96, coverage fell to 216, treasury fell to -4,959, savings rose to 203, yearly collections were 53, and farm workers remained 0. The choice changed on the third native-order decision, but this short sequence does not establish selector stability or action causality. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T200058.222407Z_native-order-successor_2a9ac29d/`; forecast replay: `runs/tarraco/2026-12-25/20261225T200143.078476Z_native-order-forecast-replay_f919ebf6/`; native replay: `runs/tarraco/2026-12-25/20261225T200849.911246Z_native-successor-replay_062fcde2/`.

D373 continued D372 from tick 165,600 with recent history retained and native candidate order. All eight legal roots independently replayed campaign defeat 583 ticks later at tick 166,183, with rollback checks passing. The model returned one indexed response, but native delivery ended before a policy decision executed; no action or 800-tick delivery is claimed. Independent replay verified the terminal trace with zero errors and no delivered checkpoints. The standard audit declined delivery certification because the runner marked the early terminal as an interval error; its summary confirms population 260 and victory false. This is another full-menu forecast match at the known campaign terminal. Run: `runs/tarraco/2026-12-25/20261225T201357.954234Z_native-order-successor_a5a82a49/`; forecast replay: `runs/tarraco/2026-12-25/20261225T201357.954234Z_native-order-successor_a5a82a49/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-25/20261225T202143.082065Z_native-successor-replay_b43752ab/`.

D374 rebranched from the D370 endpoint at tick 164,000 with recent history retained and `rotate_half` order. Eight legal roots passed forecast replay; the schema-valid response selected `landscape_district_3`. Native replay and successor audit verified delivery of 800 ticks to 164,800. D371 used native order from that same D370 base and selected the same root. Both produced the same audited endpoint: population 329, health 94, coverage 283, treasury -4,882, savings 195, collections 41, and farm workers 0. The D365 same-state contrast changed choices by order, but this D370 pair did not; this is a small paired observation, not a general ordering or policy result. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T202644.296157Z_native-order-successor_2fbbc4d4/`; forecast replay: `runs/tarraco/2026-12-25/20261225T202644.296157Z_native-order-successor_2fbbc4d4/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-25/20261225T203436.018755Z_native-successor-replay_bd7b473c/`.

D375 continued D374 from tick 164,800 with recent history retained and `rotate_half` order. Eight legal roots passed forecast replay: `landscape_district_3` predicted bankruptcy after 642 ticks, while the other seven predicted campaign defeat after 1,383 ticks. The schema-valid response selected `landscape_district_3`; native delivery reached the forecast-matched bankruptcy at tick 165,442, after 642 ticks, before an 800-tick decision completed. Native replay and audit independently verified the terminal trace, selected root, and model evidence; the standard audit status remains `error` because the interval ended early. At bankruptcy, population was 322, health 96, coverage 192, treasury -5,007, savings 203, collections 54, and farm workers 0. No legal root from this checkpoint forecasts survival. Run: `runs/tarraco/2026-12-25/20261225T203932.547397Z_native-order-successor_047575a5/`; forecast replay: `runs/tarraco/2026-12-25/20261225T203932.547397Z_native-order-successor_047575a5/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-25/20261225T204737.987040Z_native-successor-replay_507d9d4e/`.

D376 rebranched from the same audited D365 endpoint used for D366 (`rotate_half`) and D370 (native order), using `rotate_one`. Eight legal roots passed forecast replay; the schema-valid response selected `adjust_tax_up`. Native replay and successor audit verified delivery of 800 ticks to 164,000. D366 under `rotate_half` chose the same action and produced the same endpoint: population 329, health 94, coverage 307, treasury -4,715, savings 187, collections 22, and farm workers 10. D370 under native order instead selected `landscape_district_3`. This three-order, same-base contrast shows `rotate_one` and `rotate_half` agreeing on this state while native order differs; it remains one-state evidence and does not establish general selection stability or policy improvement. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T205222.945266Z_native-order-successor_caffeccb/`; forecast replay: `runs/tarraco/2026-12-25/20261225T205222.945266Z_native-order-successor_caffeccb/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-25/20261225T210009.114452Z_native-successor-replay_697e0a2f/`.

D377 continued D376 with recent history retained and `rotate_one` order. Eight legal roots passed forecast replay; the schema-valid response selected `adjust_tax_up` again. Native replay and successor audit verified 800 ticks to 164,800. Its endpoint exactly matches D367, the corresponding second `adjust_tax_up` under `rotate_half`: population 329, health 94, coverage 283, treasury -4,780, savings 195, collections 45, and farm workers 0. Both rotated orders therefore agree on the first two actions and reported endpoint from D365; the native-order branch selected landscape and reached the different D371 endpoint. This remains limited to one starting state and two actions. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T210509.889494Z_native-order-successor_2b347bfd/`; forecast replay: `runs/tarraco/2026-12-25/20261225T210509.889494Z_native-order-successor_2b347bfd/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-25/20261225T211254.785977Z_native-successor-replay_9403e300/`.

D378 continued D377 with recent history retained and `rotate_one` order. Eight legal roots passed forecast replay; the schema-valid response selected `wait`. Native replay and successor audit verified delivery of 800 ticks to 165,600. D368 under `rotate_half` started from the same tick-164,800 endpoint and selected `adjust_tax_up`. Both endpoints match on population 322, health 96, coverage 216, savings 203, and farm workers 0; D378 ended at treasury -4,854 with collections 60, while D368 ended at -4,853 with collections 61. This is a same-base action contrast with near-identical reported one-step states; it does not establish general action equivalence or policy improvement. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T211754.070980Z_native-order-successor_6e307b05/`; forecast replay: `runs/tarraco/2026-12-25/20261225T211838.133747Z_native-order-forecast-replay_ee1efed4/`; native replay: `runs/tarraco/2026-12-25/20261225T212557.516719Z_native-successor-replay_496d95e4/`.

D379 continued D378 from tick 165,600 with recent history retained and `rotate_one` order. All nine legal roots independently replayed campaign defeat 583 ticks later at tick 166,183, with rollback checks passing. The model returned one indexed response, but native delivery terminated before any policy decision executed; no selected action or 800-tick delivery is claimed. Independent native replay verified the terminal trace with zero errors and no delivered checkpoints. The standard audit declined delivery certification because the runner marked the early terminal as an interval error; its summary confirms population 260 and victory false. This completes the three presentation-order branches from D365: each reached a forecasted terminal within two or three deliveries. Run: `runs/tarraco/2026-12-25/20261225T213059.371958Z_native-order-successor_539f3eb8/`; forecast replay: `runs/tarraco/2026-12-25/20261225T213059.371958Z_native-order-successor_539f3eb8/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-25/20261225T213941.193149Z_native-successor-replay_ff8cc29a/`.

D380 rebranched from audited D253 at tick 153,600 using native candidate order. Eight legal roots passed forecast replay; the schema-valid response selected `landscape_district_3`. Native replay and successor audit verified delivery of 800 ticks to 154,400. This completes a three-order, same-base contrast with D254 (`rotate_one`), which selected `wait`, and D354 (`rotate_half`), which selected `adjust_tax_up`. All three endpoints have population 344, health 70, and coverage 197. Treasury ended at -3,836 for D254, -3,835 for D354, and -3,885 for D380. The three presentation orders selected different roots on this D253 state, with matching core service/population metrics and a 50-denarius treasury spread. This is one-state evidence only, not general selector reliability or policy improvement. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T214429.878457Z_native-order-successor_96f6e15b/`; forecast replay: `runs/tarraco/2026-12-25/20261225T214429.878457Z_native-order-successor_96f6e15b/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-25/20261225T215159.695590Z_native-successor-replay_74b4eba8/`.

D381 continued D380 with recent history retained and native candidate order. Eight legal roots passed forecast replay; the schema-valid response selected `adjust_tax_down`. Native replay and successor audit verified 800 ticks to 155,200. Population held at 344, health rose from 70 to 72, coverage rose from 197 to 327, treasury fell from -3,885 to -3,968, savings rose to 99, yearly collections were 2, and farm workers held at 10. The service-coverage rebound is a notable endpoint change, but a single delivery does not establish action causality or policy improvement. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T215703.553455Z_native-order-successor_876e1588/`; forecast replay: `runs/tarraco/2026-12-25/20261225T215703.553455Z_native-order-successor_876e1588/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-25/20261225T220439.381992Z_native-successor-replay_1f809d32/`.

D382 continued D381 with recent history retained and native candidate order. Eight legal roots passed forecast replay; the schema-valid response selected `adjust_tax_down` for a second consecutive decision. Native replay and successor audit verified 800 ticks to 156,000. Population held at 344, health rose from 72 to 74, coverage rose from 327 to 344, treasury fell to -4,053, savings rose to 107, yearly collections were 2, and farm workers held at 10. Health and coverage improved again while treasury declined; this is one short branch, not evidence of action causality or policy improvement. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T220942.825575Z_native-order-successor_dde3fae8/`; forecast replay: `runs/tarraco/2026-12-25/20261225T220942.825575Z_native-order-successor_dde3fae8/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-25/20261225T221725.378654Z_native-successor-replay_adb36a43/`.

D383 continued D382 with recent history retained and native candidate order. Seven legal roots passed forecast replay; the schema-valid response selected `send_generous_gift`. Native replay and successor audit verified 800 ticks to 156,800. Favor rose from 0 to 5, while population fell from 344 to 339, health rose from 74 to 76, coverage fell from 344 to 329, treasury fell to -4,139, personal savings dropped from 107 to 39, yearly collections were 2, and farm workers held at 10. This is a clear favor gain with a large savings cost and weaker population/coverage; victory remains false. Run: `runs/tarraco/2026-12-25/20261225T222222.346534Z_native-order-successor_09b9142d/`; forecast replay: `runs/tarraco/2026-12-25/20261225T222222.346534Z_native-order-successor_09b9142d/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-25/20261225T222926.177216Z_native-successor-replay_b7b0c1e7/`.

D384 continued D383 with recent history retained and native candidate order. Six legal roots passed forecast replay; the schema-valid response selected `send_modest_gift`. Native replay and successor audit verified 800 ticks to 157,600. Favor rose from 5 to 6 while population fell from 339 to 334, health rose from 76 to 78, coverage fell from 329 to 194, treasury fell to -4,225, personal savings fell from 39 to 23, yearly collections were 2, and farm workers held at 10. Favor improved at substantial savings and service-coverage cost; victory remains false. Run: `runs/tarraco/2026-12-25/20261225T223618.161755Z_native-order-successor_cb1f4a55/`; forecast replay: `runs/tarraco/2026-12-25/20261225T223618.161755Z_native-order-successor_cb1f4a55/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-25/20261225T224245.156721Z_native-successor-replay_bf5c33e4/`.

D385 continued D384 with recent history retained and native candidate order. Six legal roots passed forecast replay; the schema-valid response selected `send_modest_gift` again. Native replay and successor audit verified 800 ticks to 158,400. Favor held at 6 while population fell from 334 to 327, health rose from 78 to 80, coverage rebounded from 194 to 283, treasury fell from -4,225 to -4,311, personal savings fell from 23 to 9, yearly collections were 2, and farm workers held at 10. This second gift action kept favor steady, gained health and service coverage, but consumed more savings while population declined. It does not isolate action effects; victory remains false. Run: `runs/tarraco/2026-12-25/20261225T224800.970727Z_native-order-successor_3e50a0f9/`; forecast replay: `runs/tarraco/2026-12-25/20261225T224800.970727Z_native-order-successor_3e50a0f9/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-25/20261225T225529.026787Z_native-successor-replay_1246477a/`.

D386 continued D385 with recent history retained and native candidate order. Five legal roots passed forecast replay; the schema-valid response selected `landscape_district_3`. Native replay and successor audit verified 800 ticks to 159,200. Population held at 327, health rose from 80 to 82, coverage rose from 283 to 322, personal savings recovered from 9 to 17, favor held at 6, treasury fell to -4,446, yearly collections were 2, and farm workers held at 10. This endpoint improved health, coverage, and savings while worsening treasury; victory remains false. Run: `runs/tarraco/2026-12-25/20261225T225851.929617Z_native-order-successor_882b0c57/`; forecast replay: `runs/tarraco/2026-12-25/20261225T225851.929617Z_native-order-successor_882b0c57/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-25/20261225T230441.076304Z_native-successor-replay_b823b80a/`.

D387 continued D386 with recent history retained and native candidate order. Five legal roots passed forecast replay; the schema-valid response selected `landscape_district_3` again. Native replay and successor audit verified 800 ticks to 160,000. Population held at 327, health rose from 82 to 84, personal savings rose from 17 to 25, coverage fell from 322 to 307, favor held at 6, treasury fell to -4,582, yearly collections were 2, and farm workers held at 10. The repeated action coincided with higher health and savings but lower coverage and treasury; the branch does not isolate action effects. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T230920.893897Z_native-order-successor_00857db7/`; forecast replay: `runs/tarraco/2026-12-25/20261225T230920.893897Z_native-order-successor_00857db7/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-25/20261225T231535.851983Z_native-successor-replay_01b08b29/`.

D388 continued D387 with recent history retained and native candidate order. Six legal roots passed forecast replay; the schema-valid response selected `adjust_tax_up`. Native replay and successor audit verified 800 ticks to 160,800. Population held at 327, health rose from 84 to 86, coverage rose from 307 to 315, personal savings rose from 25 to 33, yearly collections rose to 3, favor held at 6, treasury fell to -4,670, and farm workers held at 10. Health, coverage, and savings improved alongside lower treasury; this single branch does not establish a causal effect or policy improvement. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T232013.741364Z_native-order-successor_843a66c3/`; forecast replay: `runs/tarraco/2026-12-25/20261225T232013.741364Z_native-order-successor_843a66c3/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-25/20261225T232637.356695Z_native-successor-replay_41ef65de/`.

D389 continued D388 with recent history retained and native candidate order. Seven legal roots passed forecast replay; the schema-valid response selected `adjust_tax_up` again. Native replay and successor audit verified 800 ticks to 161,600. Population held at 327, health rose from 86 to 88, personal savings rose from 33 to 41, yearly collections rose from 3 to 4, coverage fell sharply from 315 to 187, favor held at 6, treasury fell to -4,759, and farm workers held at 10. The health and savings increases coincided with a large service-coverage loss and lower treasury; this branch does not isolate action effects. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T233143.065430Z_native-order-successor_664b3994/`; forecast replay: `runs/tarraco/2026-12-25/20261225T233143.065430Z_native-order-successor_664b3994/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-25/20261225T233911.620825Z_native-successor-replay_f6466527/`.

D390 continued D389 with recent history retained and native candidate order. Seven legal roots passed forecast replay; the schema-valid response selected `adjust_tax_up` again. Native replay and successor audit verified 800 ticks to 162,400. Population held at 327, health rose from 88 to 90, coverage rebounded from 187 to 283, personal savings rose from 41 to 49, yearly collections rose from 4 to 7, favor held at 6, treasury fell to -4,846, and farm workers fell from 10 to 0. The service-coverage rebound coincided with a workforce drop and continued treasury decline; the branch does not isolate action effects. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T234402.354768Z_native-order-successor_b741c36f/`; forecast replay: `runs/tarraco/2026-12-25/20261225T234402.354768Z_native-order-successor_b741c36f/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-25/20261225T235105.271165Z_native-successor-replay_194fd955/`.

D391 continued D390 with recent history retained and native candidate order. Seven legal roots passed forecast replay; the schema-valid response selected `adjust_tax_up` again. Native replay and successor audit verified 800 ticks to 163,200. Population rose from 327 to 329, health rose from 90 to 92, coverage rose from 283 to 329, personal savings rose from 49 to 57, favor fell from 6 to 0, yearly collections fell from 7 to 0, treasury fell to -4,929, and farm workers rose from 0 to 10. Higher coverage, health, and savings coincided with lost favor and collections; the branch does not establish action causality. Victory remains false. Run: `runs/tarraco/2026-12-25/20261225T235601.755758Z_native-order-successor_722d8244/`; forecast replay: `runs/tarraco/2026-12-25/20261225T235601.755758Z_native-order-successor_722d8244/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-26/20261226T000302.648726Z_native-successor-replay_ed37c435/`.

D392 continued D391 with recent history retained and native candidate order. Seven legal roots passed forecast replay; every root predicted bankruptcy after 642 ticks. The schema-valid response selected `adjust_tax_up`, but the campaign reached bankruptcy before another decision could execute. Native replay and successor audit independently verified the terminal trace; the audit records 642 delivered ticks and zero completed decisions, so this is not an 800 tick successor delivery. At bankruptcy, population was 329, health 94, coverage 307, favor 0, personal savings 57, treasury -5,006, yearly collections 7, and farm workers 10. Run: `runs/tarraco/2026-12-26/20261226T000751.401218Z_native-order-successor_35261e1c/`; forecast replay: `runs/tarraco/2026-12-26/20261226T000751.401218Z_native-order-successor_35261e1c/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-26/20261226T001553.513241Z_native-successor-replay_c23dc128/`.

D393 rebranched from D390 at tick 162,400 with `rotate_one` candidate presentation. Seven legal roots passed forecast replay; the schema-valid response selected `landscape_district_3`. Native replay and successor audit verified 800 ticks to 163,200. From the same D390 base, native-order D391 selected `adjust_tax_up`; D391 and D393 ended with identical population (329), health (92), coverage (329), favor (0), personal savings (57), yearly collections (0), and farm workers (10). D393 treasury was -4,943 versus -4,929 on D391. The candidate choice changed under presentation order while measured endpoints were almost identical; this paired observation does not establish a general order effect. Victory remains false. Run: `runs/tarraco/2026-12-26/20261226T001946.887284Z_native-order-successor_99db8598/`; forecast replay: `runs/tarraco/2026-12-26/20261226T001946.887284Z_native-order-successor_99db8598/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-26/20261226T002700.257492Z_native-successor-replay_dc44a063/`.

D394 rebranched from D390 at tick 162,400 with `rotate_half` candidate presentation. Seven legal roots passed forecast replay; the schema-valid response selected `adjust_tax_up`. Native replay and successor audit verified 800 ticks to 163,200. Its endpoint exactly matched native-order D391 from the same base. Across the three D390 presentation orders, native and `rotate_half` selected `adjust_tax_up` and produced the same endpoint; `rotate_one` selected `landscape_district_3`, with the same population, health, coverage, favor, savings, and collections but treasury 14 denarii lower. This is one controlled base comparison, not a general claim about presentation order. Victory remains false. Run: `runs/tarraco/2026-12-26/20261226T003152.417527Z_native-order-successor_a0cfe216/`; forecast replay: `runs/tarraco/2026-12-26/20261226T003152.417527Z_native-order-successor_a0cfe216/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-26/20261226T003918.862191Z_native-successor-replay_036624bc/`.

D395 rebranched from D389 at tick 161,600 with `rotate_half` candidate presentation. Seven legal roots passed forecast replay; the schema-valid response selected `adjust_tax_up`. Native replay and successor audit verified 800 ticks to 162,400. D395 exactly matched D390, the native-order continuation from the same D389 base: population 327, health 90, coverage 283, personal savings 49, favor 6, treasury -4,846, yearly collections 7, and farm workers 0. This repeated endpoint shows no `rotate_half` change from native order on this base. Victory remains false. Run: `runs/tarraco/2026-12-26/20261226T004403.185162Z_native-order-successor_1ab46d4d/`; forecast replay: `runs/tarraco/2026-12-26/20261226T004403.185162Z_native-order-successor_1ab46d4d/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-26/20261226T005138.670220Z_native-successor-replay_d554f83a/`.

D396 rebranched from D389 at tick 161,600 with `rotate_one` candidate presentation. Seven legal roots passed forecast replay; the schema-valid response selected `landscape_district_3`. Native replay and successor audit verified 800 ticks to 162,400. Across three presentations from the same D389 base, native and `rotate_half` selected `adjust_tax_up` and produced identical endpoints. `rotate_one` selected `landscape_district_3`; population (327), health (90), coverage (283), personal savings (49), favor (6), and farm workers (0) matched, while treasury was 14 denarii lower (-4,860 vs -4,846) and yearly collections were 6 rather than 7. This is a repeated same-base order comparison on one checkpoint, not a broad policy result. Victory remains false. Run: `runs/tarraco/2026-12-26/20261226T005609.390731Z_native-order-successor_0d94b4bf/`; forecast replay: `runs/tarraco/2026-12-26/20261226T005609.390731Z_native-order-successor_0d94b4bf/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-26/20261226T010331.415877Z_native-successor-replay_7e85201d/`.

D397 continued D396 with recent history retained and native candidate order. Six legal roots passed forecast replay; the schema-valid response selected `send_modest_gift`. Native replay and successor audit verified 800 ticks to 163,200. Population held at 329, health at 92, coverage at 329, and favor at 0. Personal savings fell from 49 to 31, treasury fell from -4,860 to -4,946, yearly collections stayed at 0, and farm workers held at 10. The branch did not regain the lost favor or collections and consumed savings. Victory remains false. Run: `runs/tarraco/2026-12-26/20261226T010812.074954Z_native-order-successor_8b42b51b/`; forecast replay: `runs/tarraco/2026-12-26/20261226T010812.074954Z_native-order-successor_8b42b51b/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-26/20261226T011431.560876Z_native-successor-replay_d0d7273a/`.

D398 rebranched from D388 at tick 160,800 with `rotate_decision` candidate presentation. Seven legal roots passed forecast replay; the schema-valid response selected `adjust_tax_down`. Native replay and successor audit verified 800 ticks to 161,600. From the same D388 base, native-order D389 selected `adjust_tax_up`; D389 and D398 reached the same population (327), health (88), coverage (187), personal savings (41), favor (6), and farm workers (10). D398 treasury was one denarius lower (-4,760 vs -4,759) and yearly collections were 3 instead of 4. Candidate selection changed with presentation, while measured endpoints were nearly identical. Victory remains false. Run: `runs/tarraco/2026-12-26/20261226T011924.927894Z_native-order-successor_d887ee0d/`; forecast replay: `runs/tarraco/2026-12-26/20261226T011924.927894Z_native-order-successor_d887ee0d/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-26/20261226T012638.946236Z_native-successor-replay_b1e5330b/`.

D399 continued D398 with recent history retained and native candidate order. Six legal roots passed forecast replay; the schema-valid response selected `send_modest_gift`. Native replay and successor audit verified 800 ticks to 162,400. Population held at 327, health at 90, coverage at 283, favor at 6, and farm workers at 0; personal savings fell from 41 to 24, treasury to -4,851, and yearly collections held at 3. D390 from the nearly identical D389 endpoint selected `adjust_tax_up` and reached the same population, health, coverage, favor, and staffing, with savings 49 and collections 7. The modest-gift branch had lower savings and collections; the comparison is not a randomized action test. Victory remains false. Run: `runs/tarraco/2026-12-26/20261226T013125.843123Z_native-order-successor_1d37826b/`; forecast replay: `runs/tarraco/2026-12-26/20261226T013125.843123Z_native-order-successor_1d37826b/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-26/20261226T013754.341962Z_native-successor-replay_9a6a829c/`.

D400 continued D399 with recent history retained and native candidate order. Six legal roots passed forecast replay; the schema-valid response selected `send_modest_gift` again. Native replay and successor audit verified 800 ticks to 163,200. Population rose from 327 to 329, health from 90 to 92, and coverage from 283 to 329, while favor held at 0, personal savings fell from 24 to 9, treasury fell to -4,940, yearly collections stayed at 0, and farm workers rose from 0 to 10. Service coverage recovered as the gift consumed most remaining savings; victory remains false. Run: `runs/tarraco/2026-12-26/20261226T014249.664812Z_native-order-successor_043f20ca/`; forecast replay: `runs/tarraco/2026-12-26/20261226T014249.664812Z_native-order-successor_043f20ca/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-26/20261226T014916.806206Z_native-successor-replay_447bd77a/`.

D401 continued D400 at tick 163,200 with native candidate order. Five legal roots passed forecast replay; every root predicted bankruptcy after 642 ticks. The schema-valid response selected `adjust_tax_up`, but bankruptcy occurred before the action interval could complete. Native replay and successor audit independently verified the terminal trace; the audit records 642 delivered ticks and zero completed decisions, so D401 is not an 800 tick successor delivery. At bankruptcy, population was 329, health 94, coverage 307, favor 0, personal savings 9, treasury -5,023, yearly collections 1, and farm workers 10. Run: `runs/tarraco/2026-12-26/20261226T015408.968434Z_native-order-successor_3a3eebd7/`; forecast replay: `runs/tarraco/2026-12-26/20261226T015408.968434Z_native-order-successor_3a3eebd7/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-26/20261226T015950.255718Z_native-successor-replay_b55f8f64/`.

D402 rebranched from D388 at tick 160,800 with `rotate_half` candidate presentation. Seven legal roots passed forecast replay; the schema-valid response selected `adjust_tax_up`. Native replay and successor audit verified 800 ticks to 161,600. The result exactly matched D389, the native-order continuation from the same D388 base, including population 327, health 88, coverage 187, favor 6, personal savings 41, treasury -4,759, yearly collections 4, and farm workers 10. In contrast, the `rotate_decision` D398 from D388 selected `adjust_tax_down` and differed only by one denarius and one collection. These repeated presentations show a candidate change in one order with a near-identical endpoint, and an exact match in another. Victory remains false. Run: `runs/tarraco/2026-12-26/20261226T020431.297210Z_native-order-successor_67c5eea1/`; forecast replay: `runs/tarraco/2026-12-26/20261226T020431.297210Z_native-order-successor_67c5eea1/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-26/20261226T021141.783609Z_native-successor-replay_0572a9dd/`.

D403 rebranched from D388 at tick 160,800 with `rotate_one` candidate presentation. Seven legal roots passed forecast replay; the schema-valid response selected `landscape_district_3`. Native replay and successor audit verified 800 ticks to 161,600. Across four presentations from the same D388 base, native and `rotate_half` selected `adjust_tax_up` with identical endpoints; `rotate_decision` selected `adjust_tax_down` with a near-identical endpoint; `rotate_one` selected `landscape_district_3`. D403 matched population (327), health (88), coverage (187), favor (6), and personal savings (41); treasury was 13 denarii lower (-4,772 vs -4,759) and collections were 3 instead of 4. This single-base comparison shows order-dependent selection with small measured endpoint differences. Victory remains false. Run: `runs/tarraco/2026-12-26/20261226T021633.890204Z_native-order-successor_0edb33aa/`; forecast replay: `runs/tarraco/2026-12-26/20261226T021633.890204Z_native-order-successor_0edb33aa/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-26/20261226T022344.244978Z_native-successor-replay_01883cde/`.

D404 continued D403 with recent history retained and native candidate order. Six legal roots passed forecast replay; the schema-valid response selected `adjust_tax_up`. Native replay and successor audit verified 800 ticks to 162,400. Population held at 327, health rose from 88 to 90, coverage from 187 to 283, personal savings from 41 to 49, and yearly collections from 3 to 5. Favor held at 6, treasury fell to -4,861, and farm workers stayed at 0. Health, coverage, savings, and collections rose while treasury declined and staffing remained absent. Victory remains false. Run: `runs/tarraco/2026-12-26/20261226T022830.712180Z_native-order-successor_3966ece3/`; forecast replay: `runs/tarraco/2026-12-26/20261226T022830.712180Z_native-order-successor_3966ece3/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-26/20261226T023454.774832Z_native-successor-replay_b77ea68d/`.

D405 continued D404 with recent history retained and native candidate order. Six legal roots passed forecast replay; the schema-valid response selected `adjust_tax_up`. Native replay and successor audit verified 800 ticks to 163,200. Population rose to 329, health to 92, coverage to 329, and personal savings to 57, while favor remained 0, treasury fell to -4,946, yearly collections stayed at 0, and farm workers returned to 10. Compared with D400 at the same tick, population, health, coverage, favor, and staffing matched, but D405 retained 48 more denarii in personal savings. Victory remains false. Run: `runs/tarraco/2026-12-26/20261226T023946.551501Z_native-order-successor_c2732980/`; forecast replay: `runs/tarraco/2026-12-26/20261226T023946.551501Z_native-order-successor_c2732980/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-26/20261226T024604.403959Z_native-successor-replay_2122be2a/`.

D406 continued D405 at tick 163,200 with native candidate order. Six legal roots passed forecast replay; every root predicted bankruptcy after 642 ticks. The schema-valid response selected `adjust_tax_up`, but bankruptcy occurred before the action interval could complete. Native replay and successor audit independently verified the terminal trace; the audit records 642 delivered ticks and zero completed decisions, so D406 is not an 800 tick delivery. At bankruptcy, population was 329, health 94, coverage 307, favor 0, personal savings 57, treasury -5,024, yearly collections 6, and farm workers 10. This confirms the same terminal tick from D400 and D405 branches despite different intervening states. Run: `runs/tarraco/2026-12-26/20261226T025055.339771Z_native-order-successor_a8fb35e1/`; forecast replay: `runs/tarraco/2026-12-26/20261226T025055.339771Z_native-order-successor_a8fb35e1/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-26/20261226T025718.601346Z_native-successor-replay_aeb10fd2/`.

D407 rebranched from D387 at tick 160,000 with `rotate_decision` presentation order. All six legal roots passed forecast replay for 3,842 ticks with no errors. The schema-valid response selected `landscape_district_3`; native replay and successor audit verified the 800 tick delivery to 160,800. Population finished at 327, health 86, coverage 315, personal savings 33, favor 6, treasury -4,683, yearly collections 2, and farm workers 10. Victory remains false. Run: `runs/tarraco/2026-12-26/20261226T030154.552884Z_native-order-successor_ce20bd05/`; forecast replay: `runs/tarraco/2026-12-26/20261226T030240.538446Z_native-order-forecast-replay_8af0c67b/`; native replay: `runs/tarraco/2026-12-26/20261226T030820.272652Z_native-successor-replay_a73da8be/`.

D408 continued D407 at tick 160,800 with native candidate order. Five legal roots passed forecast replay for 3,042 ticks with no errors. The schema-valid response selected `adjust_tax_up`; native replay and successor audit verified 800 ticks to 161,600. Population finished at 327, health 88, coverage 187, personal savings 41, favor 6, treasury -4,773, yearly collections 2, and farm workers 10. At the same tick, D389 had matching health, coverage, savings, and collections, with treasury 14 denarii higher. Victory remains false. Run: `runs/tarraco/2026-12-26/20261226T031309.341823Z_native-order-successor_86b12348/`; forecast replay: `runs/tarraco/2026-12-26/20261226T031353.414721Z_native-order-forecast-replay_1199cbac/`; native replay: `runs/tarraco/2026-12-26/20261226T031830.118349Z_native-successor-replay_4ac035e0/`.

D409 continued D408 at tick 161,600 with native candidate order. Six legal roots passed forecast replay with no errors. The schema-valid response selected `adjust_tax_up`; native replay and successor audit verified 800 ticks to 162,400. Population finished at 327, health 90, coverage 283, personal savings 49, favor 6, treasury -4,862, yearly collections 4, and farm workers 0. This nearly matches D404 at the same tick: population, health, coverage, savings, favor, and staffing are identical; D409 has one fewer denarius in treasury and one fewer yearly collection. Victory remains false. Run: `runs/tarraco/2026-12-26/20261226T032337.096953Z_native-order-successor_a226a7ca/`; forecast replay: `runs/tarraco/2026-12-26/20261226T032420.736142Z_native-order-forecast-replay_116db1fe/`; native replay: `runs/tarraco/2026-12-26/20261226T032943.590434Z_native-successor-replay_771c335c/`.

D410 continued D409 at tick 162,400 with native candidate order. Six legal roots passed forecast replay; every root predicted bankruptcy after 1,442 ticks. The schema-valid response selected `adjust_tax_up`; native replay and successor audit verified 800 ticks to 163,200. Population finished at 329, health 92, coverage 329, personal savings 57, favor 0, treasury -4,947, yearly collections 0, and farm workers 10. This matches D405 at the same tick on population, health, coverage, savings, favor, collections, and staffing, with treasury one denarius lower. Victory remains false. Run: `runs/tarraco/2026-12-26/20261226T033443.946079Z_native-order-successor_246b749f/`; forecast replay: `runs/tarraco/2026-12-26/20261226T033526.960186Z_native-order-forecast-replay_43e41bd0/`; native replay: `runs/tarraco/2026-12-26/20261226T034049.539578Z_native-successor-replay_c3c7d4e4/`.

D411 continued D410 at tick 163,200 with native candidate order. All six legal roots passed forecast replay; every root predicted bankruptcy after 642 ticks. The schema-valid response selected `adjust_tax_up`, but bankruptcy occurred before the action interval could complete. Native replay and successor audit independently verified the terminal; the audit records 642 delivered ticks and zero completed decisions, so D411 is not an 800 tick delivery. At bankruptcy, population was 329, health 94, coverage 307, favor 0, personal savings 57, treasury -5,025, yearly collections 6, and farm workers 10. This matches D406 on population, health, coverage, favor, savings, collections, and staffing, with treasury one denarius lower. Run: `runs/tarraco/2026-12-26/20261226T034550.089780Z_native-order-successor_365eab24/`; forecast replay: `runs/tarraco/2026-12-26/20261226T034550.089780Z_native-order-successor_365eab24/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-26/20261226T035153.597935Z_native-successor-replay_487db5d2/`.

D412 rebranched from D408 at tick 161,600 with `rotate_half` candidate presentation order. All six legal roots passed forecast replay with no errors. The schema-valid response selected `adjust_tax_up`; native replay and successor audit verified 800 ticks to 162,400. Its endpoint exactly matches D409: population 327, health 88, coverage 187, personal savings 41, favor 6, treasury -4,862, yearly collections 4, and farm workers 0. The presentation-order variation did not change the selected candidate or resulting endpoint in this comparison. Victory remains false. Run: `runs/tarraco/2026-12-26/20261226T035655.332220Z_native-order-successor_5052cd08/`; forecast replay: `runs/tarraco/2026-12-26/20261226T035738.924025Z_native-order-forecast-replay_14b549de/`; native replay: `runs/tarraco/2026-12-26/20261226T040258.748221Z_native-successor-replay_96b22230/`.

D413 continued D412 at tick 162,400 with native candidate order. Six legal roots passed forecast replay; every root predicted bankruptcy after 1,442 ticks. The schema-valid response selected `adjust_tax_up`; native replay and successor audit verified 800 ticks to 163,200. The endpoint exactly matches D410: population 329, health 92, coverage 329, personal savings 57, favor 0, treasury -4,947, yearly collections 0, and farm workers 10. This reproduces D410's endpoint through the D408/D412 branch. Victory remains false. Run: `runs/tarraco/2026-12-26/20261226T040756.000714Z_native-order-successor_e3534bc6/`; forecast replay: `runs/tarraco/2026-12-26/20261226T040838.359730Z_native-order-forecast-replay_52efe85f/`; native replay: `runs/tarraco/2026-12-26/20261226T041358.819821Z_native-successor-replay_a4f983a5/`.

D414 continued D413 at tick 163,200 with native candidate order. All six legal roots passed forecast replay; every root predicted bankruptcy after 642 ticks. The schema-valid response selected `adjust_tax_up`, but bankruptcy occurred before the action interval could complete. Native replay and successor audit independently verified the terminal; the audit records 642 delivered ticks and zero completed decisions, so D414 is not an 800 tick delivery. At bankruptcy, population was 329, health 94, coverage 307, favor 0, personal savings 57, treasury -5,025, yearly collections 6, and farm workers 10. This exactly reproduces D411's terminal state and tick. Run: `runs/tarraco/2026-12-26/20261226T041858.816523Z_native-order-successor_b38096a3/`; forecast replay: `runs/tarraco/2026-12-26/20261226T041858.816523Z_native-order-successor_b38096a3/case-00/forecast-replay.json`; native replay: `runs/tarraco/2026-12-26/20261226T042504.069151Z_native-successor-replay_138cf9d7/`.

D415 rebranched from D408 at tick 161,600 with `rotate_one` candidate presentation order. All six legal roots passed forecast replay with no errors. The schema-valid response selected `wait`; native replay and successor audit verified 800 ticks to 162,400. Population finished at 327, health 90, coverage 283, personal savings 49, favor 6, treasury -4,863, yearly collections 3, and farm workers 0. The native-order D409 and `rotate_half` D412 branches selected `adjust_tax_up` and shared the same endpoint except for one more denarius in treasury and one more yearly collection. This order change altered the response and slightly worsened those two values. Victory remains false. Run: `runs/tarraco/2026-12-26/20261226T043006.498062Z_native-order-successor_4d8afea5/`; forecast replay: `runs/tarraco/2026-12-26/20261226T043050.375319Z_native-order-forecast-replay_e88391c3/`; native replay: `runs/tarraco/2026-12-26/20261226T043612.333029Z_native-successor-replay_10fb592f/`.

D416 continued D415 at tick 162,400 with native candidate order. Six legal roots passed forecast replay; every root predicted bankruptcy after 1,442 ticks. The schema-valid response selected `wait`; native replay and successor audit verified 800 ticks to 163,200. Population finished at 329, health 92, coverage 329, personal savings 57, favor 0, treasury -4,951, yearly collections 0, and farm workers 10. This matches D410 at the same tick on all listed measures except treasury, which is four denarii lower. Victory remains false. Run: `runs/tarraco/2026-12-26/20261226T044113.256712Z_native-order-successor_c630b9b8/`; forecast replay: `runs/tarraco/2026-12-26/20261226T044155.306567Z_native-order-forecast-replay_89bda02e/`; native replay: `runs/tarraco/2026-12-26/20261226T044714.459279Z_native-successor-replay_5bc6eaa2/`.
D417 continued D416 at tick 163,200 with native candidate order. All six legal roots passed forecast replay; every root predicted bankruptcy after 642 ticks. The schema-valid response selected `wait`, but bankruptcy occurred before the action interval could complete. Native replay and independent successor audit verified bankruptcy at tick 163,842 after 642 delivered ticks and zero completed decisions. At bankruptcy, population was 329, health 94, coverage 307, favor 0, personal savings 57, treasury -5,034, yearly collections 1, and farm workers 10. Relative to D414, treasury was nine denarii lower and yearly collections were five lower. Run: `runs/tarraco/2026-12-26/20261226T045214.581741Z_native-order-successor_178d76f9/`; forecast replay: `runs/tarraco/2026-12-26/20261226T045256.144789Z_native-order-forecast-replay_99243972/`; native replay: `runs/tarraco/2026-12-26/20261226T045816.694548Z_native-successor-replay_dde25948/`.

D418 rebranched from D408 at tick 161,600 with `rotate_decision` candidate presentation order. All six legal roots passed forecast replay with no errors. The schema-valid response selected `adjust_tax_up`; native replay and successor audit verified 800 ticks to 162,400. Its endpoint exactly matches D409 and D412: population 327, health 90, coverage 283, personal savings 49, favor 6, treasury -4,862, yearly collections 4, and farm workers 0. Across native, `rotate_half`, `rotate_one`, and `rotate_decision` presentations from D408, the first two selected `adjust_tax_up` with this endpoint, `rotate_one` selected `wait` with treasury one denarius lower and one fewer collection, and `rotate_decision` again selected `adjust_tax_up`. This is one same-state presentation comparison; general selection stability and policy improvement remain unestablished. Victory remains false. Run: `runs/tarraco/2026-12-26/20261226T050327.711691Z_native-order-successor_4d494691/`; forecast replay: `runs/tarraco/2026-12-26/20261226T050411.919889Z_native-order-forecast-replay_14c93908/`; native replay: `runs/tarraco/2026-12-26/20261226T050958.664704Z_native-successor-replay_f3e82e63/`.
D419 continued D418 at tick 162,400 with native candidate order. All six legal roots passed forecast replay; every root predicted bankruptcy after 1,442 ticks. The schema-valid response selected `adjust_tax_down`; native replay and successor audit verified 800 ticks to 163,200. Population finished at 329, health 92, coverage 329, personal savings 57, favor 0, treasury -4,950, yearly collections 0, and farm workers 10. This matches D410 and D413 on all listed measures except treasury, which is three denarii lower. Victory remains false. Run: `runs/tarraco/2026-12-26/20261226T051453.235001Z_native-order-successor_d898bbf1/`; forecast replay: `runs/tarraco/2026-12-26/20261226T051536.492059Z_native-order-forecast-replay_d27de292/`; native replay: `runs/tarraco/2026-12-26/20261226T052102.193002Z_native-successor-replay_b450a600/`.
D420 continued D419 at tick 163,200 with native candidate order. All six legal roots forecast bankruptcy after 642 ticks. The schema-valid response selected `adjust_tax_up`, but bankruptcy occurred before the action interval could complete. Native replay and independent successor audit verified bankruptcy at tick 163,842 after 642 delivered ticks and zero completed decisions. At bankruptcy, population was 329, health 94, coverage 307, favor 0, personal savings 57, treasury -5,031, yearly collections 3, and farm workers 10. Compared with D417 at the same terminal tick, treasury was three denarii higher and yearly collections two higher. Run: `runs/tarraco/2026-12-26/20261226T052607.569030Z_native-order-successor_d8895169/`; forecast replay: `runs/tarraco/2026-12-26/20261226T052650.790544Z_native-order-forecast-replay_5b18d8f8/`; native replay: `runs/tarraco/2026-12-26/20261226T053221.634660Z_native-successor-replay_d32d346f/`.
D421 rebranched from D419 at tick 163,200 with `rotate_half` candidate presentation order. All six legal roots forecast bankruptcy after 642 ticks. The schema-valid response selected `adjust_tax_down`, but bankruptcy occurred before the action interval could complete. Native replay and independent successor audit verified bankruptcy at tick 163,842 after 642 delivered ticks and zero completed decisions. At bankruptcy, population was 329, health 94, coverage 307, favor 0, personal savings 57, treasury -5,034, yearly collections 0, and farm workers 10. This exactly matches D417, which selected `wait` from the same endpoint, while D420's native-order `adjust_tax_up` had treasury three denarii higher and three yearly collections. This is same-state order-dependent selection with a small measured finance difference; selection stability remains unestablished. Run: `runs/tarraco/2026-12-26/20261226T053724.686721Z_native-order-successor_3d675e3e/`; forecast replay: `runs/tarraco/2026-12-26/20261226T053807.358350Z_native-order-forecast-replay_8fe441cc/`; native replay: `runs/tarraco/2026-12-26/20261226T054347.798141Z_native-successor-replay_8b602c0e/`.
D422 rebranched from D419 at tick 163,200 with `rotate_one` candidate presentation order. All six legal roots forecast bankruptcy after 642 ticks. The schema-valid response selected `adjust_tax_down`, but bankruptcy occurred before the action interval could complete. Native replay and independent successor audit verified bankruptcy at tick 163,842 after 642 delivered ticks and zero completed decisions. The terminal state exactly matches D421: population 329, health 94, coverage 307, favor 0, personal savings 57, treasury -5,034, yearly collections 0, and farm workers 10. From this same D419 base, native order selected `adjust_tax_up` in D420 and reached the same terminal tick with treasury three denarii higher and three yearly collections. `rotate_half` and `rotate_one` both selected `adjust_tax_down` and match exactly. This is evidence of candidate-order sensitivity on one state, not general model instability. Run: `runs/tarraco/2026-12-26/20261226T054844.708914Z_native-order-successor_863ea071/`; forecast replay: `runs/tarraco/2026-12-26/20261226T054927.382306Z_native-order-forecast-replay_8c76fdf1/`; native replay: `runs/tarraco/2026-12-26/20261226T055459.299085Z_native-successor-replay_5aed1ce9/`.
D423 rebranched from D419 at tick 163,200 with `rotate_decision` candidate presentation order. All six legal roots forecast bankruptcy after 642 ticks. The schema-valid response selected `adjust_tax_down`, but bankruptcy occurred before the action interval could complete. Native replay and independent successor audit verified bankruptcy at tick 163,842 after 642 delivered ticks and zero completed decisions. The terminal state exactly matches D421 and D422: population 329, health 94, coverage 307, favor 0, personal savings 57, treasury -5,034, yearly collections 0, and farm workers 10. Across all four presentations from the same D419 base, native order selected `adjust_tax_up`; `rotate_half`, `rotate_one`, and `rotate_decision` selected `adjust_tax_down`. The native-order result differed by three denarii and three collections; the three rotated-order outcomes match exactly. This is clear one-state presentation dependence, while repeated-run stability and broader policy improvement remain unestablished. Run: `runs/tarraco/2026-12-26/20261226T060011.227680Z_native-order-successor_a4a440a4/`; forecast replay: `runs/tarraco/2026-12-26/20261226T060054.187186Z_native-order-forecast-replay_53fab982/`; native replay: `runs/tarraco/2026-12-26/20261226T060637.428263Z_native-successor-replay_27a44777/`.
D424 repeated D419 with native candidate order at tick 163,200. All six legal roots forecast bankruptcy after 642 ticks. The schema-valid response again selected `adjust_tax_up`, but bankruptcy occurred before the action interval could complete. Native replay and independent successor audit verified bankruptcy at tick 163,842 after 642 delivered ticks and zero completed decisions. The terminal state exactly matches D420: population 329, health 94, coverage 307, favor 0, personal savings 57, treasury -5,031, yearly collections 3, and farm workers 10. This second native-order call repeated both D420's selection and endpoint, while D421-D423's three rotated presentations selected `adjust_tax_down` and matched one another exactly. Two same-order repetitions support local repeatability; they do not establish general selection stability. Run: `runs/tarraco/2026-12-26/20261226T061137.219735Z_native-order-successor_58f5e96e/`; forecast replay: `runs/tarraco/2026-12-26/20261226T061220.594760Z_native-order-forecast-replay_6b7d580f/`; native replay: `runs/tarraco/2026-12-26/20261226T061928.702472Z_native-successor-replay_e20c3d8c/`.

D425 rebranched from D419 with `rotate_half` candidate presentation order. All six legal roots forecast bankruptcy after 642 ticks. The schema-valid response selected `adjust_tax_down`, but bankruptcy occurred before the action interval could complete. Native replay and independent successor audit verified bankruptcy at tick 163,842 after 642 delivered ticks and zero completed decisions. The terminal state exactly matches D421-D423: population 329, health 94, coverage 307, favor 0, personal savings 57, treasury -5,034, yearly collections 0, and farm workers 10. This third rotated-order call repeats their choice and endpoint; D420 and D424 native-order runs selected `adjust_tax_up` and matched each other with treasury three denarii higher and three yearly collections. Order dependence is reproduced on this state, while general stability and policy improvement remain unestablished. Run: `runs/tarraco/2026-12-26/20261226T062409.462044Z_native-order-successor_2d138f5e/`; forecast replay: `runs/tarraco/2026-12-26/20261226T062452.086272Z_native-order-forecast-replay_4c1d1c3e/`; native replay: `runs/tarraco/2026-12-26/20261226T063044.730990Z_native-successor-replay_6bd45178/`.

D426 rebranched from D419 with `rotate_one` candidate presentation order. All six legal roots forecast bankruptcy after 642 ticks. The schema-valid response selected `adjust_tax_down`, but bankruptcy occurred before the action interval could complete. Native replay and independent successor audit verified bankruptcy at tick 163,842 after 642 delivered ticks and zero completed decisions. The terminal state exactly matches D421-D425: population 329, health 94, coverage 307, favor 0, personal savings 57, treasury -5,034, yearly collections 0, and farm workers 10. This fourth rotated-order presentation repeats the tax-down choice and endpoint; D420 and D424 native-order calls selected `adjust_tax_up` and matched each other. Selection stability beyond this controlled state and policy improvement remain unestablished. Run: `runs/tarraco/2026-12-26/20261226T063703.456214Z_native-order-successor_4ae183a3/`; forecast replay: `runs/tarraco/2026-12-26/20261226T063746.217425Z_native-order-forecast-replay_35065645/`; native replay: `runs/tarraco/2026-12-26/20261226T064446.193828Z_native-successor-replay_d56eb1f3/`.

D427 repeated D419 with `rotate_decision` candidate presentation order. All six legal roots forecast bankruptcy after 642 ticks. The schema-valid response selected `adjust_tax_down`, but bankruptcy occurred before the action interval could complete. Native replay and independent successor audit verified bankruptcy at tick 163,842 after 642 delivered ticks and zero completed decisions. The terminal state exactly matches D421-D426: population 329, health 94, coverage 307, favor 0, personal savings 57, treasury -5,034, yearly collections 0, and farm workers 10. This second `rotate_decision` presentation matches D423 and the other rotated-order calls. D420 and D424 native-order calls selected `adjust_tax_up` and matched each other with treasury three denarii higher and three yearly collections. This remains one-state presentation-order evidence. Run: `runs/tarraco/2026-12-26/20261226T064727.395440Z_native-order-successor_e85cd1e9/`; forecast replay: `runs/tarraco/2026-12-26/20261226T064809.759433Z_native-order-forecast-replay_24292301/`; native replay: `runs/tarraco/2026-12-26/20261226T065335.983888Z_native-successor-replay_e6dd54dd/`.

D428 repeated D419 with native candidate order. All six legal roots forecast bankruptcy after 642 ticks. The schema-valid response selected `adjust_tax_down`, but bankruptcy occurred before the action interval could complete. Native replay and independent successor audit verified bankruptcy at tick 163,842 after 642 delivered ticks and zero completed decisions. The terminal state exactly matches D421-D427: population 329, health 94, coverage 307, favor 0, personal savings 57, treasury -5,034, yearly collections 0, and farm workers 10. Unlike D420 and D424, which used the same native presentation and selected `adjust_tax_up`, D428 selected tax-down and matched the rotated-order endpoint. Thus the earlier same-state order contrast is not repeat-stable; stochastic or other call-level variation remains unresolved. Selection stability and policy improvement are unestablished. Run: `runs/tarraco/2026-12-26/20261226T065838.153485Z_native-order-successor_298545be/`; forecast replay: `runs/tarraco/2026-12-26/20261226T065920.082578Z_native-order-forecast-replay_c7c56fdc/`; native replay: `runs/tarraco/2026-12-26/20261226T070446.328802Z_native-successor-replay_f948eeb1/`.

D429 repeated D419 with native candidate order. All six legal roots forecast bankruptcy after 642 ticks. The schema-valid response selected `adjust_tax_down`, but bankruptcy occurred before the action interval could complete. Native replay and independent successor audit verified bankruptcy at tick 163,842 after 642 delivered ticks and zero completed decisions. The terminal state exactly matches D428: population 329, health 94, coverage 307, favor 0, personal savings 57, treasury -5,034, yearly collections 0, and farm workers 10. D420/D424 selected tax-up with three denarii more treasury and three yearly collections; D428/D429 selected tax-down and match exactly. This is four native-order calls split into two matching pairs, without evidence identifying whether sampling or another call-level difference explains the split. Run: `runs/tarraco/2026-12-26/20261226T071010.037842Z_native-order-successor_d71ab040/`; forecast replay: `runs/tarraco/2026-12-26/20261226T071052.517234Z_native-order-forecast-replay_88e49af8/`; native replay: `runs/tarraco/2026-12-26/20261226T071624.531333Z_native-successor-replay_b6f61f23/`.

D430 rebranched from D419 with `rotate_half` candidate presentation order. All six legal roots forecast bankruptcy after 642 ticks. The schema-valid response selected `adjust_tax_down`, but bankruptcy occurred before the action interval could complete. Native replay and independent successor audit verified bankruptcy at tick 163,842 after 642 delivered ticks and zero completed decisions. The terminal state exactly matches the other rotated-order tax-down branches: population 329, health 94, coverage 307, favor 0, personal savings 57, treasury -5,034, yearly collections 0, and farm workers 10. This is the third matching `rotate_half` result (D421, D425, D430); all seven rotated presentations tested so far select tax-down and match exactly. Native-order calls remain split between tax-up (D420/D424) and tax-down (D428/D429). This is still one frozen state and not campaign policy improvement. Run: `runs/tarraco/2026-12-26/20261226T072117.925268Z_native-order-successor_86e9b57d/`; forecast replay: `runs/tarraco/2026-12-26/20261226T072200.032138Z_native-order-forecast-replay_2e395079/`; native replay: `runs/tarraco/2026-12-26/20261226T072728.724859Z_native-successor-replay_624193e9/`.

D431 repeated D419 with `rotate_one` candidate presentation order. All six legal roots forecast bankruptcy after 642 ticks. The schema-valid response selected `adjust_tax_down`, but bankruptcy occurred before the action interval could complete. Native replay and independent successor audit verified bankruptcy at tick 163,842 after 642 delivered ticks and zero completed decisions. The terminal state exactly matches D422 and D426: population 329, health 94, coverage 307, favor 0, personal savings 57, treasury -5,034, yearly collections 0, and farm workers 10. This is the second matching `rotate_one` response/endpoint; all eight rotated presentations tested to date select tax-down and match, while native-order calls are split. This is still one frozen state; policy improvement and general stability remain unestablished. Run: `runs/tarraco/2026-12-26/20261226T073225.441970Z_native-order-successor_f6d94534/`; forecast replay: `runs/tarraco/2026-12-26/20261226T073307.600094Z_native-order-forecast-replay_5a640b89/`; native replay: `runs/tarraco/2026-12-26/20261226T073836.189537Z_native-successor-replay_9a72c8bd/`.

D432 repeated D419 with `rotate_decision` candidate presentation order. All six legal roots forecast bankruptcy after 642 ticks. The schema-valid response selected `adjust_tax_down`, but bankruptcy occurred before the action interval could complete. Native replay and independent successor audit verified bankruptcy at tick 163,842 after 642 delivered ticks and zero completed decisions. The terminal state exactly matches D423 and D427: population 329, health 94, coverage 307, favor 0, personal savings 57, treasury -5,034, yearly collections 0, and farm workers 10. This is the second matching `rotate_decision` response and endpoint; all nine rotated presentations tested select tax-down and match. Native-order calls remain split into two tax-up and two tax-down results. Run: `runs/tarraco/2026-12-26/20261226T074331.458783Z_native-order-successor_368eeb3c/`; forecast replay: `runs/tarraco/2026-12-26/20261226T074414.384495Z_native-order-forecast-replay_2555037a/`; native replay: `runs/tarraco/2026-12-26/20261226T074943.431432Z_native-successor-replay_63d7dba5/`.

D433 repeated D419 with native candidate order. All six legal roots forecast bankruptcy after 642 ticks. The schema-valid response selected `adjust_tax_down`, but bankruptcy occurred before the action interval could complete. Native replay and independent successor audit verified bankruptcy at tick 163,842 after 642 delivered ticks and zero completed decisions. The terminal state exactly matches D428/D429: population 329, health 94, coverage 307, favor 0, personal savings 57, treasury -5,034, yearly collections 0, and farm workers 10. Native order now has two tax-up results (D420/D424) and three tax-down results (D428/D429/D433), with each group internally matching. All nine rotated-order runs select tax-down and match exactly. These are choice comparisons at one terminal-prone state, not a campaign improvement. Run: `runs/tarraco/2026-12-26/20261226T075436.023263Z_native-order-successor_0273202d/`; forecast replay: `runs/tarraco/2026-12-26/20261226T075517.836326Z_native-order-forecast-replay_5f6d1c05/`; native replay: `runs/tarraco/2026-12-26/20261226T080044.635552Z_native-successor-replay_0a52ffb1/`.

D434 repeated D419 with native candidate order. All six legal roots forecast bankruptcy after 642 ticks. The schema-valid response selected `adjust_tax_down`, but bankruptcy occurred before the action interval could complete. Native replay and independent successor audit verified bankruptcy at tick 163,842 after 642 delivered ticks and zero completed decisions. The terminal state exactly matches D428/D429/D433: population 329, health 94, coverage 307, favor 0, personal savings 57, treasury -5,034, yearly collections 0, and farm workers 10. Native-order results now stand at two tax-up and four tax-down; the four tax-down results match exactly. All ten rotated-order runs select tax-down and match exactly. The initial order contrast has not repeated; variation remains possible within native order. Run: `runs/tarraco/2026-12-26/20261226T080554.236932Z_native-order-successor_48f220b1/`; forecast replay: `runs/tarraco/2026-12-26/20261226T080636.843748Z_native-order-forecast-replay_f4abe2c8/`; native replay: `runs/tarraco/2026-12-26/20261226T081205.446377Z_native-successor-replay_66c4b2f4/`.

D435 repeated D419 with `rotate_one` candidate presentation order. All six legal roots forecast bankruptcy after 642 ticks. The schema-valid response selected `adjust_tax_down`, but bankruptcy occurred before the action interval could complete. Native replay and independent successor audit verified bankruptcy at tick 163,842 after 642 delivered ticks and zero completed decisions. The terminal state exactly matches D422/D426/D431: population 329, health 94, coverage 307, favor 0, personal savings 57, treasury -5,034, yearly collections 0, and farm workers 10. This is the third matching `rotate_one` result; all eleven rotated-order calls now select tax-down and match exactly. Native-order calls are six tax-down and two tax-up. Run: `runs/tarraco/2026-12-26/20261226T081712.302578Z_native-order-successor_311dc406/`; forecast replay: `runs/tarraco/2026-12-26/20261226T081753.824814Z_native-order-forecast-replay_2373586b/`; native replay: `runs/tarraco/2026-12-26/20261226T082322.376346Z_native-successor-replay_d12af68e/`.

D436 rebranched from D419 with `rotate_half` candidate presentation order. All six legal roots forecast bankruptcy after 642 ticks. The schema-valid response selected `adjust_tax_down`, but bankruptcy occurred before the action interval could complete. Native replay and independent successor audit verified bankruptcy at tick 163,842 after 642 delivered ticks and zero completed decisions. The terminal state exactly matches D421/D425/D430: population 329, health 94, coverage 307, favor 0, personal savings 57, treasury -5,034, yearly collections 0, and farm workers 10. This is the fourth matching `rotate_half` result. All twelve rotated-order calls select tax-down and match exactly; native-order calls remain split two tax-up and four tax-down. Run: `runs/tarraco/2026-12-26/20261226T082815.597774Z_native-order-successor_2f077245/`; forecast replay: `runs/tarraco/2026-12-26/20261226T082857.510850Z_native-order-forecast-replay_20671ab2/`; native replay: `runs/tarraco/2026-12-26/20261226T083426.894350Z_native-successor-replay_28dcf51a/`.

D437 repeated D419 with `rotate_decision` candidate presentation order. All six legal roots forecast bankruptcy after 642 ticks. The schema-valid response selected `adjust_tax_down`, but bankruptcy occurred before the action interval could complete. Native replay and independent successor audit verified bankruptcy at tick 163,842 after 642 delivered ticks and zero completed decisions. The terminal state exactly matches D423/D427/D432: population 329, health 94, coverage 307, favor 0, personal savings 57, treasury -5,034, yearly collections 0, and farm workers 10. This is the third matching `rotate_decision` result; all thirteen rotated-order calls select tax-down and match exactly. Native-order outcomes remain two tax-up and four tax-down. Run: `runs/tarraco/2026-12-26/20261226T083926.758015Z_native-order-successor_e7fcfde4/`; forecast replay: `runs/tarraco/2026-12-26/20261226T084007.843699Z_native-order-forecast-replay_d7f162dd/`; native replay: `runs/tarraco/2026-12-26/20261226T084531.277537Z_native-successor-replay_36f2c70c/`.
