import sys
from pathlib import Path
from unittest.mock import MagicMock, patch

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from tracker.prices import fetch_crypto_prices, fetch_stock_prices  # noqa: E402


def test_fetch_crypto_prices_success():
    fake_response = MagicMock()
    fake_response.json.return_value = {
        "bitcoin": {"eur": 50000.0},
        "ethereum": {"eur": 3000.0},
    }
    fake_response.raise_for_status.return_value = None

    with patch("tracker.prices.requests.get", return_value=fake_response) as mock_get:
        result = fetch_crypto_prices(["bitcoin", "ethereum"], "eur")

    assert result == {"bitcoin": 50000.0, "ethereum": 3000.0}
    mock_get.assert_called_once()


def test_fetch_crypto_prices_empty_ids():
    result = fetch_crypto_prices([], "eur")
    assert result == {}


def test_fetch_crypto_prices_handles_missing_coin():
    fake_response = MagicMock()
    fake_response.json.return_value = {"bitcoin": {"eur": 50000.0}}
    fake_response.raise_for_status.return_value = None

    with patch("tracker.prices.requests.get", return_value=fake_response):
        # "unknown-coin" existiert nicht in der Antwort -> wird einfach ausgelassen
        result = fetch_crypto_prices(["bitcoin", "unknown-coin"], "eur")

    assert result == {"bitcoin": 50000.0}


def test_fetch_crypto_prices_handles_request_error():
    with patch("tracker.prices.requests.get", side_effect=Exception("Netzwerkfehler")):
        result = fetch_crypto_prices(["bitcoin"], "eur")
    assert result == {}


def test_fetch_stock_prices_empty_tickers():
    result = fetch_stock_prices([])
    assert result == {}


def test_fetch_stock_prices_success():
    fake_ticker = MagicMock()
    fake_ticker.fast_info = {"last_price": 195.5}

    with patch("tracker.prices.HAS_YFINANCE", True), patch(
        "tracker.prices.yf.Ticker", return_value=fake_ticker
    ):
        result = fetch_stock_prices(["AAPL"])

    assert result == {"AAPL": 195.5}


def test_fetch_stock_prices_without_yfinance():
    with patch("tracker.prices.HAS_YFINANCE", False):
        result = fetch_stock_prices(["AAPL"])
    assert result == {}
