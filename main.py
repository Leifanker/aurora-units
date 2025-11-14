"""Application entry point for the Aurora Unit Converter."""
from __future__ import annotations

import sys
from pathlib import Path

from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication

from ui.main_window import MainWindow
from ui.styles import apply_global_styles


def main() -> int:
    """Run the Qt application."""
    app = QApplication(sys.argv)
    app.setApplicationName("Aurora Unit Converter")
    app.setOrganizationName("Aurora Labs")
    apply_global_styles(app)

    icon_path = Path(__file__).parent / "resources" / "icons" / "app.png"
    if icon_path.exists():
        app.setWindowIcon(QIcon(str(icon_path)))

    window = MainWindow()
    window.show()

    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
