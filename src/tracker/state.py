"""Speichert und lädt den letzten bekannten Preisstand als JSON."""

from __future__ import annotations

import json
from pathlib import Path


def load_state(path: str | Path) -> dict:
    path = Path(path)
    if path.exists():
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return {}
    return {}


def save_state(path: str | Path, state: dict) -> None:
    path = Path(path)
    path.write_text(json.dumps(state, indent=2), encoding="utf-8")
