import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from tracker.state import load_state, save_state  # noqa: E402


def test_load_missing_file_returns_empty_dict(tmp_path):
    result = load_state(tmp_path / "does_not_exist.json")
    assert result == {}


def test_save_and_load_roundtrip(tmp_path):
    path = tmp_path / "state.json"
    save_state(path, {"bitcoin": 50000.0, "AAPL": 195.5})

    loaded = load_state(path)
    assert loaded == {"bitcoin": 50000.0, "AAPL": 195.5}


def test_load_corrupt_file_returns_empty_dict(tmp_path):
    path = tmp_path / "corrupt.json"
    path.write_text("{das ist kein gueltiges json", encoding="utf-8")

    result = load_state(path)
    assert result == {}
