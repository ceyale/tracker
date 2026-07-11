# Krypto- & Aktien-Tracker

Ein Python-Skript, das Live-Preise von Kryptowährungen (CoinGecko API) und Aktien (yfinance) überwacht und bei starken Kursbewegungen eine Desktop-Benachrichtigung sendet.

## Features

- Überwachung mehrerer Kryptowährungen und Aktien gleichzeitig
- Desktop-Benachrichtigung bei Kursänderungen über einem konfigurierbaren Schwellenwert
- Persistente Speicherung des letzten Preises (`tracker_state.json`)
- Konfigurierbares Prüfintervall

## Installation

```bash
git clone git@github.com:DEINUSERNAME/tracker.git
cd tracker
pip install -r requirements.txt
```

## Nutzung

```bash
python tracker.py
```

Beobachtete Coins/Aktien, Prüfintervall und Alarm-Schwelle werden im `CONFIG`-Dict am Anfang von `tracker.py` angepasst.

## Beispiel-Konfiguration

```python
CONFIG = {
    "crypto": ["bitcoin", "ethereum", "solana"],
    "stocks": ["AAPL", "TSLA", "MSFT"],
    "check_interval_seconds": 60,
    "alert_threshold_percent": 3.0,
    "vs_currency": "eur",
}
```

## Lizenz

MIT
