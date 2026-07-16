import sys
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from tracker.alerts import check_changes  # noqa: E402


def test_no_alert_on_first_price():
    state = {}
    result = check_changes("bitcoin", 50000.0, state, threshold=3.0)
    assert result is None
    assert state["bitcoin"] == 50000.0


def test_no_alert_below_threshold():
    state = {"bitcoin": 50000.0}
    with patch("tracker.alerts.send_notification") as mock_notify:
        result = check_changes("bitcoin", 50500.0, state, threshold=3.0)  # +1%
    mock_notify.assert_not_called()
    assert result == 1.0
    assert state["bitcoin"] == 50500.0


def test_alert_above_threshold_rising():
    state = {"bitcoin": 50000.0}
    with patch("tracker.alerts.send_notification") as mock_notify:
        result = check_changes("bitcoin", 52000.0, state, threshold=3.0)  # +4%
    mock_notify.assert_called_once()
    assert result == 4.0


def test_alert_above_threshold_falling():
    state = {"bitcoin": 50000.0}
    with patch("tracker.alerts.send_notification") as mock_notify:
        result = check_changes("bitcoin", 48000.0, state, threshold=3.0)  # -4%
    mock_notify.assert_called_once()
    assert result == -4.0


def test_state_always_updated():
    state = {"AAPL": 100.0}
    check_changes("AAPL", 101.0, state, threshold=50.0)  # weit unter Schwelle
    assert state["AAPL"] == 101.0
