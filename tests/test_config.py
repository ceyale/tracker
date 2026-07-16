import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from tracker.config import DEFAULT_CONFIG, load_config  # noqa: E402


def test_load_config_without_path_returns_defaults():
    config = load_config(None)
    assert config == DEFAULT_CONFIG


def test_load_config_with_missing_file_returns_defaults(tmp_path):
    config = load_config(tmp_path / "does_not_exist.json")
    assert config == DEFAULT_CONFIG


def test_load_config_overrides_only_given_keys(tmp_path):
    config_path = tmp_path / "config.json"
    config_path.write_text('{"crypto": ["dogecoin"], "check_interval_seconds": 30}', encoding="utf-8")

    config = load_config(config_path)

    assert config["crypto"] == ["dogecoin"]
    assert config["check_interval_seconds"] == 30
    # Unveränderte Keys behalten den Default
    assert config["stocks"] == DEFAULT_CONFIG["stocks"]
    assert config["alert_threshold_percent"] == DEFAULT_CONFIG["alert_threshold_percent"]


def test_load_config_handles_invalid_json(tmp_path):
    config_path = tmp_path / "broken.json"
    config_path.write_text("{invalid", encoding="utf-8")

    config = load_config(config_path)
    assert config == DEFAULT_CONFIG
