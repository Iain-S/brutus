# Compact Housing Recovery on Crowded Maps

## Intent

The Tarraco planner currently exposes `expand_housing` only when a large
three-wide starter strip is available. Decision 69 had no such strip, even
though the engine may still permit isolated homes beside connected roads.
Add a bounded, grounded fallback so population recovery can remain in the
legal candidate set on a crowded map.

## Approaches

1. **Compact housing fallback (chosen):** keep the full starter settlement as
   the first choice; if it has no legal site, find up to six one-tile housing
   placements beside entry-connected roads, refreshing the map after each
   native preview step. This is a Python planner change and preserves all Gym
   action and native rules.
2. **Demolition through the Gym API:** add a new C action for reclaiming space.
   This could unlock farms and roads, but changes the C API and broadens the
   verification surface before establishing that connected housing alone
   cannot help.
3. **Restart at an earlier state:** avoids the crowded map but does not repair
   the planner's inability to adapt later.

## Requirements

- Preserve the existing `expand_housing` starter macro whenever it succeeds.
- Only place homes beside roads connected to the mission entry.
- Use existing `building_plan` geometry and the native Gym preview; do not
  bypass terrain, building, access, budget, or forecast validation.
- Limit fallback construction to six homes and the established 128-action
  macro bound.
- Generate the fallback under a snapshot and restore it before candidate
  preview; the real selected action is still independently forecast and
  replayed.
- If no home is feasible, keep `expand_housing` unavailable with an explicit
  reason and leave all other candidates unchanged.
- Do not claim campaign progress unless a fresh decision is accepted, delivered
  natively, replayed, and audited.

## Non-goals

- No demolition, bridge, or C Gym action additions.
- No changes to indexed response schemas, candidate ordering, or audit gates.
- No claim that six additional homes can satisfy Tarraco's population goal;
  forecasts and successive audited decisions determine that.

## Implementation

Add `compact_housing_plan(env, mission, radius, max_homes=6)` in
`python/julius_gym/planner.py`. It repeatedly reads the current map inside an
environment snapshot, calls `building_plan(..., BUILD_HOUSING, 1)`, applies
each proposed action through `env.step_at`, and records only engine-successful
actions. Restore the snapshot before returning the action list. The existing
`expand_housing` proposal tries `starter_plan` first and falls back only when
that raises a placement `RuntimeError`.

## Verification

Focused tests cover unchanged use of the full starter plan, compact fallback
placement, unique home sites, snapshot restoration, and clean unavailability
when no connected homes fit. The next fresh Tarraco preparation must show the
new root only if native previews pass; its candidate forecasts must then be
reviewed before any single model call. Continue only with independent native
replay and successor audit.
