import sys
from functools import partial
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QWidget, QGridLayout, QLineEdit, QPushButton,
    QVBoxLayout, QSizePolicy
)

ERROR_MSG = "ERROR"
DISPLAY_HEIGHT = 35
BUTTON_SIZE = 40

# ---------------------------
#  MODELO
# ---------------------------
def evaluateExpression(expression):
    try:
        result = str(eval(expression, {}, {}))
    except Exception:
        result = ERROR_MSG
    return result


# ---------------------------
#  WIDGET PRINCIPAL (Vista + Controlador)
# ---------------------------
class PyCalcWidget(QWidget):
    """Widget incrustable de la calculadora PyQt5."""
    def __init__(self):
        super().__init__()

        # Evitar que se expanda
        self.setFixedSize(300, 380)
        self.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)

        # ------------------ ESTILO ------------------
        self.setStyleSheet("""
            QWidget {
                background-color: #D8BFD8;
            }
            QLineEdit {
                background-color: #D8BFD8;
                border: 1px solid #ccc;
                color: black;
                font-size: 16px;
                padding: 5px;
            }
            QPushButton {
                background-color: #E6F0FA;
                color: black;
                border-radius: 5px;
            }
            QPushButton#equals {
                background-color: #98FB98;
                color: black;
            }
            QPushButton#clear {
                background-color: #FFB6C1;
                color: black;
            }
        """)

        # Layout principal del widget
        self.generalLayout = QVBoxLayout()
        self.setLayout(self.generalLayout)

        # Crear pantalla de display
        self._createDisplay()

        # Crear teclado de botones
        self._createButtons()

        # Conectar señales (Controlador)
        self._connectSignals()

        # Asignar modelo
        self._evaluate = evaluateExpression

    # ------------------ UI ------------------
    def _createDisplay(self):
        self.display = QLineEdit()
        self.display.setFixedHeight(DISPLAY_HEIGHT)
        self.display.setAlignment(Qt.AlignRight)
        self.display.setReadOnly(True)
        self.generalLayout.addWidget(self.display)

    def _createButtons(self):
        self.buttonMap = {}
        buttonsLayout = QGridLayout()

        keyBoard = [
            ["7", "8", "9", "/", "C"],
            ["4", "5", "6", "*", "("],
            ["1", "2", "3", "-", ")"],
            ["0", "00", ".", "+", "="],
        ]

        for row, keys in enumerate(keyBoard):
            for col, key in enumerate(keys):
                btn = QPushButton(key)
                btn.setFixedSize(BUTTON_SIZE, BUTTON_SIZE)
                buttonsLayout.addWidget(btn, row, col)

                # Guardar en diccionario
                self.buttonMap[key] = btn

        # Botones especiales por objectName
        self.buttonMap["="].setObjectName("equals")
        self.buttonMap["C"].setObjectName("clear")

        self.generalLayout.addLayout(buttonsLayout)

    # ------------------ Controlador ------------------
    def _connectSignals(self):
        for key, btn in self.buttonMap.items():
            if key not in {"=", "C"}:
                btn.clicked.connect(partial(self._appendExpression, key))

        self.buttonMap["="].clicked.connect(self._calculateResult)
        self.display.returnPressed.connect(self._calculateResult)
        self.buttonMap["C"].clicked.connect(self.clearDisplay)

    def _appendExpression(self, sub):
        if self.display.text() == ERROR_MSG:
            self.clearDisplay()
        self.display.setText(self.display.text() + sub)

    def _calculateResult(self):
        result = self._evaluate(self.display.text())
        self.display.setText(result)

    # ------------------ Utilidades ------------------
    def clearDisplay(self):
        self.display.setText("")


# ---------------------------
#  TEST LOCAL
# ---------------------------
if __name__ == "__main__":
    from PyQt5.QtWidgets import QApplication
    app = QApplication(sys.argv)
    ventana = PyCalcWidget()
    ventana.show()
    sys.exit(app.exec_())
