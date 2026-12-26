# Long-cap native forecasts Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [x]`) syntax for tracking.

**Goal:** Establish whether every frozen short native forecast is unchanged when the administrative episode cap is 200000 ticks.

**Architecture:** Add only an ignored helper and focused proof controls. Replay the pinned 16800-action source from campaign rank 3, retain actual results before comparisons, then invoke the unchanged `compact_menu_pilot.prepare_case` to generate all 45 root forecasts and restore the base. Compare all root metadata/actions, 270 complete checkpoint states and all parsed branch traces against the pinned source.

**Tech Stack:** Python, existing ctypes Gym integration, original native shared library and Caesar III assets.

**Spec:** Parent task instructions and `docs/superpowers/plans/2026-11-29-native-win-horizon.md`.

## Global Constraints

Only this new plan, `runs/prepare_long_cap_case.py` and `runs/check_long_cap_case.py` may be created. Preserve existing helpers, archived runs, staged work and native rules. Use the canonical interpreter and explicit original data/library paths from local configuration. Pin the original DLL SHA256 `0f87723c4f6190b44e20fecde86bc5fb133184bc98a3bd6304297fca0936863a` and frozen case inventory `d6f738703dce5e43fc1f72ff130645db7d8d3ccde407fb574a6d4df40fd44f06`. No model calls, continuation policy, commit or push.

## Review Focus

- Changed checkpoint diagnostics/maps must fail full-state equality.
- Changed branch primitive results or flags must fail parsed trace equality.
- Missing/reordered roots or metadata must fail exact comparison.
- Cross-process candidate fingerprints are excluded only as process-local tokens; portable base/map hashes remain exact.
- Failure must retain actual prefix trace, live-state save/diagnostics and partial forecast files.

### Task 1: Native forecast invariance proof

- [x] Write focused controls proving exact comparison accepts an identical case and rejects changed checkpoint state, primitive flags, root actions and case metadata; run red.
- [x] Implement exact case comparison and canonical native replay in the new ignored helper; run controls green.
- [x] Archive/hash the imported repository source closure, all 11 Gym modules, native C/header sources and DLL identity before replay.
- [x] Replay the actual 16800-action prefix, persisting each result before assertions, and verify full base/six diagnostics/map hash.
- [x] Regenerate 45 forecasts with unchanged `prepare_case`, then compare 270 full checkpoint states and all branch traces. Check full base restoration and original source/archive hashes again.
- [x] Preserve base/end saves, diagnostic exports, raw traces and failure metadata. Report simulated forecast ticks separately from actual 16800 policy ticks.
- [x] Request fresh native-only review; report limitations and leave changes uncommitted.

Ruling: execute inline because this is one sequential proof task; the parent coordinates the independent model cohort and final review. The higher cap does not establish victory, solvency or policy quality.


## Execution result

Native archive: `runs/tarraco/2026-11-29/20261129T111434.893529Z_long-cap-all-native-forecasts_a365cbf5`.
All 45 roots, 270 complete checkpoint states and 216000 parsed counterfactual primitive results matched exactly. The actual 16800 primitive prefix and full restored base, six diagnostics and saved map hash matched the frozen source. All 762 archived repository source files, including all 11 Gym modules, and the copied DLL passed hash checks.

Fresh review found that dictionary equality did not independently reject root insertion-order changes. Added a reordered-roots negative control (observed red, then green); all six focused controls pass. The original immutable native archive is preserved with its original validator source. A strengthened offline audit in `runs/long-cap-forecast-audit-20261129/` archives the corrected validator and tests, explicitly verifies ordered root items, and references the original native manifest hash. Fresh review independently verified this supplement and found no remaining material issues.

Ruling: do not repeat native simulation after the validator-only correction; the immutable actual root order, branch traces and checkpoint states were independently verified, and the strengthened offline audit preserves both validator versions. No additional native ticks are needed to establish insertion-order equality of saved evidence.

Actual policy history remains 16800 ticks; new/future policy ticks and model calls are zero. This proves invariance of the existing 4800-tick forecasts at one frozen state under the higher administrative cap. It does not establish a longer-horizon win, strategic improvement or viability of a future controller. No commit or push was performed.
