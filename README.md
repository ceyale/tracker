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

Watchlist, Prüfintervall und Alarm-Schwelle werden im `CONFIG`-Dict am Anfang von `tracker.py` eingestellt.
