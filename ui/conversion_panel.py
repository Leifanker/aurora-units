"""Main conversion controls panel."""
from __future__ import annotations

from typing import Dict, Iterable

from PySide6.QtCore import QTimer, Qt, Signal
from PySide6.QtWidgets import (
    QComboBox,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QToolButton,
    QVBoxLayout,
    QWidget,
)

from core.models import CategoryDefinition


class ConversionPanel(QFrame):
    """Collects category/unit selections and executes conversions."""

    convertRequested = Signal(str, str, str, float)
    categoryChanged = Signal(str)
    inputInvalid = Signal(str)
    favoriteToggleRequested = Signal(str, bool)
    formulaRequested = Signal(str, str, str)

    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self.setObjectName("Card")
        self._categories: Dict[str, CategoryDefinition] = {}

        self._category_combo = QComboBox()
        self._category_combo.currentIndexChanged.connect(self._emit_category_change)
        self._category_description = QLabel("")
        self._category_description.setObjectName("Section")
        self._category_description.setStyleSheet("color: #9CA3AF; font-size: 11pt;")

        self._favorite_button = QToolButton()
        self._favorite_button.setToolTip("Legg til eller fjern favoritt")
        self._favorite_button.setCheckable(True)
        self._favorite_button.setText("☆")
        self._favorite_button.setObjectName("FavoriteToggle")
        self._favorite_button.toggled.connect(self._handle_favorite_toggle)

        self._from_combo = QComboBox()
        self._to_combo = QComboBox()

        self._value_input = QLineEdit()
        self._value_input.setPlaceholderText("Skriv inn verdi…")
        self._value_input.setValidator(None)
        self._value_input.returnPressed.connect(self._handle_convert)

        self._result_label = QLabel("Resultat")
        self._result_label.setObjectName("Section")
        self._result_value = QLabel("—")
        self._result_value.setStyleSheet("font-size: 20pt; font-weight: 600;")

        self._formula_button = QToolButton()
        self._formula_button.setText("?")
        self._formula_button.setToolTip("Vis konverteringsformel")
        self._formula_button.setObjectName("HelpButton")
        self._formula_button.clicked.connect(self._handle_formula_request)

        convert_button = QPushButton("Konverter")
        convert_button.clicked.connect(self._handle_convert)

        swap_button = QPushButton("Bytt")
        swap_button.setObjectName("Secondary")
        swap_button.clicked.connect(self._swap_units)

        top_layout = QGridLayout()
        top_layout.addWidget(QLabel("Kategori"), 0, 0)
        top_layout.addWidget(self._favorite_button, 0, 1, alignment=Qt.AlignRight)
        top_layout.addWidget(self._category_combo, 1, 0, 1, 2)
        top_layout.addWidget(self._category_description, 2, 0, 1, 2)
        top_layout.addWidget(QLabel("Fra enhet"), 3, 0)
        top_layout.addWidget(QLabel("Til enhet"), 3, 1)
        top_layout.addWidget(self._from_combo, 4, 0)
        top_layout.addWidget(self._to_combo, 4, 1)
        top_layout.addWidget(QLabel("Verdi"), 5, 0)
        top_layout.addWidget(self._value_input, 6, 0, 1, 2)

        button_layout = QHBoxLayout()
        button_layout.setSpacing(12)
        button_layout.addWidget(swap_button)
        button_layout.addWidget(convert_button)

        result_layout = QVBoxLayout()
        result_header = QHBoxLayout()
        result_header.addWidget(self._result_label)
        result_header.addStretch(1)
        result_header.addWidget(self._formula_button)
        result_layout.addLayout(result_header)
        result_layout.addWidget(self._result_value)

        outer = QVBoxLayout(self)
        outer.setSpacing(16)
        outer.addLayout(top_layout)
        outer.addLayout(button_layout)
        outer.addLayout(result_layout)
        outer.addStretch(1)

    def set_categories(self, categories: Iterable[CategoryDefinition]) -> None:
        self._categories = {c.key: c for c in categories}
        self._category_combo.blockSignals(True)
        self._category_combo.clear()
        for category in categories:
            self._category_combo.addItem(category.label, category.key)
        self._category_combo.blockSignals(False)
        if self._category_combo.count() > 0:
            self._category_combo.setCurrentIndex(0)
            self._populate_units(self._category_combo.currentData())

    def set_category(self, key: str) -> None:
        index = self._category_combo.findData(key)
        if index >= 0:
            self._category_combo.setCurrentIndex(index)

    def _emit_category_change(self, index: int) -> None:
        key = self._category_combo.itemData(index)
        if isinstance(key, str):
            self._populate_units(key)
            self.categoryChanged.emit(key)

    def _populate_units(self, category_key: str) -> None:
        category = self._categories.get(category_key)
        if not category:
            return
        self._from_combo.clear()
        self._to_combo.clear()
        for unit in category.units:
            self._from_combo.addItem(f"{unit.name} ({unit.symbol})", unit.pint_unit)
            self._to_combo.addItem(f"{unit.name} ({unit.symbol})", unit.pint_unit)
        self._to_combo.setCurrentIndex(1 if self._to_combo.count() > 1 else 0)
        self._category_description.setText(category.description)

    def _handle_convert(self) -> None:
        key = self._category_combo.currentData()
        from_unit = self._from_combo.currentData()
        to_unit = self._to_combo.currentData()
        if not all(isinstance(v, str) for v in (key, from_unit, to_unit)):
            return
        try:
            value = float(self._value_input.text())
        except ValueError:
            self._value_input.setStyleSheet("border: 1px solid #EF4444;")
            self.inputInvalid.emit("Skriv inn et gyldig tall")
            return
        self._value_input.setStyleSheet("")
        self.convertRequested.emit(key, from_unit, to_unit, value)

    def set_result(self, text: str) -> None:
        self._result_value.setText(text)
        self._flash_result()

    def current_unit_labels(self) -> tuple[str, str]:
        """Return display labels for the current unit selections."""
        return self._from_combo.currentText(), self._to_combo.currentText()

    def set_favorite_state(self, is_favorite: bool) -> None:
        self._favorite_button.blockSignals(True)
        self._favorite_button.setChecked(is_favorite)
        self._update_favorite_icon()
        self._favorite_button.blockSignals(False)

    def _flash_result(self) -> None:
        self._result_value.setStyleSheet(
            "font-size: 20pt; font-weight: 600; color: #34D399;"
        )

        def reset() -> None:
            self._result_value.setStyleSheet("font-size: 20pt; font-weight: 600;")

        QTimer.singleShot(500, reset)

    def _update_favorite_icon(self) -> None:
        self._favorite_button.setText("★" if self._favorite_button.isChecked() else "☆")

    def _handle_favorite_toggle(self) -> None:
        self._update_favorite_icon()
        key = self._category_combo.currentData()
        if isinstance(key, str):
            self.favoriteToggleRequested.emit(key, self._favorite_button.isChecked())

    def _handle_formula_request(self) -> None:
        key = self._category_combo.currentData()
        from_unit = self._from_combo.currentData()
        to_unit = self._to_combo.currentData()
        if all(isinstance(v, str) for v in (key, from_unit, to_unit)):
            self.formulaRequested.emit(key, from_unit, to_unit)

    def _swap_units(self) -> None:
        from_index = self._from_combo.currentIndex()
        to_index = self._to_combo.currentIndex()
        self._from_combo.setCurrentIndex(to_index)
        self._to_combo.setCurrentIndex(from_index)
