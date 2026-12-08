import unittest
import sys
from pathlib import Path

from runs.native_terminal_forecasts import (
    classify_forecast_end,
    checkpoint_ticks,
    resolve_horizon_point,
    terminal_outcomes,
)
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "runs"))
import compact_menu_codec_v4 as index_codec
import compact_menu_codec as complete_codec


def menu_table():
    fields = {f"f{i}": f"native_{i}" for i in range(23)}
    baseline = {key: 0 for key in fields}
    return {
        "decision_id": 166,
        "native_victory_goals": {},
        "field_names": fields,
        "base": baseline,
        "calendar": {},
        "charged_horizon_ticks": [800, 1600, 4800],
        "native_ticks_per_month": 800,
        "wait_outcomes": [dict(baseline) for _ in range(3)],
        "legal_roots": [{"id": "wait", "macro": {}, "overrides": [{}, {}, {}]}],
        "unavailable": [],
        "terminal_outcomes": [{"id": "loss", "ticks": 4533, "status": "lost"}],
    }


class NativeTerminalForecastTests(unittest.TestCase):
    def test_indexed_codec_preserves_terminal_outcomes(self):
        table = menu_table()
        compact = complete_codec.encode(table)
        self.assertEqual(index_codec.decode(index_codec.encode(compact)), compact)

    def test_codec_rejects_malformed_terminal_metadata(self):
        table = menu_table()
        table["terminal_outcomes"] = [{"id": "loss", "ticks": 4533, "status": "completed"}]
        with self.assertRaises(ValueError):
            index_codec.encode(complete_codec.encode(table))

    def test_accepts_native_defeat_at_actual_tick(self):
        self.assertEqual(
            classify_forecast_end(4533, 4800, "lost", True, False),
            "terminal",
        )

    def test_accepts_native_victory_on_regular_horizon(self):
        self.assertEqual(
            classify_forecast_end(1600, 4800, "won", True, False),
            "terminal",
        )

    def test_accepts_nonterminal_full_horizon(self):
        self.assertEqual(
            classify_forecast_end(4800, 4800, "completed", False, False),
            "completed",
        )

    def test_rejects_truncation_even_when_marked_terminal(self):
        with self.assertRaises(ValueError):
            classify_forecast_end(4533, 4800, "lost", True, True)

    def test_rejects_unexplained_nonterminal_short_forecast(self):
        with self.assertRaises(ValueError):
            classify_forecast_end(4533, 4800, "completed", False, False)

    def test_uses_terminal_endpoint_as_absorbing_horizon_value(self):
        endpoint = {"ticks": 4533, "status": "lost", "population": 280}
        self.assertIs(
            resolve_horizon_point({800: {"population": 349}}, endpoint, 4800),
            endpoint,
        )

    def test_prefers_real_checkpoint_before_terminal_endpoint(self):
        point = {"ticks": 4000, "status": "completed", "population": 300}
        endpoint = {"ticks": 4533, "status": "lost", "population": 280}
        self.assertIs(resolve_horizon_point({4000: point}, endpoint, 4000), point)

    def test_checkpoints_stop_at_last_reached_800_tick_boundary(self):
        self.assertEqual(checkpoint_ticks(4533), (800, 1600, 2400, 3200, 4000))

    def test_full_horizon_keeps_all_six_checkpoints(self):
        self.assertEqual(checkpoint_ticks(4800), (800, 1600, 2400, 3200, 4000, 4800))

    def test_terminal_outcomes_preserve_root_order_and_actual_ticks(self):
        branches = [
            {"candidate_id": "wait", "ticks": 4800, "status": "completed"},
            {"candidate_id": "add_market_district_0", "ticks": 4533, "status": "lost"},
        ]
        self.assertEqual(
            terminal_outcomes(branches),
            [{"id": "add_market_district_0", "ticks": 4533, "status": "lost"}],
        )


if __name__ == "__main__":
    unittest.main()
