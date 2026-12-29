import re
from PyQt5.QtWidgets import (
    QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QMessageBox, QFormLayout
)

class RegistroWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        layout = QFormLayout()
        self.setLayout(layout)

        # ------- CAMPOS -------
        self.input_nombre = QLineEdit()
        self.input_nombre.setPlaceholderText("Juan Pérez Gómez")
        layout.addRow("Nombre completo:", self.input_nombre)

        self.input_correo = QLineEdit()
        self.input_correo.setPlaceholderText("ejemplo.estudiante@up.ac.pa")
        layout.addRow("Correo UP:", self.input_correo)

        self.input_celular = QLineEdit()
        self.input_celular.setPlaceholderText("+507 6666-7777")
        layout.addRow("Celular personal:", self.input_celular)

        self.input_fijo = QLineEdit()
        self.input_fijo.setPlaceholderText("236-7890")
        layout.addRow("Teléfono oficina:", self.input_fijo)

        self.input_cel2 = QLineEdit()
        self.input_cel2.setPlaceholderText("6000-1234")
        layout.addRow("Celular secundario:", self.input_cel2)

        self.input_cedula = QLineEdit()
        self.input_cedula.setPlaceholderText("8-123-456")
        layout.addRow("Cédula:", self.input_cedula)

        self.input_matricula = QLineEdit()
        self.input_matricula.setPlaceholderText("INF-250-9810")
        layout.addRow("Matrícula:", self.input_matricula)

        self.input_usuario = QLineEdit()
        self.input_usuario.setPlaceholderText("estudiante_01")
        layout.addRow("Usuario:", self.input_usuario)

        self.input_fecha = QLineEdit()
        self.input_fecha.setPlaceholderText("05/09/2001")
        layout.addRow("Fecha nacimiento:", self.input_fecha)

        self.input_monto = QLineEdit()
        self.input_monto.setPlaceholderText("$1,250.00")
        layout.addRow("Monto matrícula:", self.input_monto)

        # Botón
        self.boton = QPushButton("Registrar")
        self.boton.clicked.connect(self.validar_todo)
        layout.addRow(self.boton)

    # ------------------------- VALIDACIONES -------------------------

    def validar_nombre(self, nombre):
        if not nombre:
            return "El nombre no puede estar vacío."
        if nombre != nombre.strip():
            return "El nombre no debe tener espacios al inicio o final."
        if "  " in nombre:
            return "El nombre no debe tener dobles espacios."
        if not (3 <= len(nombre) <= 60):
            return "El nombre debe tener entre 3 y 60 caracteres."
        patron = r'^[A-Za-zÁÉÍÓÚáéíóúÑñ ]+$'
        if not re.match(patron, nombre):
            return "El nombre solo puede contener letras y espacios."
        return None

    def validar_correo(self, correo):
        patron = r'^(?!\.)(?!.*\.\.)[A-Za-z0-9._-]{1,64}@up\.ac\.pa$'
        if not re.match(patron, correo):
            return "Correo institucional inválido. Debe terminar en @up.ac.pa."
        return None

    def validar_celular(self, cel):
        patron = r'^(\+507\s?)?\d{4}-?\d{4}$'
        if not re.match(patron, cel):
            return "Número celular inválido."
        return None

    def validar_telefono_fijo(self, fijo):
        patron = r'^\d{7}$|^\d{3}-\d{4}$'
        if not re.match(patron, fijo):
            return "Número fijo inválido."
        return None

    def validar_celular2(self, cel2):
        if cel2.strip() == "":
            return None
        patron = r'^[67]\d{3}-?\d{4}$'
        if not re.match(patron, cel2):
            return "Celular secundario inválido."
        return None

    def validar_cedula(self, ced):
        patron = r'^[1-9]-\d{1,4}-\d{1,5}$'
        if not re.match(patron, ced):
            return "Formato de cédula inválido."
        return None

    def validar_matricula(self, mat):
        patron = r'^[A-Z]{3}-\d{3}-\d{4}$'
        if not re.match(patron, mat):
            return "Matrícula inválida."
        return None

    def validar_usuario(self, user):
        patron = r'^[A-Za-z][A-Za-z0-9._]{2,14}[A-Za-z0-9]$'
        if ".." in user:
            return "El usuario no debe contener puntos consecutivos."
        if not re.match(patron, user):
            return "Nombre de usuario inválido."
        return None

    def validar_fecha(self, fecha):
        patron = r'^(0[1-9]|[12]\d|3[01])/(0[1-9]|1[0-2])/(19\d{2}|20\d{2})$'
        if not re.match(patron, fecha):
            return "Fecha inválida."
        return None

    def validar_monto(self, monto):
        patron = r'^\$?\d{1,3}(,\d{3})*(\.\d{2})?$'
        if monto.endswith("."):
            return "El monto no puede terminar en punto."
        if not re.match(patron, monto):
            return "Monto inválido."
        return None

    # ------------------------- VALIDAR TODO -------------------------

    def validar_todo(self):
        errores = []

        validaciones = [
            self.validar_nombre(self.input_nombre.text()),
            self.validar_correo(self.input_correo.text()),
            self.validar_celular(self.input_celular.text()),
            self.validar_telefono_fijo(self.input_fijo.text()),
            self.validar_celular2(self.input_cel2.text()),
            self.validar_cedula(self.input_cedula.text()),
            self.validar_matricula(self.input_matricula.text()),
            self.validar_usuario(self.input_usuario.text()),
            self.validar_fecha(self.input_fecha.text()),
            self.validar_monto(self.input_monto.text()),
        ]

        for err in validaciones:
            if err:
                errores.append(err)

        if errores:
            QMessageBox.warning(self, "Error", "\n".join(errores))
        else:
            QMessageBox.information(self, "Éxito", "Formulario completado correctamente.")
