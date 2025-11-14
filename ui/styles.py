"""Central styling helpers for the Aurora Unit Converter UI."""
from __future__ import annotations

from textwrap import dedent

from PySide6.QtGui import QPalette
from PySide6.QtWidgets import QApplication

PRIMARY_ACCENT = "#22C55E"
PRIMARY_ACCENT_LIGHT = "#34D399"
BACKGROUND_DARK = "#0F172A"
PANEL_DARK = "#111827"
BORDER_COLOR = "#1F2937"
TEXT_PRIMARY = "#F9FAFB"
TEXT_SECONDARY = "#9CA3AF"


def build_global_stylesheet() -> str:
    """Return the application-wide Qt stylesheet."""
    return dedent(
        f"""
        QWidget {{
            background-color: {BACKGROUND_DARK};
            color: {TEXT_PRIMARY};
            font-family: 'Segoe UI', 'Inter', sans-serif;
            font-size: 11pt;
        }}

        QFrame#Card {{
            background-color: {PANEL_DARK};
            border-radius: 12px;
            border: 1px solid {BORDER_COLOR};
        }}

        QListWidget,
        QComboBox,
        QLineEdit,
        QTextEdit,
        QSpinBox,
        QDoubleSpinBox {{
            border-radius: 10px;
            padding: 8px 10px;
            border: 1px solid {BORDER_COLOR};
            background-color: #0B1220;
        }}

        QListWidget::item {{
            padding: 10px 12px;
            border-radius: 8px;
            color: {TEXT_SECONDARY};
        }}

        QListWidget::item:selected {{
            background-color: {PRIMARY_ACCENT};
            color: black;
        }}

        QPushButton {{
            border-radius: 10px;
            padding: 10px 18px;
            border: none;
            background-color: {PRIMARY_ACCENT};
            color: black;
            font-weight: 600;
        }}

        QPushButton:hover {{
            background-color: {PRIMARY_ACCENT_LIGHT};
        }}

        QPushButton#Secondary {{
            background-color: transparent;
            border: 1px solid {BORDER_COLOR};
            color: {TEXT_SECONDARY};
        }}

        QLabel#Title {{
            font-size: 18pt;
            font-weight: 600;
        }}

        QLabel#Section {{
            font-size: 14pt;
            font-weight: 500;
            color: {TEXT_SECONDARY};
        }}

        QHeaderView::section {{
            background: {PANEL_DARK};
            border: none;
            border-bottom: 1px solid {BORDER_COLOR};
            padding: 6px;
            color: {TEXT_SECONDARY};
        }}
        """
    )


def apply_global_styles(app: QApplication) -> None:
    """Apply palette and stylesheet."""
    palette = app.palette()
    palette.setColor(QPalette.Window, BACKGROUND_DARK)
    palette.setColor(QPalette.Base, PANEL_DARK)
    palette.setColor(QPalette.AlternateBase, BACKGROUND_DARK)
    palette.setColor(QPalette.Text, TEXT_PRIMARY)
    palette.setColor(QPalette.Button, PRIMARY_ACCENT)
    palette.setColor(QPalette.ButtonText, "#000000")
    app.setPalette(palette)
    app.setStyleSheet(build_global_stylesheet())
