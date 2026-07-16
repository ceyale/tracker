"""Preisabfrage: Krypto über CoinGecko, Aktien über yfinance."""

from __future__ import annotations

import requests

try:
    import yfinance as yf
    HAS_YFINANCE = True
except ImportError:
    HAS_YFINANCE = False

COINGECKO_URL = "https://api.coingecko.com/api/v3/simple/price"


def fetch_crypto_prices(ids: list[str], vs_currency: str) -> dict[str, float]:
    """Ruft aktuelle Krypto-Preise über die öffentliche CoinGecko-API ab."""
    if not ids:
        return {}
    params = {"ids": ",".join(ids), "vs_currencies": vs_currency}
    try:
        response = requests.get(COINGECKO_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        return {cid: data[cid][vs_currency] for cid in ids if cid in data and vs_currency in data[cid]}
    except Exception as e:
        print(f"Fehler beim Abrufen der Krypto-Preise: {e}")
        return {}


def fetch_stock_prices(tickers: list[str]) -> dict[str, float]:
    """Ruft aktuelle Aktienkurse über yfinance ab."""
    prices: dict[str, float] = {}
    if not tickers:
        return prices
    if not HAS_YFINANCE:
        print("yfinance nicht installiert -> Aktienkurse werden übersprungen. 'pip install yfinance'")
        return prices
    for ticker in tickers:
        try:
            t = yf.Ticker(ticker)
            price = t.fast_info["last_price"]
            prices[ticker] = float(price)
        except Exception as e:
            print(f"Fehler beim Abrufen von {ticker}: {e}")
    return prices
