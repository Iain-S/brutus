# Native Terminal Forecasts Design

## Intent

Keep the complete legal-root Tarraco menu usable when a forecast reaches native
victory or defeat before the shared 4,800-tick horizon. D166 is the concrete
case: `add_market_district_0` ended in native defeat at tick 4,533. The current
replay gate rejects any forecast shorter than 4,800 ticks, so no model request
was made.

## Goals

- Retain every legal root and the existing 800, 1,600, and 4,800 comparison
  horizons.
- Accept a shorter branch only when Julius reports a genuine native terminal
  win or loss. Record its exact terminal tick and outcome.
- Independently replay each action through that terminal step and verify its
  terminal state, checkpoints, diagnostics, map, and rollback.
- Show terminal tick and outcome in the indexed grounded menu. For horizon
  points after a terminal event, carry forward the terminal state as an
  absorbing outcome; execute no actions after termination.
- Continue to reject truncation, failed macros, unexplained early stops, and
  incomplete or mismatching replay evidence.

## Non-goals

- Change game rules, mission goals, the 800-tick delivery interval, legal-root
  generation, indexed response schema, or the 7,808-token limit.
- Treat a shortened nonterminal simulation as complete.
- Claim a strategy improvement from one selected root.

## Approaches

1. **Accept independently verified native terminal endpoints (chosen).** Keep
   the common 4,800-tick maximum and all legal roots. A win or loss may end a
   branch earlier; replay records the exact end step. Later comparison points
   use the terminal state and the menu explicitly lists terminal tick/status.
   This preserves the shared comparison grid and gives the model the actual
   failure outcome.
2. **Shorten the shared horizon.** This avoids early endpoints but discards
   information about the impending native defeat and makes later comparisons
   less predictive.
3. **Drop roots that terminate early.** This hides a legal action's real
   consequence and changes the complete legal choice domain, so it does not fit
   the campaign protocol.

## Contract

- A complete branch has exactly 4,800 actions, six regular checkpoints, and
  status `completed`.
- An early branch is valid only if the final action has `terminated=true`,
  `truncated=false`, and status `won` or `lost`. Its exact terminal endpoint is
  stored once, and regular checkpoints exist only at 800-tick boundaries that
  the simulation reached. No synthetic action rows or checkpoints are added.
- Forecast replay must match every primitive row and endpoint from a fresh
  native process. Terminal endpoints are included in the replay receipt and
  input pins.
- The packed menu adds ordered `terminal_outcomes` entries containing root ID,
  actual terminal tick, and native status. Comparison values at later horizons
  use the unchanged terminal metrics. Prompt text explains this absorbing-state
  convention.
- Audits rebuild the menu from the verified branch evidence and reject missing,
  extra, reordered, or inconsistent terminal metadata.

## Constraints

Use the repository's existing Python, Gymnasium C API, pinned native DLL, run
archives, compact indexed menu, and independent replay/audit tools. Preserve
unrelated staged or unstaged files. Keep the implementation source-pinned in
the generated run evidence.

## Acceptance evidence

The D166 retry must independently replay all 48 roots, including the market
branch's native defeat at tick 4,533, pass the 7,808-token indexed model gate,
deliver exactly 800 native ticks, pass independent successor replay and audit,
and record its result before a later decision starts.
