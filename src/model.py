from this import s

from PySide6.QtCore import QObject, Signal


class MainWindowModel(QObject):
    button_pressed = Signal(str)
    value_changed = Signal(float)

    def __init__(self):
        super().__init__()
        self._value = 0
        self._numInput = 0
        self._operation = ""
        self._message = ""

    @property
    def value(self):
        return self._value

    def button_add(self):
        self._operation = "add"
        self.button_pressed.emit("add")

    def button_subtract(self):
        self._operation = "subtract"
        self.button_pressed.emit("subtract")

    def button_multiply(self):
        self._operation = "multiply"
        self.button_pressed.emit("multiply")

    def button_divide(self):
        self._operation = "divide"
        self.button_pressed.emit("divide")

    def button_clear(self):
        self._value = 0
        self._numInput = 0
        self._operation = ""
        self.button_pressed.emit("")

    def button_number(self, number):
        self._numInput = str(number)
        self.button_pressed.emit(str(number))

    def button_decimal(self):
        pass  # Implement the logic for decimal input if needed

    def button_sign(self):
        """
        if self._numInput.startswith("-"):
            self._numInput = self._numInput[1:]  # Remove the negative sign
        else:
            self._numInput = "-" + self._numInput  # Add the negative sign
        """
        pass  # Implement the logic for changing the sign of the input if needed

    def number_input(self, number):
        self._numInput = str(number)
        self.button_pressed.emit(str(number))

    def button_equals(self):
        match self._operation:
            case "add":
                self._value += float(self._numInput)
                self.value_changed.emit(self._value)
            case "subtract":
                self._value -= float(self._numInput)
                self.value_changed.emit(self._value)
            case "multiply":
                self._value *= float(self._numInput)
                self.value_changed.emit(self._value)
            case "divide":
                if float(self._numInput) != 0:
                    self._value /= float(self._numInput)
                    self.value_changed.emit(self._value)
                else:
                    self._message = "Division by zero"
            case _:
                self._message = "Unknown operation"

    @value.setter
    def value(self, new_value):
        if self._value != new_value:
            self._value = new_value
