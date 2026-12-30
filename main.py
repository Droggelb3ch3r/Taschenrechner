# .\venv\Scripts\activate

# Logik für ein Taschnerechner-App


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
        # Number buttons:
        self.view.ui.Button0.clicked.connect(lambda: self.model.func_number(0))
        self.view.ui.Button1.clicked.connect(lambda: self.model.func_number(1))
        self.view.ui.Button2.clicked.connect(lambda: self.model.func_number(2))
        self.view.ui.Button3.clicked.connect(lambda: self.model.func_number(3))
        self.view.ui.Button4.clicked.connect(lambda: self.model.func_number(4))
        self.view.ui.Button5.clicked.connect(lambda: self.model.func_number(5))
        self.view.ui.Button6.clicked.connect(lambda: self.model.func_number(6))
        self.view.ui.Button7.clicked.connect(lambda: self.model.func_number(7))
        self.view.ui.Button8.clicked.connect(lambda: self.model.func_number(8))
        self.view.ui.Button9.clicked.connect(lambda: self.model.func_number(9))

        # Operation buttons:
        self.view.ui.ButtonAdd.clicked.connect(lambda: self.model.func_operation("+"))
        self.view.ui.ButtonSubtract.clicked.connect(
            lambda: self.model.func_operation("-")
        )
        self.view.ui.ButtonMultiply.clicked.connect(
            lambda: self.model.func_operation("*")
        )
        self.view.ui.ButtonDivide.clicked.connect(
            lambda: self.model.func_operation("/")
        )
        self.view.ui.ButtonClear.clicked.connect(self.model.func_clear)
        self.view.ui.ButtonRemove.clicked.connect(self.model.func_remove_last)
        self.view.ui.ButtonDecimal.clicked.connect(self.model.func_decimal)
        self.view.ui.ButtonSign.clicked.connect(self.model.func_sign)
        self.view.ui.ButtonEquals.clicked.connect(self.model.func_equals)

        # Connect model signals to view slots

        self.model.button_pressed.connect(self.update_view)
        self.model.value_changed.connect(self.display_result)
        self.model.result_changed.connect(self.display_result)
        self.model.error_occurred.connect(self.display_error)

    def update_view(self, value):
        self.view.display_update(value)

    def display_result(self, result):
        self.view.display_result(result)

    def display_error(self, message):
        self.view.display_error(message)


app = QApplication([])

view = MainWindowView()
model = MainWindowModel()
controller = MainWindowController(model, view)

view.show()
app.exec()
