# Tracker

Kleines Projekt zur Überwachung von Krypto- und Aktienkursen.

## Inhalt

- **`tracker.py`** — Python-Skript, das Kurse überwacht und bei starken Bewegungen eine Desktop-Benachrichtigung sendet
- **`index.html`** — Projektseite, z. B. für GitHub Pages
- **`requirements.txt`** — benötigte Python-Pakete
- **`.gitignore`** — schließt lokale/generierte Dateien vom Repo aus

## Kurzstart

```bash
pip install -r requirements.txt
python tracker.py
```

Beim Start fragt das Skript nach einer eigenen Watchlist (Krypto-IDs und Aktien-Ticker). Bei leerer Eingabe wird die Standard-Watchlist aus dem `CONFIG`-Dict in `tracker.py` verwendet.

`index.html` bietet zusätzlich eine Sucheingabe, mit der ein einzelner Krypto-Preis live über die CoinGecko-API abgerufen werden kann (nur Krypto, keine Aktien &mdash; Browser haben keinen direkten Zugriff auf yfinance).
