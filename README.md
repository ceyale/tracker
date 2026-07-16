# 📈 Krypto- & Aktien-Tracker

Ein Python-Skript, das Live-Preise von Kryptowährungen (CoinGecko) und Aktien (yfinance) überwacht und dich per Desktop-Benachrichtigung warnt, sobald sich ein Kurs stark bewegt. Kein Dashboard, kein Abo, kein Browser-Tab — läuft einfach im Hintergrund.

![Tests](https://github.com/DEIN-USERNAME/tracker/actions/workflows/tests.yml/badge.svg)

🔗 **Live-Demo / Projektseite:** `https://DEIN-USERNAME.github.io/tracker/`

## ✨ Features

- **Live-Preise** – Krypto über CoinGecko, Aktien über yfinance, kein API-Key nötig
- **Desktop-Alarm** – meldet sich nur bei Kursbewegungen über deiner Schwelle
- **Eigene Watchlist** – beliebig viele Coins/Ticker, interaktiv abfragbar
- **Konfigurierbar** – Intervall, Schwelle, Watchlist über `config.json` anpassbar
- **Persistenter Zustand** – merkt sich den letzten Preis, auch nach einem Neustart
- **`--once`-Modus** – ein einzelner Prüfdurchlauf, z. B. für Cronjobs oder Tests

## 🚀 Installation & Start

```bash
git clone https://github.com/DEIN-USERNAME/tracker.git
cd tracker
pip install -r requirements.txt
python src/main.py
```

Beim Start fragt das Skript nach einer eigenen Watchlist. Enter = Standard-Watchlist verwenden.

### Kommandozeilen-Optionen

| Option         | Bedeutung                                             |
|-----------------|--------------------------------------------------------|
| `--config PATH` | Eigene `config.json` verwenden (siehe `config.example.json`) |
| `--once`        | Nur ein Prüfdurchlauf, dann beenden                    |
| `--no-prompt`   | Watchlist-Abfrage überspringen, Standard-Watchlist nutzen |

Beispiel:

```bash
cp config.example.json config.json
# Werte in config.json anpassen
python src/main.py --config config.json --no-prompt
```

## 🗂️ Projektstruktur

```
tracker/
├── .github/workflows/tests.yml   # CI: Tests laufen automatisch bei jedem Push
├── index.html                    # Projektseite (GitHub Pages)
├── config.example.json           # Vorlage für eigene Konfiguration
├── src/
│   ├── main.py                   # Einstiegspunkt
│   └── tracker/
│       ├── config.py             # Konfiguration laden (Defaults + config.json)
│       ├── prices.py             # Krypto- & Aktienkurse abrufen
│       ├── alerts.py             # Alarmlogik & Desktop-Benachrichtigungen
│       ├── state.py              # Persistenz des letzten Preisstands
│       └── cli.py                # Watchlist-Abfrage & Hauptschleife
├── tests/                        # Unit-Tests (pytest, mit gemockten API-Calls)
├── requirements.txt
├── CHANGELOG.md
└── LICENSE
```

## 🧪 Tests ausführen

Alle API-Aufrufe sind in den Tests gemockt — es wird kein echter Netzwerkzugriff benötigt.

```bash
pip install -r requirements.txt pytest
pytest tests/ -v
```

## 🌐 GitHub Pages aktivieren

1. Im Repo auf **Settings → Pages**
2. Unter "Build and deployment" → Source: **Deploy from a branch**
3. Branch: **main**, Ordner: **/ (root)** → **Save**
4. Nach 1-2 Minuten ist die Seite unter `https://DEIN-USERNAME.github.io/tracker/` erreichbar

## 🛠️ Technologien

- Python 3 (`requests`, `yfinance`, `plyer`)
- pytest (Tests, mit `unittest.mock`)
- GitHub Actions (CI)
- HTML/CSS/JS (Projektseite)

## 📄 Lizenz

MIT – siehe [LICENSE](LICENSE)
