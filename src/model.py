from multiprocessing import set_executable

from PySide6.QtCore import QObject, Signal


class MainWindowModel(QObject):
    button_pressed = Signal(str)
    value_changed = Signal(str)
    error_occurred = Signal(str)
    result_changed = Signal(str)

    def __init__(self):
        super().__init__()

        self._value: float = 0.0
        self._numInput: str = ""
        self._operation: str = ""
        self._message: str = ""
        self._resetValueToZero: bool = False

    @property
    def value(self):
        return self._value

    def func_operation(self, operation):
        follow_up = True  # Flag to indicate if it's a follow-up operation
        self._operation = operation
        if self._value == 0:
            self._value = float(self._numInput)
            follow_up = False  # Not a follow-up operation since it's the first input
        if self._numInput == "":
            self._message = "No number input"
            self.error_occurred.emit(self._message)
        elif self._operation and follow_up:
            match self._operation:
                case "+":
                    self._value += float(self._numInput)
                case "-":
                    self._value -= float(self._numInput)
                case "*":
                    self._value *= float(self._numInput)
                case "/":
                    if self._value != 0:
                        self._value /= float(self._numInput)
                    else:
                        self._message = "Division by zero"
                        self.error_occurred.emit(self._message)
        self._numInput = ""
        self.result_changed.emit(f"{self._value} {self._operation}")
        self._resetValueToZero = False  # Set the result flag to True after an operation

    def func_clear(self):
        self._value = 0
        self._numInput = ""
        self._operation = ""
        self._resetValueToZero = False
        self.button_pressed.emit("")

    def func_remove_last(self):
        if self._numInput != "":
            self._numInput = self._numInput[:-1]
            if self._operation != "":
                self.button_pressed.emit(
                    f"{self._value} {self._operation} {self._numInput}"
                )
            else:
                self.button_pressed.emit(str(self._numInput))

    def func_number(self, number):
        if self._resetValueToZero:
            self.func_clear()  # Clear the previous result if a new number is pressed
        self._numInput = str(self._numInput) + str(number)
        if self._operation:
            self.button_pressed.emit(
                f"{self._value} {self._operation} {self._numInput}"
            )
        else:
            self.button_pressed.emit(str(self._numInput))

    def func_decimal(self):
        pass  # Implement the logic for decimal input if needed

    def func_sign(self):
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

    # Ergebnis der Berechnung anzeigen
    def func_equals(self):
        temp_value = self.value

        if self._numInput != "" and self._operation != "":
            match self._operation:
                case "+":
                    if self._value != 0:
                        self._value += float(self._numInput)
                    else:
                        self._value = float(self._numInput)
                case "-":
                    if self._value != 0:
                        self._value -= float(self._numInput)
                    else:
                        self._value = float(self._numInput)
                case "*":
                    if self._value != 0:
                        self._value *= float(self._numInput)
                    else:
                        self._value = float(self._numInput)
                case "/":
                    if self._value != 0:
                        self._value /= float(self._numInput)
                    else:
                        self._message = "Division by zero"
                        self.error_occurred.emit(self._message)
                        self._operation = ""
                        self._numInput = ""
                        return
                case _:
                    self._message = "Unknown operation"
                    self.error_occurred.emit(self._message)
                    self._operation = ""
                    self._numInput = ""
                    return

        self.result_changed.emit(
            f"{temp_value} {self._operation} {self._numInput}\n{self._value}"
        )
        self._operation = ""
        self._numInput = ""
        self._resetValueToZero = True  # Set the result flag to True after calculation

    @value.setter
    def value(self, new_value):
        if self._value != new_value:
            self._value = new_value
