"""Application settings persistence."""
from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Dict


@dataclass
class AppSettings:
    default_category: str = "temperature"
    theme: str = "dark"
    favorite_categories: list[str] = field(default_factory=list)


class SettingsStore:
    """Load and save `AppSettings` to a JSON file."""

    def __init__(self, path: Path | None = None):
        config_dir = Path.home() / ".aurora_unit_converter"
        config_dir.mkdir(parents=True, exist_ok=True)
        self._path = path or (config_dir / "settings.json")

    def load(self) -> AppSettings:
        if not self._path.exists():
            return AppSettings()

        try:
            raw: Dict[str, Any] = json.loads(self._path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return AppSettings()

        defaults = asdict(AppSettings())
        defaults.update(raw)
        return AppSettings(**defaults)

    def save(self, settings: AppSettings) -> None:
        data = json.dumps(asdict(settings), indent=2)
        self._path.write_text(data, encoding="utf-8")
