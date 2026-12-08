# Native JSON with candidate-keyed evidence

> **For agentic workers:** Use superpowers:executing-plans inline.

**Goal:** Address the observed ordinal-value error and tool-format truncation in
one explicitly new comparison interface, without salvaging prior replies.
**Architecture:** Pydantic AI NativeOutput sends JSON Schema response_format to
self-hosted Ollama. Each quote explicitly names its candidate; quote order is
irrelevant. Preserve exact native grounding, pair domain, complete inventory and
all accepted data/type/key constraints. **Spec:** This document.

## Contract

Reuse immutable two-pair native inputs and all 23 full metric names/absolute
values at800/1600/4800, base/calendar/goals, all macro metadata and full45-ID
inventory. Only output-mode instructions change; candidates may still reverse.
Output exactly horizon_ticks, comparison_field, quotes and candidate_id.
quotes is exactly two objects with candidate_id and strict integer value, covering
both pair IDs exactly once. Validate each by candidate identity against native
checkpoint values, independently of input/output order. If differing facts exist,
the cited field/horizon must distinguish them. No direction or winning answer is
prescribed; a valid quote is not proof of a good preference or hidden reasoning.

Native request must have response_format.type=json_schema with the complete
supplied strict host schema; no tools/tool_choice or fallback JSON-object mode.
Accept only complete stop content containing one exact JSON object. Never use
reasoning text or repair fenced/partial/duplicate-key output. Keep strict Pydantic
validation and independent raw checks even when server grammar constrains shape.
JSON-schema shape cannot enforce native factual correctness by itself.

## Profiles and bounds

Run Qwen then Phi sequentially, each a separate cohort with at most six calls:
0A,1B,0B,1A,0A,1A. Stop each cohort at its first invalid/unsafe/wrong-witness/
timeout response; do not fill missing conditions or retry. Failure of one model
does not become a retry through another. Native model snapshots, identities,
aliases and complete raw records remain separate. Both use the same new keyed
interface, instructions and facts; model templates/defaults/tokenizers differ.

Same pinned weights and profiles as prior canaries, Ollama0.16.2 and dependency
versions. Seed20261122, temperature .7, top_p .8, top_k20, min_p0, context8192,
output256, effort none, deadline170s, output+safety384; prompt<=7808. One HTTP
attempt per request, zero SDK/output retries. No new downloads or server changes.
Exact A request repeats and per-pair choice agreement are component requirements.
Observe resource placement/memory; incomplete resources are not a fully verified
profile. Preserve valid-response/harness failures as inconclusive, not bad model
output. No native environment/action or full-menu policy follows this canary.

This bundles mode and witness-interface changes; do not attribute improvement
causally to only one. A passed component admits later staged full-domain work,
not an automatic native winner or arbitrary pruning. No score/vote/build-order,
rule or population-cap change. Continue until interrupted or unable to progress.

## Work and evidence

New ignored helpers keyed_pair.py, native_pair_transport.py,
native_pair_profiles.py, probe_native_pair.py, audit_native_pair.py and tests.
Archive/hash full executed source closure and pinned native/control inventories.

- [ ] Red/green keyed validation: quote order accepted; swapped values, duplicate
  IDs, wrong IDs/types/fields, missing/extra and non-discriminating quotes reject.
- [ ] SDK NativeOutput mocks prove actual response_format placement/full schema,
  absence of tools, strict typed+raw parsing, failures/zero retries, exact repeats
  and all native facts. Independent decoder and fresh read-only review.
- [ ] Commit before inference; run the bounded cohorts, independently audit
  resource/model/source/witness validity, report limits and proceed based on data.

Sources: [Pydantic AI self-hosted Ollama native support](https://pydantic.dev/docs/ai/api/models/ollama/),
[NativeOutput semantics](https://pydantic.dev/docs/ai/core-concepts/output/).
Installed2.71.0 NativeOutput signature confirms strict and template controls;
actual emitted wire still needs the mock proof above.

Pre-inference ruling: NativeOutput(strict=True) is requested, but installed SDK
omits the OpenAI strict marker for Ollama. The actual0.16.2 compatibility struct
only reads json_schema.schema and forwards that schema as the native format;
it does not read a strict option. Require the complete schema (including required
fields, additionalProperties=false and all native host validators), permit the
observed absent marker, reject explicit false, and retain strict=True in the
NativeOutput configuration. No accepted output/domain/witness rule changes.
First SDK mock blocks before HTTP on the incorrect marker assumption and remains
preserved. Code evidence:
[Ollama0.16.2 JsonSchema/conversion](https://github.com/ollama/ollama/blob/v0.16.2/openai/openai.go).

Pre-inference validation: keyed validator tests pass. Actual SDK mocks accept six
valid cases and reject fourteen malformed, wrong-domain, wrong-type or incorrect
native-witness cases, with one mocked HTTP attempt each and zero live calls:
`runs/native-keyed-sdk-validation/20261129T105020.690983Z/`.
Fresh independent review found incomplete schema checks, four missing imported
source files and transport failures incorrectly counted as negative model
evidence. Red/green regression controls now cover all three. Complete schemas
are compared exactly and independently in transport and auditor; Qwen receives
inline objects with titles, Phi receives equivalent objects through $defs with
titles removed by the installed SDK's model-specific transformer. No semantic
constraint is dropped. Imported source paths are archived and existence checked.
Deadline, missing response, HTTP, partial-body, wrong-model and harness outcomes
remain inconclusive model evidence.

Final complete mocked cohorts independently pass all source, wire and native
fact checks (mock success never qualifies as a real model profile pass):
`runs/planner-input-probes/2026-11-29/20261129T105212.703401Z_native-keyed-qwen_837b5c9e/`
and `runs/planner-input-probes/2026-11-29/20261129T105218.575143Z_native-keyed-phi_563f34bb/`.
No real inference has run for this interface at this checkpoint.

Real result: Qwen passed all six calls, with correct native quotes, both row
orders and exact request repeats choosing wait over the extra granary and
housing over wait. Independent model/source/resource audit passes:
`runs/planner-input-probes/2026-11-29/20261129T105321.680056Z_native-keyed-qwen_01ddc4bb/`.
Prompt usage was 1,971 or 1,984 tokens, well inside the unchanged allowance.
The identical first request produced different valid fields on repeat but the
same choice; choice consistency is the declared gate, not byte-identical output.

Phi stopped at its first complete schema-valid JSON response: it quoted 628
market-food units for wait at 1,600 ticks, where the native value is 728. The
independent audit classifies an incorrect native witness; component stability
is unassessed and profile_canary_passed=false:
`runs/planner-input-probes/2026-11-29/20261129T105704.112828Z_native-keyed-phi_27aec44d/`.
One request/response, prompt 1,799 tokens, completion 95 tokens, 59.8 seconds
including worker startup. Neither cohort executed a game action.
