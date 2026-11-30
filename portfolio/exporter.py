"""Portfolio export utilities (CSV / JSON)."""
import csv
from typing import Dict, Any, List
from portfolio.calculator import calculate_portfolio_metrics

def export_to_csv(filepath: str, positions: List[Dict[str, Any]], prices: Dict[str, float]) -> str:
    """Export calculated portfolio rows to a CSV file."""
    metrics = calculate_portfolio_metrics(positions, prices)
    headers = [
        "coin_id",
        "holdings",
        "avg_buy_price_usd",
        "current_price_usd",
        "cost_basis_usd",
        "current_value_usd",
        "pnl_usd",
        "pnl_pct",
        "allocation_pct"
    ]

    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        for item in metrics["items"]:
            writer.writerow([
                item["coin_id"],
                item["amount"],
                item["buy_price"],
                item["current_price"],
                item["cost_basis"],
                item["current_value"],
                item["pnl_usd"],
                item["pnl_pct"],
                item["allocation_pct"]
            ])

    return filepath
