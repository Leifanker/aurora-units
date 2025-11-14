"""Main Qt window composition."""
from __future__ import annotations

from datetime import datetime

from PySide6.QtGui import QAction
from PySide6.QtWidgets import (
    QHBoxLayout,
    QMainWindow,
    QMessageBox,
    QStatusBar,
    QVBoxLayout,
    QWidget,
)

from core.catalog import default_categories
from core.conversion_engine import ConversionEngine
from core.history import HistoryEntry, HistoryLog
from core.settings import AppSettings, SettingsStore
from ui.category_selector import CategorySelector
from ui.conversion_panel import ConversionPanel
from ui.history_panel import HistoryPanel
from ui.settings_dialog import SettingsDialog


class MainWindow(QMainWindow):
    """Primary application window orchestrating all widgets."""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Aurora Units")
        self.resize(1100, 720)

        self._categories = default_categories()
        self._category_lookup = {c.key: c for c in self._categories}
        self._settings_store = SettingsStore()
        self._settings = self._settings_store.load()
        self._engine = ConversionEngine(self._categories)
        self._history = HistoryLog()
        self._current_category = self._settings.default_category

        container = QWidget()
        layout = QHBoxLayout(container)
        layout.setContentsMargins(0, 0, 0, 0)

        self._sidebar = CategorySelector()
        self._sidebar.setFixedWidth(240)
        self._sidebar.set_categories(self._categories)
        self._sidebar.set_favorites(self._settings.favorite_categories)

        self._conversion_panel = ConversionPanel()
        self._conversion_panel.set_categories(self._categories)

        self._history_panel = HistoryPanel()

        layout.addWidget(self._sidebar)

        main_stack = QWidget()
        main_layout = QVBoxLayout(main_stack)
        main_layout.setContentsMargins(24, 24, 24, 24)
        main_layout.setSpacing(18)
        main_layout.addWidget(self._conversion_panel)
        main_layout.addWidget(self._history_panel, 1)
        layout.addWidget(main_stack, 1)

        self._status = QStatusBar()
        self.setStatusBar(self._status)

        self.setCentralWidget(container)
        self._create_menu()
        self._connect_signals()
        self._bootstrap_defaults()

    def _create_menu(self) -> None:
        settings_action = QAction("Innstillinger", self)
        settings_action.triggered.connect(self._show_settings)
        menu = self.menuBar().addMenu("Program")
        menu.addAction(settings_action)

    def _connect_signals(self) -> None:
        self._sidebar.categorySelected.connect(self._conversion_panel.set_category)
        self._conversion_panel.categoryChanged.connect(self._handle_category_changed)
        self._conversion_panel.categoryChanged.connect(self._sidebar.select_category)
        self._conversion_panel.favoriteToggleRequested.connect(self._handle_favorite_toggle)
        self._conversion_panel.formulaRequested.connect(self._show_formula)
        self._conversion_panel.convertRequested.connect(self._perform_conversion)
        self._conversion_panel.inputInvalid.connect(self._show_status)
        self._history_panel.cleared.connect(self._history.clear)
        self._history_panel.cleared.connect(lambda: self._show_status("Historikk tømt"))

    def _bootstrap_defaults(self) -> None:
        self._sidebar.set_favorites(self._settings.favorite_categories)

        default_key = self._settings.default_category
        available_keys = set(self._category_lookup)
        if default_key not in available_keys and self._categories:
            default_key = self._categories[0].key
        self._sidebar.select_category(default_key)
        self._conversion_panel.set_category(default_key)

    def _handle_category_changed(self, key: str) -> None:
        self._current_category = key
        label = self._category_lookup.get(key)
        display = label.label if label else key
        self._sync_favorite_toggle()
        self._show_status(f"Kategori satt til {display}")

    def _perform_conversion(self, category_key: str, from_unit: str, to_unit: str, value: float) -> None:
        try:
            result = self._engine.convert(category_key, from_unit, to_unit, value)
        except ValueError:
            QMessageBox.warning(self, "Konverteringsfeil", "Disse enhetene kan ikke kombineres.")
            return
        formatted = f"{result.magnitude:.4g} {result.units}"
        self._conversion_panel.set_result(formatted)
        from_display, to_display = self._conversion_panel.current_unit_labels()
        category_label = self._category_lookup.get(category_key)
        category_name = category_label.label if category_label else category_key
        entry = HistoryEntry(
            timestamp=datetime.now(),
            category=category_name,
            from_value=value,
            from_unit=from_display,
            to_unit=to_display,
            result=result.magnitude,
        )
        self._history.add(entry)
        self._history_panel.add_entry(entry)
        self._show_status("Konvertering fullført", 1500)

    def _show_settings(self) -> None:
        dialog = SettingsDialog(AppSettings(**vars(self._settings)), self)
        dialog.set_categories(self._categories)
        dialog.settingsSaved.connect(self._apply_settings)
        dialog.exec()

    def _apply_settings(self, settings: AppSettings) -> None:
        self._settings = settings
        self._settings_store.save(settings)
        self._bootstrap_defaults()
        self._show_status("Innstillinger lagret", 2000)

    def _show_status(self, message: str, timeout: int = 2000) -> None:
        self._status.showMessage(message, timeout)

    def _handle_favorite_toggle(self, key: str, checked: bool) -> None:
        favorites = list(self._settings.favorite_categories)
        if checked and key not in favorites:
            favorites.append(key)
        elif not checked and key in favorites:
            favorites.remove(key)

        self._settings.favorite_categories = favorites
        self._settings_store.save(self._settings)
        self._sidebar.set_favorites(favorites)
        self._sidebar.select_category(key)
        self._conversion_panel.set_favorite_state(checked)
        label = self._category_lookup.get(key)
        display = label.label if label else key
        verb = "lagt til i" if checked else "fjernet fra"
        self._show_status(f"{display} {verb} favoritter", 2000)

    def _sync_favorite_toggle(self) -> None:
        is_favorite = self._current_category in self._settings.favorite_categories
        self._conversion_panel.set_favorite_state(is_favorite)

    def _show_formula(self, _category_key: str, from_unit: str, to_unit: str) -> None:
        try:
            scale, offset = self._engine.describe_formula(from_unit, to_unit)
        except ValueError:
            QMessageBox.warning(self, "Formel utilgjengelig", "Disse enhetene kan ikke kombineres.")
            return

        from_label, to_label = self._conversion_panel.current_unit_labels()
        example_one = scale + offset
        example_zero = offset

        offset_abs = abs(offset)
        has_offset = offset_abs > 1e-9
        sign = "+" if offset >= 0 else "-"
        formula_line = f"Resultat = {scale:.6g} × verdi"
        if has_offset:
            formula_line += f" {sign} {offset_abs:.6g}"

        example_line = f"1 {from_label} → {example_one:.6g} {to_label}"
        if has_offset:
            example_line += f"\n0 {from_label} → {example_zero:.6g} {to_label}"

        message = f"{formula_line}\n\n{example_line}"
        QMessageBox.information(self, "Konverteringsformel", message)
