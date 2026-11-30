"""Command line interface for Crypto Portfolio Tracker."""
import argparse
import sys
from portfolio.storage import PortfolioStorage
from portfolio.api import fetch_prices, resolve_coin_id
from portfolio.calculator import calculate_portfolio_metrics
from portfolio.exporter import export_to_csv

def format_row(cols, widths, aligns=None):
    if aligns is None:
        aligns = ["<"] * len(cols)
    out = []
    for c, w, a in zip(cols, widths, aligns):
        s = str(c)
        if a == ">":
            out.append(s.rjust(w))
        else:
            out.append(s.ljust(w))
    return " | ".join(out)

def cmd_add(args, storage: PortfolioStorage):
    resolved = resolve_coin_id(args.coin)
    pos = storage.add_position(resolved, args.amount, args.price)
    print(f"[OK] Added {args.amount} {resolved.upper()} at ${args.price:.2f}")
    print(f"     Updated holding: {pos['amount']} (avg buy: ${pos['buy_price']:.2f})")

def cmd_remove(args, storage: PortfolioStorage):
    resolved = resolve_coin_id(args.coin)
    if storage.remove_position(resolved):
        print(f"[OK] Removed {resolved.upper()} from portfolio.")
    else:
        print(f"[!] Asset '{args.coin}' was not found in portfolio.")

def cmd_list(args, storage: PortfolioStorage):
    positions = storage.list_positions()
    if not positions:
        print("Portfolio is currently empty. Add an asset with: crypto-tracker add <COIN> <AMOUNT> <PRICE>")
        return

    coin_ids = [p["coin_id"] for p in positions]
    prices = {}
    if not args.offline:
        print("Fetching live market prices...")
        prices = fetch_prices(coin_ids)

    report = calculate_portfolio_metrics(positions, prices)

    headers = ["Asset", "Holdings", "Avg Buy", "Current", "Value", "P/L ($)", "P/L (%)", "Weight"]
    widths = [12, 12, 10, 10, 12, 12, 10, 8]
    aligns = ["<", ">", ">", ">", ">", ">", ">", ">"]

    divider = "-+-".join("-" * w for w in widths)

    print()
    print(format_row(headers, widths, aligns))
    print(divider)

    for item in report["items"]:
        pnl_prefix = "+" if item["pnl_usd"] >= 0 else ""
        row = [
            item["coin_id"].upper(),
            f"{item['amount']:.4f}",
            f"${item['buy_price']:.2f}",
            f"${item['current_price']:.2f}",
            f"${item['current_value']:.2f}",
            f"{pnl_prefix}${item['pnl_usd']:.2f}",
            f"{pnl_prefix}{item['pnl_pct']:.2f}%",
            f"{item['allocation_pct']:.1f}%",
        ]
        print(format_row(row, widths, aligns))

    print(divider)
    total_prefix = "+" if report["total_pnl_usd"] >= 0 else ""
    print(f"Total Invested:   ${report['total_cost_basis']:.2f}")
    print(f"Current Value:    ${report['total_current_value']:.2f}")
    print(f"Net Profit/Loss:  {total_prefix}${report['total_pnl_usd']:.2f} ({total_prefix}{report['total_pnl_pct']:.2f}%)")
    print()

def cmd_export(args, storage: PortfolioStorage):
    positions = storage.list_positions()
    if not positions:
        print("[!] Cannot export: portfolio is empty.")
        return

    coin_ids = [p["coin_id"] for p in positions]
    prices = {}
    if not args.offline:
        print("Fetching live market prices for export...")
        prices = fetch_prices(coin_ids)

    export_to_csv(args.output, positions, prices)
    print(f"[OK] Exported {len(positions)} positions to {args.output}")

def main():
    parser = argparse.ArgumentParser(
        prog="crypto-tracker",
        description="CLI tool to manage and track cryptocurrency holdings with live market prices"
    )
    parser.add_argument("--file", default="portfolio.json", help="Path to portfolio storage JSON file")

    subparsers = parser.add_subparsers(dest="command", required=True)

    # add
    p_add = subparsers.add_parser("add", help="Add or update a coin holding")
    p_add.add_argument("coin", help="Coin symbol or id (e.g., btc, eth, sui, sol)")
    p_add.add_argument("amount", type=float, help="Quantity of coins owned")
    p_add.add_argument("price", type=float, help="Purchase price per coin in USD")

    # remove
    p_rm = subparsers.add_parser("remove", help="Remove an asset from portfolio")
    p_rm.add_argument("coin", help="Coin symbol or id to delete")

    # list / status
    p_list = subparsers.add_parser("list", help="Display all portfolio positions and current valuation")
    p_list.add_argument("--offline", action="store_true", help="Do not make network requests; use buy prices")

    # export
    p_export = subparsers.add_parser("export", help="Export portfolio data to CSV file")
    p_export.add_argument("output", help="Path to output CSV file")
    p_export.add_argument("--offline", action="store_true", help="Use entry prices without network calls")

    args = parser.parse_args()
    storage = PortfolioStorage(args.file)

    if args.command == "add":
        cmd_add(args, storage)
    elif args.command == "remove":
        cmd_remove(args, storage)
    elif args.command == "list":
        cmd_list(args, storage)
    elif args.command == "export":
        cmd_export(args, storage)

if __name__ == "__main__":
    main()
