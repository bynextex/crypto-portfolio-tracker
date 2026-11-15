"""Tests for local portfolio storage."""
import os
import tempfile
import unittest
from portfolio.storage import PortfolioStorage

class TestPortfolioStorage(unittest.TestCase):
    def setUp(self):
        self.temp_file = tempfile.NamedTemporaryFile(delete=False)
        self.temp_file.close()
        self.storage = PortfolioStorage(self.temp_file.name)

    def tearDown(self):
        if os.path.exists(self.temp_file.name):
            os.remove(self.temp_file.name)

    def test_add_and_load(self):
        self.storage.add_position("sui", 100.0, 2.50)
        positions = self.storage.list_positions()
        self.assertEqual(len(positions), 1)
        self.assertEqual(positions[0]["coin_id"], "sui")
        self.assertEqual(positions[0]["amount"], 100.0)
        self.assertEqual(positions[0]["buy_price"], 2.50)

    def test_weighted_average_price(self):
        self.storage.add_position("btc", 1.0, 40000.0)
        self.storage.add_position("btc", 1.0, 60000.0)
        data = self.storage.load()
        self.assertEqual(data["btc"]["amount"], 2.0)
        self.assertEqual(data["btc"]["buy_price"], 50000.0)

    def test_remove_position(self):
        self.storage.add_position("eth", 5.0, 2500.0)
        self.assertTrue(self.storage.remove_position("eth"))
        self.assertFalse(self.storage.remove_position("eth"))
        self.assertEqual(len(self.storage.list_positions()), 0)

if __name__ == "__main__":
    unittest.main()
