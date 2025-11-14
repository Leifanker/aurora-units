"""Displays conversion history entries."""
from __future__ import annotations

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
)

from core.history import HistoryEntry


class HistoryPanel(QFrame):
    """Simple table-backed history view."""

    cleared = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("Card")
        header = QHBoxLayout()
        title = QLabel("Historikk")
        title.setObjectName("Section")
        clear_button = QPushButton("Tøm")
        clear_button.setObjectName("Secondary")
        clear_button.setToolTip("Tøm historikken")
        clear_button.clicked.connect(self._handle_clear)

        header.addWidget(title)
        header.addStretch(1)
        header.addWidget(clear_button)

        self._table = QTableWidget(0, 5)
        self._table.setHorizontalHeaderLabels(["Tid", "Kategori", "Inndata", "Til enhet", "Resultat"])
        self._table.verticalHeader().setVisible(False)
        self._table.setEditTriggers(QTableWidget.NoEditTriggers)
        self._table.setSelectionMode(QTableWidget.NoSelection)
        self._table.setFocusPolicy(Qt.NoFocus)
        self._table.horizontalHeader().setStretchLastSection(True)

        layout = QVBoxLayout(self)
        layout.setSpacing(8)
        layout.addLayout(header)
        layout.addWidget(self._table)

    def add_entry(self, entry: HistoryEntry) -> None:
        row = self._table.rowCount()
        self._table.insertRow(0)
        self._table.setItem(0, 0, QTableWidgetItem(entry.timestamp.strftime("%H:%M:%S")))
        self._table.setItem(0, 1, QTableWidgetItem(entry.category))
        self._table.setItem(0, 2, QTableWidgetItem(f"{entry.from_value:g} {entry.from_unit}"))
        self._table.setItem(0, 3, QTableWidgetItem(entry.to_unit))
        self._table.setItem(0, 4, QTableWidgetItem(f"{entry.result:.4g} {entry.to_unit}"))
        if row > 100:
            self._table.removeRow(self._table.rowCount() - 1)

    def clear(self) -> None:
        self._table.setRowCount(0)

    def _handle_clear(self) -> None:
        self.clear()
        self.cleared.emit()
