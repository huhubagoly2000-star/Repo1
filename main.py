"""Dialogue Blueprint Editor - entry point.

Run from VS Code (F5) or from a terminal:  python main.py
"""
import sys

from PySide6.QtWidgets import QApplication

from dialogue_editor import theme
from dialogue_editor.main_window import MainWindow


def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("Dialogue Blueprint Editor")
    theme.apply(app)
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())

"""very important"""
