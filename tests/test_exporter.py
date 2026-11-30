"""Tests for CSV export functionality."""
import csv
import os
import tempfile
import unittest
from portfolio.exporter import export_to_csv

class TestPortfolioExporter(unittest.TestCase):
    def setUp(self):
        self.temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".csv")
        self.temp_file.close()

    def tearDown(self):
        if os.path.exists(self.temp_file.name):
            os.remove(self.temp_file.name)

    def test_export_to_csv(self):
        positions = [
            {"coin_id": "sui", "amount": 100.0, "buy_price": 2.0},
            {"coin_id": "btc", "amount": 0.5, "buy_price": 60000.0}
        ]
        prices = {"sui": 3.0, "btc": 70000.0}

        out_path = export_to_csv(self.temp_file.name, positions, prices)
        self.assertTrue(os.path.exists(out_path))

        with open(out_path, "r", encoding="utf-8") as f:
            reader = list(csv.reader(f))
            self.assertEqual(len(reader), 3) # header + 2 rows
            headers = reader[0]
            self.assertIn("coin_id", headers)
            self.assertIn("pnl_usd", headers)

            row_sui = reader[1]
            self.assertEqual(row_sui[0], "sui")
            self.assertEqual(float(row_sui[1]), 100.0)

if __name__ == "__main__":
    unittest.main()
