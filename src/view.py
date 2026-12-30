import os

from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import QWidget


class MainWindowView(QWidget):
    def __init__(self):
        super().__init__()

        loader = QUiLoader()
        path = os.path.join(os.path.dirname(__file__), "app", "CalcUi.ui")
        self.ui = loader.load(path)  # Load the UI file and set the parent to self

        print(f"UI file loaded from: {path}")

        if self.ui is None:
            raise RuntimeError("Failed to load UI file.")

    def show(self):
        self.ui.show()

    def display_update(self, value):
        self.ui.textFeld.setText(value)

    def display_clear(self):
        self.ui.textFeld.setText("")

    def display_result(self, result):
        self.ui.textFeld.setText(result)

    def display_error(self, message):
        self.ui.textFeld.setText(f"\nError: {message}")
