"""Portfolio persistence module using local JSON storage."""
import json
import os
from typing import Dict, Any, List

DEFAULT_STORAGE_FILE = "portfolio.json"

class PortfolioStorage:
    def __init__(self, filepath: str = DEFAULT_STORAGE_FILE):
        self.filepath = filepath

    def load(self) -> Dict[str, Dict[str, float]]:
        """Load portfolio data from JSON file. Returns empty dict if file not found."""
        if not os.path.exists(self.filepath):
            return {}
        try:
            with open(self.filepath, "r", encoding="utf-8") as f:
                data = json.load(f)
                return data if isinstance(data, dict) else {}
        except (json.JSONDecodeError, OSError):
            return {}

    def save(self, data: Dict[str, Dict[str, float]]) -> None:
        """Save portfolio data to JSON file."""
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, sort_keys=True)

    def add_position(self, coin_id: str, amount: float, buy_price: float) -> Dict[str, float]:
        """Add or update an asset position with weighted average buy price."""
        data = self.load()
        coin_key = coin_id.lower().strip()

        if coin_key in data:
            prev = data[coin_key]
            prev_amt = prev.get("amount", 0.0)
            prev_price = prev.get("buy_price", 0.0)
            new_amt = prev_amt + amount
            if new_amt > 0:
                avg_price = ((prev_amt * prev_price) + (amount * buy_price)) / new_amt
            else:
                avg_price = buy_price
            data[coin_key] = {"amount": round(new_amt, 8), "buy_price": round(avg_price, 4)}
        else:
            data[coin_key] = {"amount": round(amount, 8), "buy_price": round(buy_price, 4)}

        self.save(data)
        return data[coin_key]

    def remove_position(self, coin_id: str) -> bool:
        """Remove a coin position completely. Returns True if removed, False if not found."""
        data = self.load()
        coin_key = coin_id.lower().strip()
        if coin_key in data:
            del data[coin_key]
            self.save(data)
            return True
        return False

    def list_positions(self) -> List[Dict[str, Any]]:
        """Return list of all positions with coin key."""
        data = self.load()
        return [{"coin_id": k, **v} for k, v in sorted(data.items())]
