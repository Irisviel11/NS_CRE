from __future__ import annotations

from pathlib import Path
import yaml

from nscre.config import STATIC_DATA_DIR


def load_yaml_file(path: str | Path) -> dict:
    with open(path, "r", encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def load_scenarios() -> dict:
    return load_yaml_file(STATIC_DATA_DIR / "scenarios.yaml")


def load_actions() -> dict:
    return load_yaml_file(STATIC_DATA_DIR / "actions.yaml")


def load_events() -> dict:
    return load_yaml_file(STATIC_DATA_DIR / "event_deck.yaml")
