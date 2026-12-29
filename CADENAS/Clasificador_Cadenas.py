import sys
from PyQt5.QtWidgets import (
    QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout,
    QHBoxLayout, QMessageBox, QFrame
)
from PyQt5.QtCore import Qt

import matplotlib
matplotlib.use("Qt5Agg")
from matplotlib.figure import Figure
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas


class ClasificadorCadenas(QWidget):
    def __init__(self):
        super().__init__()

        # Estilo básico
        self.setStyleSheet("background-color: #1e1e1e; color: white; font-family: Arial;")

        # Título
        self.titulo = QLabel("CLASIFICADOR DE CADENAS")
        self.titulo.setStyleSheet("font-size: 18px; font-weight: bold; background-color: grey; color: white; padding: 8px;")
        self.titulo.setAlignment(Qt.AlignCenter)

        # Instrucción
        self.label_instr = QLabel("Ingrese varias cadenas separadas por comas (,):")
        self.label_instr.setStyleSheet("background-color: grey; padding: 4px;")

        # Entrada
        self.entrada = QLineEdit()
        self.entrada.setPlaceholderText("ejemplo: hola, aa, , casa, perro")
        self.entrada.setStyleSheet("padding: 6px; font-size: 12px;")

        # Botón
        self.boton = QPushButton("Mostrar Histograma")
        self.boton.setStyleSheet("""
            QPushButton {
                background-color: white;
                color: black;
                font-weight: bold;
                padding: 8px;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #e6e6e6;
            }
        """)
        self.boton.clicked.connect(self.clasificar)

        # Marco para gráfico
        self.frame_grafico = QFrame()
        self.frame_grafico.setStyleSheet("background-color: #333; border: 1px solid white;")
        self.frame_layout = QVBoxLayout(self.frame_grafico)

        # Layout principal
        layout_main = QVBoxLayout()
        layout_main.addWidget(self.titulo)
        layout_main.addWidget(self.label_instr)
        layout_main.addWidget(self.entrada)
        layout_main.addWidget(self.boton)
        layout_main.addWidget(self.frame_grafico)

        self.setLayout(layout_main)

    def clasificar(self):
        texto = self.entrada.text()

        if not texto.strip():
            QMessageBox.warning(self, "Advertencia", "Por favor ingrese al menos una cadena.")
            return

        cadenas = [c.strip() for c in texto.split(",")]

        vacias = sum(1 for c in cadenas if c == "")
        cortas = sum(1 for c in cadenas if 1 <= len(c) <= 3)
        pares = sum(1 for c in cadenas if len(c) % 2 == 0 and c != "")
        impares = sum(1 for c in cadenas if len(c) % 2 != 0)
        largas = sum(1 for c in cadenas if len(c) > 5)

        categorias = ["Vacías", "Cortas", "Pares", "Impares", "Largas"]
        valores = [vacias, cortas, pares, impares, largas]
        colores = ["yellow", "blue", "green", "red", "pink"]

        # Limpiar gráfico anterior
        for i in reversed(range(self.frame_layout.count())):
            widget = self.frame_layout.itemAt(i).widget()
            if widget:
                widget.deleteLater()

        # Crear figura
        figura = Figure(figsize=(5, 3))
        ax = figura.add_subplot(111)

        barras = ax.bar(categorias, valores, color=colores, edgecolor="black")

        ax.set_title("Histograma de Cadenas por Longitud", fontsize=12, fontweight="bold")
        ax.set_xlabel("Categorías")
        ax.set_ylabel("Cantidad")

        for bar in barras:
            altura = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                altura,
                f"{int(altura)}",
                ha="center",
                va="bottom",
                fontsize=9
            )

        figura.tight_layout()

        # Canvas para PyQt5
        canvas = FigureCanvas(figura)
        self.frame_layout.addWidget(canvas)


# PROBAR SOLO SI SE EJECUTA DIRECTO (NO afecta tu main)
if __name__ == "__main__":
    from PyQt5.QtWidgets import QApplication
    app = QApplication(sys.argv)
    ventana = ClasificadorCadenas()
    ventana.show()
    sys.exit(app.exec_())
