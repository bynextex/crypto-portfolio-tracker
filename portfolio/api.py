"""Crypto price retrieval module using public APIs."""
import json
import logging
import urllib.request
import urllib.error
from typing import Dict, List, Optional

logger = logging.getLogger(__name__)

COINGECKO_API = "https://api.coingecko.com/api/v3/simple/price"

COMMON_MAPPINGS = {
    "btc": "bitcoin",
    "eth": "ethereum",
    "sui": "sui",
    "sol": "solana",
    "xrp": "ripple",
    "ada": "cardano",
    "avax": "avalanche-2",
    "doge": "dogecoin",
    "dot": "polkadot",
    "link": "chainlink",
    "matic": "matic-network",
    "pol": "polygon-ecosystem-token",
}

def resolve_coin_id(symbol_or_id: str) -> str:
    """Normalize user input symbol to CoinGecko ID."""
    clean = symbol_or_id.lower().strip()
    return COMMON_MAPPINGS.get(clean, clean)

def fetch_prices(coin_ids: List[str], vs_currency: str = "usd", timeout: int = 8) -> Dict[str, float]:
    """
    Fetch current spot prices for a list of coin identifiers.
    Returns a dict mapping coin_id to price in USD.
    """
    if not coin_ids:
        return {}

    normalized_ids = [resolve_coin_id(c) for c in coin_ids]
    unique_ids = list(dict.fromkeys(normalized_ids))
    ids_param = ",".join(unique_ids)

    url = f"{COINGECKO_API}?ids={ids_param}&vs_currencies={vs_currency}&include_24hr_change=true"
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "CryptoPortfolioTracker/0.1 (CLI tool)"}
    )

    try:
        with urllib.request.urlopen(req, timeout=timeout) as response:
            if response.status == 200:
                payload = json.loads(response.read().decode("utf-8"))
                results = {}
                for cid in unique_ids:
                    if cid in payload and vs_currency in payload[cid]:
                        results[cid] = float(payload[cid][vs_currency])
                return results
    except (urllib.error.URLError, json.JSONDecodeError, TimeoutError) as exc:
        logger.warning("Failed to fetch CoinGecko prices: %s", exc)

    return {}
