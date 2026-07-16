"""Kommandozeilen-Schnittstelle: Watchlist abfragen und Überwachungsschleife starten."""

from __future__ import annotations

import argparse
import time
from datetime import datetime
from pathlib import Path

from .alerts import check_changes
from .config import load_config
from .prices import fetch_crypto_prices, fetch_stock_prices
from .state import load_state, save_state


def ask_watchlist(config: dict) -> None:
    """Fragt den Nutzer interaktiv nach einer eigenen Watchlist.
    Leere Eingabe -> Standardwerte aus der Konfiguration bleiben erhalten."""
    print("Eigene Watchlist eingeben (Enter = Standard aus Konfiguration verwenden)\n")

    crypto_input = input(
        f"Krypto-IDs, kommagetrennt (z.B. bitcoin,ethereum) [{','.join(config['crypto'])}]: "
    ).strip()
    if crypto_input:
        config["crypto"] = [c.strip() for c in crypto_input.split(",") if c.strip()]

    stocks_input = input(
        f"Aktien-Ticker, kommagetrennt (z.B. AAPL,TSLA) [{','.join(config['stocks'])}]: "
    ).strip()
    if stocks_input:
        config["stocks"] = [s.strip().upper() for s in stocks_input.split(",") if s.strip()]

    print()


def run_once(config: dict, state: dict) -> dict:
    """Führt einen einzelnen Prüfdurchlauf aus und gibt die aktuellen Preise zurück."""
    crypto_prices = fetch_crypto_prices(config["crypto"], config["vs_currency"])
    for cid, price in crypto_prices.items():
        check_changes(cid, price, state, config["alert_threshold_percent"])

    stock_prices = fetch_stock_prices(config["stocks"])
    for ticker, price in stock_prices.items():
        check_changes(ticker, price, state, config["alert_threshold_percent"])

    return {**crypto_prices, **stock_prices}


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Krypto- & Aktien-Tracker")
    parser.add_argument("--config", type=str, default=None, help="Pfad zu einer config.json")
    parser.add_argument(
        "--once", action="store_true", help="Nur einen Prüfdurchlauf ausführen und beenden"
    )
    parser.add_argument(
        "--no-prompt", action="store_true", help="Watchlist-Abfrage überspringen (Standard-Watchlist nutzen)"
    )
    return parser


def main(argv: list[str] | None = None) -> None:
    parser = build_arg_parser()
    args = parser.parse_args(argv)

    config_path = Path(args.config) if args.config else None
    config = load_config(config_path)
    state = load_state(config["state_file"])

    if not args.no_prompt:
        ask_watchlist(config)

    print(f"Tracker gestartet um {datetime.now().strftime('%H:%M:%S')}")
    print(f"Beobachtet: Krypto={config['crypto']}, Aktien={config['stocks']}")
    print(f"Prüfintervall: {config['check_interval_seconds']}s, Schwelle: {config['alert_threshold_percent']}%\n")

    try:
        while True:
            all_prices = run_once(config, state)
            save_state(config["state_file"], state)

            timestamp = datetime.now().strftime("%H:%M:%S")
            print(f"[{timestamp}] " + ", ".join(f"{k}: {v:.2f}" for k, v in all_prices.items()))

            if args.once:
                break
            time.sleep(config["check_interval_seconds"])
    except KeyboardInterrupt:
        print("\nTracker beendet.")
