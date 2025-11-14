"""Sidebar widget for picking conversion categories."""
from __future__ import annotations

from pathlib import Path
from typing import Iterable

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QLabel, QListWidget, QListWidgetItem, QVBoxLayout, QWidget

from core.models import CategoryDefinition


class CategorySelector(QWidget):
    """Display categories in a stylized list with favorites support."""

    categorySelected = Signal(str)

    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self._categories: dict[str, CategoryDefinition] = {}
        self._favorite_keys: list[str] = []

        logo = QLabel()
        logo.setAlignment(Qt.AlignCenter)
        pixmap = self._load_logo()
        if pixmap:
            logo.setPixmap(pixmap)

        self._favorites_label = QLabel("Favoritter")
        self._favorites_label.setObjectName("Section")
        self._favorites_label.setVisible(False)

        self._favorites_list = QListWidget()
        self._configure_list(self._favorites_list)
        self._favorites_list.currentItemChanged.connect(self._handle_selection)
        self._favorites_list.setVisible(False)

        self._all_label = QLabel("Alle kategorier")
        self._all_label.setObjectName("Section")

        self._all_list = QListWidget()
        self._configure_list(self._all_list)
        self._all_list.currentItemChanged.connect(self._handle_selection)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 24, 16, 24)
        layout.setSpacing(12)
        layout.addWidget(logo)
        layout.addSpacing(12)
        layout.addWidget(self._favorites_label)
        layout.addWidget(self._favorites_list)
        layout.addSpacing(6)
        layout.addWidget(self._all_label)
        layout.addWidget(self._all_list, 1)

    def set_categories(self, categories: Iterable[CategoryDefinition]) -> None:
        self._categories = {c.key: c for c in categories}
        self._refresh_lists()

    def set_favorites(self, favorites: list[str]) -> None:
        self._favorite_keys = [key for key in favorites if key in self._categories]
        self._refresh_lists()

    def select_category(self, key: str) -> None:
        if self._select_in_list(self._favorites_list, key):
            return
        self._select_in_list(self._all_list, key)

    def _configure_list(self, widget: QListWidget) -> None:
        widget.setAlternatingRowColors(False)
        widget.setSpacing(2)
        widget.setSelectionBehavior(QListWidget.SelectItems)
        widget.setSelectionMode(QListWidget.SingleSelection)

    def _refresh_lists(self) -> None:
        self._populate_list(self._favorites_list, self._favorite_keys)
        has_favorites = self._favorites_list.count() > 0
        self._favorites_label.setVisible(has_favorites)
        self._favorites_list.setVisible(has_favorites)

        remaining = [key for key in self._categories if key not in self._favorite_keys]
        self._populate_list(self._all_list, remaining)

    def _populate_list(self, widget: QListWidget, ordered_keys: list[str]) -> None:
        widget.blockSignals(True)
        widget.clear()
        for key in ordered_keys:
            category = self._categories.get(key)
            if not category:
                continue
            item = QListWidgetItem(category.label)
            item.setData(Qt.UserRole, key)
            item.setToolTip(category.description)
            widget.addItem(item)
        widget.blockSignals(False)

    def _select_in_list(self, widget: QListWidget, key: str) -> bool:
        widget.blockSignals(True)
        try:
            for index in range(widget.count()):
                item = widget.item(index)
                if item.data(Qt.UserRole) == key:
                    widget.setCurrentRow(index)
                    other = self._favorites_list if widget is self._all_list else self._all_list
                    other.blockSignals(True)
                    other.setCurrentRow(-1)
                    other.blockSignals(False)
                    widget.blockSignals(False)
                    return True
        finally:
            widget.blockSignals(False)
        return False

    def _handle_selection(self, current: QListWidgetItem | None, _previous: QListWidgetItem | None) -> None:
        if not current:
            return
        key = current.data(Qt.UserRole)
        if isinstance(key, str):
            sender = self.sender()
            other = self._favorites_list if sender is self._all_list else self._all_list
            other.blockSignals(True)
            other.setCurrentRow(-1)
            other.blockSignals(False)
            self.categorySelected.emit(key)

    def _load_logo(self) -> QPixmap | None:
        logo_path = Path(__file__).resolve().parents[1] / "resources" / "icons" / "logotrans.png"
        if logo_path.exists():
            pixmap = QPixmap(str(logo_path))
            if not pixmap.isNull():
                return pixmap.scaledToWidth(140, Qt.SmoothTransformation)
        return None
