"""Portfolio math and analytics module."""
from typing import Dict, Any, List

def calculate_portfolio_metrics(
    positions: List[Dict[str, Any]],
    current_prices: Dict[str, float]
) -> Dict[str, Any]:
    """
    Computes summary metrics, profit/loss, and allocations for holdings.
    """
    items = []
    total_cost_basis = 0.0
    total_current_value = 0.0

    for pos in positions:
        coin_id = pos["coin_id"]
        amount = float(pos.get("amount", 0.0))
        buy_price = float(pos.get("buy_price", 0.0))
        cost_basis = amount * buy_price

        current_price = current_prices.get(coin_id, buy_price)
        current_value = amount * current_price

        pnl_usd = current_value - cost_basis
        pnl_pct = ((current_value - cost_basis) / cost_basis * 100.0) if cost_basis > 0 else 0.0

        total_cost_basis += cost_basis
        total_current_value += current_value

        items.append({
            "coin_id": coin_id,
            "amount": amount,
            "buy_price": buy_price,
            "current_price": current_price,
            "cost_basis": round(cost_basis, 2),
            "current_value": round(current_value, 2),
            "pnl_usd": round(pnl_usd, 2),
            "pnl_pct": round(pnl_pct, 2),
            "allocation_pct": 0.0,
        })

    # Calculate allocations
    if total_current_value > 0:
        for item in items:
            item["allocation_pct"] = round((item["current_value"] / total_current_value) * 100.0, 2)

    total_pnl_usd = total_current_value - total_cost_basis
    total_pnl_pct = ((total_current_value - total_cost_basis) / total_cost_basis * 100.0) if total_cost_basis > 0 else 0.0

    return {
        "items": items,
        "total_cost_basis": round(total_cost_basis, 2),
        "total_current_value": round(total_current_value, 2),
        "total_pnl_usd": round(total_pnl_usd, 2),
        "total_pnl_pct": round(total_pnl_pct, 2),
        "asset_count": len(items),
    }
