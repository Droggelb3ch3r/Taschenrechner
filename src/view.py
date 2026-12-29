import os

from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import QWidget


class MainWindowView(QWidget):
    def __init__(self):
        super().__init__()

        loader = QUiLoader()
        path = os.path.join(os.path.dirname(__file__), "src", "app", "CalcUi.ui")
        self.ui = loader.load(path, self)  # Load the UI file and set the parent to self

        print(f"UI file loaded from: {path}")

        if self.ui is None:
            raise RuntimeError("Failed to load UI file.")

    def show(self):
        self.ui.show()

    def display_update(self, value):
        self.ui.textFeld.setText(f"First Val: {self._value}\nSecond Val: {self._numInput}\nOperation: {self._operation}"))

    def display_clear(self):
        # Implement the logic to clear the display
        pass

    def display_result(self):
        # Implement the logic to display the result of the calculation
        pass

    def display_error(self, message):
        # Implement the logic to display an error message
        pass
