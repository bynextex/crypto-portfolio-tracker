"""Tests for portfolio analytics and math calculations."""
import unittest
from portfolio.calculator import calculate_portfolio_metrics

class TestPortfolioCalculator(unittest.TestCase):
    def test_empty_portfolio(self):
        res = calculate_portfolio_metrics([], {})
        self.assertEqual(res["total_cost_basis"], 0.0)
        self.assertEqual(res["total_current_value"], 0.0)
        self.assertEqual(res["total_pnl_usd"], 0.0)
        self.assertEqual(res["total_pnl_pct"], 0.0)
        self.assertEqual(res["asset_count"], 0)

    def test_single_asset_gain(self):
        positions = [{"coin_id": "sui", "amount": 200.0, "buy_price": 2.0}]
        prices = {"sui": 3.0}
        res = calculate_portfolio_metrics(positions, prices)

        self.assertEqual(res["total_cost_basis"], 400.0)
        self.assertEqual(res["total_current_value"], 600.0)
        self.assertEqual(res["total_pnl_usd"], 200.0)
        self.assertEqual(res["total_pnl_pct"], 50.0)
        self.assertEqual(res["items"][0]["allocation_pct"], 100.0)

    def test_multi_asset_allocations(self):
        positions = [
            {"coin_id": "btc", "amount": 1.0, "buy_price": 50000.0},
            {"coin_id": "eth", "amount": 10.0, "buy_price": 3000.0},
        ]
        prices = {"btc": 60000.0, "eth": 4000.0}
        res = calculate_portfolio_metrics(positions, prices)

        # BTC val = 60000, ETH val = 40000 -> Total = 100000
        self.assertEqual(res["total_current_value"], 100000.0)
        self.assertEqual(res["total_cost_basis"], 80000.0)
        self.assertEqual(res["total_pnl_usd"], 20000.0)
        self.assertEqual(res["total_pnl_pct"], 25.0)

        # Check weights
        self.assertEqual(res["items"][0]["allocation_pct"], 60.0)
        self.assertEqual(res["items"][1]["allocation_pct"], 40.0)

if __name__ == "__main__":
    unittest.main()
