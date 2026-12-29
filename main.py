# .\venv\Scripts\activate

# Logik für ein Taschnerechner-App

from tempfile import tempdir

from PySide6.QtCore import QObject, Signal
from PySide6.QtWidgets import QApplication, QMainWindow

from src.model import MainWindowModel
from src.view import MainWindowView


class MainWindowController(QObject):
    def __init__(self, model, view):
        super().__init__()
        self.model = model
        self.view = view

        # Connect signals and slots
        self.view.ui.pushButton.clicked.connect(self.increment_value)
        self.model.value_changed.connect(self.update_view)

    def increment_value(self):
        self.model.value += 1

    def update_view(self, new_value):
        self.view.ui.label.setText(str(new_value))


app = QApplication([])

view = MainWindowView()
model = MainWindowModel()
controller = MainWindowController(model, view)

view.show()
app.exec()
