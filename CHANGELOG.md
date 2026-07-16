# Changelog

## [2.0.0] - 2026-07-16

### Hinzugefügt
- Komplette Umstrukturierung in ein sauberes Paket (`src/tracker/...`)
- Unterstützung für eigene `config.json` (überschreibt einzelne Standardwerte)
- Kommandozeilen-Argumente: `--config`, `--once`, `--no-prompt`
- Unit-Tests für Preisabfrage, Alarmlogik, State- und Config-Handling (pytest, mit gemockten API-Calls)
- GitHub Actions Workflow für automatische Tests bei jedem Push
- `config.example.json` als Vorlage

### Geändert
- Preisabfrage, Alarmlogik, State-Handling und CLI in getrennte Module aufgeteilt
- `--once`-Modus ermöglicht einen einzelnen Prüfdurchlauf ohne Endlosschleife (z. B. für Tests/Cronjobs)

## [1.0.0]

- Erste Version: `tracker.py` mit CoinGecko- und yfinance-Anbindung, Desktop-Benachrichtigungen, `index.html` als Projektseite
