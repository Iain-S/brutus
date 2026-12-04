import unittest

from runs.native_terminal_forecasts import (
    classify_forecast_end,
    resolve_horizon_point,
    terminal_outcomes,
)


class NativeTerminalForecastTests(unittest.TestCase):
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
