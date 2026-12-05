# Phi4-mini grounded-pair profile canary

> **For agentic workers:** Use superpowers:executing-plans inline.

**Goal:** Evaluate an alternative local model on the exact grounded-pair interface
that Qwen failed, without changing facts, witness rules or native execution gates.
**Architecture:** New profile metadata/alias helper and copied probe/audit route
the existing pair transport to Phi weights. Hold the two pairs, six conditions,
instructions, explicit serving/sampling limits and typed/raw ground truth fixed.
No native action is authorized by this component. **Spec:** This document plus
the frozen input/witness contract in the grounded-pair canary plan.

## Fixed model and limits

Model phi4-mini:3.8b-q4_K_M, full observed digest
`78fad5d182a7c33065e153a5f8ba210754207ba9d91973f57dffa7f487363753`.
Ollama0.16.2 unchanged. Source acquisition archive:
`runs/model-profile-acquisition/20261129T101110.427733Z/`.
Verify original Qwen/thinking identities too. Preserve raw Phi show metadata,
template, model_info, capabilities, details, FROM weight blob and override map.
Missing parameters means no explicit override map was returned; runtime defaults
still exist. Alias may add only context8192/top_k20/min_p0. Model-specific template
and implicit defaults differ; this tests profile usability, not a pure parameter
count or causal weight-only intervention. No server upgrade or package change.

Same six conditions0A/1B/0B/1A/0A/1A, two historical-control-derived pairs, complete
45-ID inventory and all pair native fields. Same exact five-field witness output,
native value/difference validation and canonical pair enum. Hold seed20261122,
temperature .7, top_p .8, output256, effort none, deadline170s and reserve384;
actual prompt usage<=7808. Six requests maximum, one attempt each, no retries,
repair, vote or expected winning answer. Stop first invalid/unsafe/witness/timeout
failure. Require exact A repeats and per-pair agreement to pass component.
No native environment/action/save or whole-menu policy claim even if it passes.

Capture api/ps placement and available host memory before/after calls, clearly as
observations rather than guarantees. Model file size does not prove resident
memory fit. Resource-observation failure is distinct from invalid model output.
Raw transport receipts, native facts, source hashes, both model identities and
alias cleanup must independently audit; preserve setup and harness errors.

## Work

Ignored new helpers: phi_profile.py, probe_phi_pair.py, audit_phi_pair.py and
profile tests. Reuse immutable grounded_pair.py/pair_transport.py and native
input archive. Do not alter any prior source or failed record.

- [x] Red/green metadata tests for missing overrides, wrong digest, changed
  template/defaults/weights and alias overrides; mocked full six-call and
  rejected-first-witness audits with correct profile routing and source closure.
- [x] Fresh read-only review, fix findings, commit before generation.
- [ ] Run six-call profile canary, independently audit facts/wire/profile/resource
  observations and cleanup. Record validity versus choice quality separately.
- [ ] Continue to a separately scoped keyed-ID witness or full-menu mechanism
  based on results; do not stop at the checkpoint unless interrupted or blocked.

## Sources and ledger

[Official model](https://ollama.com/library/phi4-mini),
[tags/size](https://ollama.com/library/phi4-mini/tags),
[Microsoft model card](https://huggingface.co/microsoft/Phi-4-mini-instruct).
MIT license; official Ollama minimum0.5.13+. Installed show has completion/tools.
No evidence yet that Phi outperforms Qwen here. No Phi generation has run.

Five metadata/resource tests pass after red/green implementation. Tests cover
absent versus malformed override maps, exact model/digest/server, altered
template/FROM/defaults, missing memory/placement evidence and accepted placement
alias/context/digest binding. A fixture originally changed a FROM comment rather
than the actual FROM line; it is corrected before claiming weight-guard coverage.
Actual API alias create/show/delete preflight verifies source identity and only
the three declared overrides, with zero generation:
`runs/phi-alias-preflight/20261129T101616.829370Z/`.

Review finds resource snapshots were checked only for presence. Fixed audit
validates memory and placement shape/limits, requires accepted-call alias/context/
family/digest binding, and separately reports resource status. Missing resources
make overall evidence unverified while preserving model evidence; a profile pass
requires complete resources, real calls and a passed component. Follow-up review
finds no remaining material issue. Before/after observations are not peak memory.

Final six-call mocked wire/native-fact audit:
`runs/planner-input-probes/2026-11-29/20261129T102059.296945Z_phi-grounded-pair_c0b034fa/`.
Mock resource status is not_observed_mock and profile_canary_passed=false.
Wrong-first-witness mock stops after one request/response and independently
classifies the incorrect native quote:
`runs/planner-input-probes/2026-11-29/20261129T102105.177422Z_phi-grounded-pair_eac364c6/`.
Compilation and temporary-environment pip check pass. Common pair SDK validation
is unchanged from the prior four-valid/ten-rejected fixture. No Phi generation yet.

Actual cohort stopped after its first request/response:
`runs/planner-input-probes/2026-11-29/20261129T102232.216288Z_phi-grounded-pair_dc8655d0/`.
Phi produced prose, no tool call, and exhausted the 256-token output cap
(prompt 2,002 tokens, 105.9 seconds, finish_reason=length). No answer was accepted
or salvaged. Independent model/source/resource evidence verifies the failed
output gate; pair stability remains unassessed. Placement showed context 8,192
and 2,912,444,416 bytes in VRAM out of 4,094,235,648 model bytes; this is an
observation after the call, not a peak-memory measurement. No native action ran.
