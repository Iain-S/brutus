# Native win-horizon feasibility guard

**Goal:** Prevent future win attempts with an administrative tick budget that
cannot possibly satisfy native yearly peace progression. This does not change
native victory rules, ratings, population or model strategy.

Read-only source audit establishes 9600 ticks/year (50 ticks/day,16days/month,
12months/year), annual peace updates with maximum+5, and all enabled victory
thresholds required. Frozen state is tick16800, peace2, peace goal30. Only three
year boundaries remain below40000, so even the optimistic peace ceiling is17.
Six more maximum-gain updates imply an optimistic earliest tick67200; actual
early streak gains/penalties may delay it. Existing short diagnostics remain
valid but cannot be promoted as whole-win attempts.

Implement only ignored runs/ utilities: a pure necessary-budget guard with
red/green boundary tests and a native source-prefix replay under max_ticks200000.
Check the pinned original DLL, exact16800 primitive results, full base state,
all six diagnostics/maps and source trace provenance. Compare to the already
verified source; no new policy root or future idle continuation is selected.
This checks admission to a future longer episode, not a win or strategy result.
Preserve raw native trace, actual base save, diagnostics and any failure.

The helper must describe the lower bound as necessary, not sufficient. A budget
above it does not establish solvency, peaceful continuity or any other goal.
Future actual controller protocol may use administrative max_ticks200000; its
per-decision action/forecast/call budgets still need separate explicit bounds.
Do not change tracked engine or planner defaults during this isolated proof.

Source evidence: src/game/time.c, src/city/ratings.c annual peace function,
src/city/victory.c and the pinned16800-tick archive. Record source SHA/DLL and
focus test coverage on exact boundary math, ratings already at goal and invalid
inputs. Native validation uses canonical Conda interpreter and explicit original
data/library paths from ignored local configuration. No model calls.

Validation: seven focused boundary/domain tests pass. Native prefix replay under
the larger administrative limit completed all 16,800 original ticks, with exact
parsed primitive trace rows, full base state, six diagnostics and map hashes:
`runs/tarraco/2026-11-29/20261129T103243.078437Z_native-higher-cap-prefix_f57da443/`.
No future policy action was selected or delivered. The original failed archive
is retained: its cross-process fingerprint assertion exposed that fingerprints
contain process-local identity. The corrected proof uses portable native state
and trace comparisons. The peace lower bound is necessary, never sufficient.
