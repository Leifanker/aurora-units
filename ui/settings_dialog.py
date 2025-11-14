"""Settings dialog for simple preferences."""
from __future__ import annotations

from typing import Iterable

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QAbstractItemView,
    QComboBox,
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QVBoxLayout,
)

from core.models import CategoryDefinition
from core.settings import AppSettings


class SettingsDialog(QDialog):
    """Minimal settings UI for default category selection."""

    settingsSaved = Signal(AppSettings)

    def __init__(self, settings: AppSettings, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Innstillinger")
        self._settings = settings

        self._category_combo = QComboBox()
        self._favorites_list = QListWidget()
        self._favorites_list.setSelectionMode(QAbstractItemView.MultiSelection)

        form = QFormLayout()
        form.addRow(QLabel("Standardkategori"), self._category_combo)
        form.addRow(QLabel("Favorittkategorier"), self._favorites_list)

        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.accepted.connect(self._accept)
        buttons.rejected.connect(self.reject)

        layout = QVBoxLayout(self)
        layout.addLayout(form)
        layout.addWidget(buttons)

    def set_categories(self, categories: Iterable[CategoryDefinition]) -> None:
        self._category_combo.clear()
        self._favorites_list.clear()
        for category in categories:
            self._category_combo.addItem(category.label, category.key)
            item = QListWidgetItem(category.label)
            item.setData(Qt.UserRole, category.key)
            if category.key in self._settings.favorite_categories:
                item.setSelected(True)
            self._favorites_list.addItem(item)
        index = self._category_combo.findData(self._settings.default_category)
        self._category_combo.setCurrentIndex(max(0, index))

    def _accept(self) -> None:
        selected = self._category_combo.currentData()
        if isinstance(selected, str):
            self._settings.default_category = selected
        favorites: list[str] = []
        for row in range(self._favorites_list.count()):
            item = self._favorites_list.item(row)
            if item.isSelected():
                key = item.data(Qt.UserRole)
                if isinstance(key, str):
                    favorites.append(key)
        self._settings.favorite_categories = favorites
        self.settingsSaved.emit(self._settings)
        self.accept()
