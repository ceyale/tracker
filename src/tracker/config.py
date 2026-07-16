"""Konfiguration des Trackers. Defaults + optionales Überschreiben via config.json."""

from __future__ import annotations

import json
from pathlib import Path

DEFAULT_CONFIG = {
    "crypto": ["bitcoin", "ethereum", "solana"],   # CoinGecko-IDs
    "stocks": ["AAPL", "TSLA", "MSFT"],             # Ticker-Symbole
    "check_interval_seconds": 60,
    "alert_threshold_percent": 3.0,
    "vs_currency": "eur",
    "state_file": "tracker_state.json",
}


def load_config(config_path: Path | None = None) -> dict:
    """Lädt die Konfiguration. Fehlt die Datei oder ist kein Pfad angegeben,
    werden die Standardwerte verwendet. Vorhandene Keys in der Datei überschreiben
    die Defaults, fehlende Keys bleiben beim Default."""
    config = DEFAULT_CONFIG.copy()
    if config_path and config_path.exists():
        try:
            user_config = json.loads(config_path.read_text(encoding="utf-8"))
            config.update(user_config)
        except json.JSONDecodeError:
            print(f"Warnung: {config_path} konnte nicht gelesen werden, nutze Standardwerte.")
    return config
