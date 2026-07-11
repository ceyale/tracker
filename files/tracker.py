#!/usr/bin/env python3
"""
Krypto- & Aktien-Tracker
Überwacht Live-Preise von Kryptowährungen (CoinGecko API) und Aktien (yfinance)
und schickt Desktop-Benachrichtigungen bei starken Kursbewegungen.
"""

import time
import json
import os
from datetime import datetime

import requests

try:
    from plyer import notification
    HAS_PLYER = True
except ImportError:
    HAS_PLYER = False

try:
    import yfinance as yf
    HAS_YFINANCE = True
except ImportError:
    HAS_YFINANCE = False


# ----------------- KONFIGURATION -----------------

CONFIG = {
    "crypto": ["bitcoin", "ethereum", "solana"],   # CoinGecko-IDs
    "stocks": ["AAPL", "TSLA", "MSFT"],             # Ticker-Symbole
    "check_interval_seconds": 60,                    # wie oft geprüft wird
    "alert_threshold_percent": 3.0,                  # Schwelle für Alarm
    "vs_currency": "eur",
    "state_file": "tracker_state.json",
}

# ---------------------------------------------------


def load_state(path):
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_state(path, state):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)


def send_notification(title, message):
    print(f"[ALARM] {title}: {message}")
    if HAS_PLYER:
        try:
            notification.notify(title=title, message=message, timeout=10)
        except Exception as e:
            print(f"Benachrichtigung fehlgeschlagen: {e}")
    else:
        print("(plyer nicht installiert -> keine Desktop-Benachrichtigung. 'pip install plyer')")


def fetch_crypto_prices(ids, vs_currency):
    if not ids:
        return {}
    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {"ids": ",".join(ids), "vs_currencies": vs_currency}
    try:
        r = requests.get(url, params=params, timeout=10)
        r.raise_for_status()
        data = r.json()
        return {cid: data[cid][vs_currency] for cid in ids if cid in data}
    except Exception as e:
        print(f"Fehler beim Abrufen der Krypto-Preise: {e}")
        return {}


def fetch_stock_prices(tickers):
    prices = {}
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


def check_changes(name, current_price, state, threshold):
    """Vergleicht aktuellen Preis mit letztem gespeicherten Preis und alarmiert bei Überschreitung."""
    prev_price = state.get(name)
    if prev_price is not None and prev_price > 0:
        change_percent = ((current_price - prev_price) / prev_price) * 100
        if abs(change_percent) >= threshold:
            direction = "gestiegen" if change_percent > 0 else "gefallen"
            send_notification(
                f"{name}: {direction} um {change_percent:.2f}%",
                f"Neuer Preis: {current_price:.2f} (vorher: {prev_price:.2f})"
            )
    state[name] = current_price


def ask_watchlist():
    """Fragt den Nutzer beim Start nach einer eigenen Watchlist.
    Leere Eingabe -> Standard-Watchlist aus CONFIG wird verwendet."""
    print("Eigene Watchlist eingeben (Enter = Standard aus CONFIG verwenden)\n")

    crypto_input = input(f"Krypto-IDs, kommagetrennt (z.B. bitcoin,ethereum) [{','.join(CONFIG['crypto'])}]: ").strip()
    if crypto_input:
        CONFIG["crypto"] = [c.strip() for c in crypto_input.split(",") if c.strip()]

    stocks_input = input(f"Aktien-Ticker, kommagetrennt (z.B. AAPL,TSLA) [{','.join(CONFIG['stocks'])}]: ").strip()
    if stocks_input:
        CONFIG["stocks"] = [s.strip().upper() for s in stocks_input.split(",") if s.strip()]

    print()


def run():
    state_path = CONFIG["state_file"]
    state = load_state(state_path)

    ask_watchlist()

    print(f"Tracker gestartet um {datetime.now().strftime('%H:%M:%S')}")
    print(f"Beobachtet: Krypto={CONFIG['crypto']}, Aktien={CONFIG['stocks']}")
    print(f"Prüfintervall: {CONFIG['check_interval_seconds']}s, Schwelle: {CONFIG['alert_threshold_percent']}%\n")

    while True:
        crypto_prices = fetch_crypto_prices(CONFIG["crypto"], CONFIG["vs_currency"])
        for cid, price in crypto_prices.items():
            check_changes(cid, price, state, CONFIG["alert_threshold_percent"])

        stock_prices = fetch_stock_prices(CONFIG["stocks"])
        for ticker, price in stock_prices.items():
            check_changes(ticker, price, state, CONFIG["alert_threshold_percent"])

        save_state(state_path, state)

        timestamp = datetime.now().strftime('%H:%M:%S')
        all_prices = {**crypto_prices, **stock_prices}
        print(f"[{timestamp}] " + ", ".join(f"{k}: {v:.2f}" for k, v in all_prices.items()))

        time.sleep(CONFIG["check_interval_seconds"])


if __name__ == "__main__":
    try:
        run()
    except KeyboardInterrupt:
        print("\nTracker beendet.")
