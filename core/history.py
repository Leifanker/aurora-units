"""Conversion history management."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import List


@dataclass(frozen=True)
class HistoryEntry:
    timestamp: datetime
    category: str
    from_value: float
    from_unit: str
    to_unit: str
    result: float


class HistoryLog:
    """In-memory history with a simple max length."""

    def __init__(self, max_entries: int = 50):
        self._entries: List[HistoryEntry] = []
        self._max_entries = max_entries

    @property
    def entries(self) -> List[HistoryEntry]:
        return list(self._entries)

    def add(self, entry: HistoryEntry) -> None:
        self._entries.insert(0, entry)
        if len(self._entries) > self._max_entries:
            self._entries.pop()

    def clear(self) -> None:
        self._entries.clear()
