import os
import csv
from binarytree import Node
from PyQt5.QtWidgets import (
    QWidget, QMessageBox, QPushButton, QLabel, QLineEdit,
    QTextEdit, QVBoxLayout, QHBoxLayout
)
from PyQt5.QtCore import Qt


# ================================
#  LÓGICA DEL ÁRBOL BINARIO (BST)
# ================================

def construir_bst(nombres):
    if not nombres:
        return None
    nombres.sort()

    def build_bst(sorted_list):
        if not sorted_list:
            return None
        mid = len(sorted_list) // 2
        node = Node(sorted_list[mid])
        node.left = build_bst(sorted_list[:mid])
        node.right = build_bst(sorted_list[mid + 1:])
        return node

    return build_bst(nombres)


def buscar_por_extension(root, extension, resultado):
    if root:
        buscar_por_extension(root.left, extension, resultado)
        if root.value.endswith(extension):
            resultado.append(root.value)
        buscar_por_extension(root.right, extension, resultado)


def exportar_csv(lista, nombre_archivo='inventario_archivos.csv'):
    try:
        with open(nombre_archivo, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['Nombre del archivo'])
            for item in lista:
                writer.writerow([item])
    except Exception as e:
        print(f"Error al exportar CSV: {e}")


def obtener_recorridos(root):
    if not root:
        return {'inorder': [], 'preorder': [], 'postorder': []}
    return {
        'inorder': [node.value for node in root.inorder],
        'preorder': [node.value for node in root.preorder],
        'postorder': [node.value for node in root.postorder]
    }


def procesar_archivo_txt(ruta_txt):
    if not os.path.exists(ruta_txt):
        return None, None

    with open(ruta_txt, 'r', encoding='utf-8') as f:
        rutas = [line.strip() for line in f.readlines() if line.strip()]

    if not rutas:
        return None, None

    nombres = [os.path.basename(ruta) for ruta in rutas]
    root = construir_bst(nombres)
    recorridos = obtener_recorridos(root)
    return root, recorridos


# ==================================================
#     WIDGET PRINCIPAL PARA USAR EN TU MAIN
# ==================================================

class BSTWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.root = None
        self.recorridos = None
        self.setupUi()
        self.conectar_eventos()

    def setupUi(self):
        self.setMinimumSize(700, 500)

        self.verticalLayout = QVBoxLayout(self)

        self.topLayout = QHBoxLayout()

        self.btnCargar = QPushButton("Cargar files.txt")
        self.topLayout.addWidget(self.btnCargar)

        self.lblExt = QLabel("Buscar extensión:")
        self.topLayout.addWidget(self.lblExt)

        self.entradaExt = QLineEdit()
        self.topLayout.addWidget(self.entradaExt)

        self.btnBuscar = QPushButton("Buscar")
        self.topLayout.addWidget(self.btnBuscar)

        self.verticalLayout.addLayout(self.topLayout)

        self.recorridoLayout = QHBoxLayout()

        self.btnInorden = QPushButton("Inorden")
        self.recorridoLayout.addWidget(self.btnInorden)

        self.btnPreorden = QPushButton("Preorden")
        self.recorridoLayout.addWidget(self.btnPreorden)

        self.btnPostorden = QPushButton("Postorden")
        self.recorridoLayout.addWidget(self.btnPostorden)

        self.verticalLayout.addLayout(self.recorridoLayout)

        self.textResultado = QTextEdit()
        self.textResultado.setReadOnly(True)
        self.verticalLayout.addWidget(self.textResultado)

        self.btnExportar = QPushButton("Exportar CSV")
        self.verticalLayout.addWidget(self.btnExportar)

    def conectar_eventos(self):
        self.btnCargar.clicked.connect(self.cargar_files)
        self.btnBuscar.clicked.connect(self.buscar_extension)
        self.btnInorden.clicked.connect(lambda: self.mostrar_recorrido('inorder'))
        self.btnPreorden.clicked.connect(lambda: self.mostrar_recorrido('preorder'))
        self.btnPostorden.clicked.connect(lambda: self.mostrar_recorrido('postorder'))
        self.btnExportar.clicked.connect(self.exportar_resultados)

    def cargar_files(self):
        base = os.path.dirname(os.path.abspath(__file__))
        archivo = os.path.join(base, "files.txt")

        self.root, self.recorridos = procesar_archivo_txt(archivo)

        if self.root:
            self.textResultado.setPlainText("✔ Archivo cargado y árbol generado.")
        else:
            self.textResultado.setPlainText("❌ No se pudo cargar 'files.txt'")
            QMessageBox.critical(self, "Error", "El archivo 'files.txt' no existe o está vacío.")

    def buscar_extension(self):
        if not self.root:
            QMessageBox.warning(self, "Error", "Primero carga el archivo.")
            return

        ext = self.entradaExt.text().strip()
        if not ext:
            QMessageBox.warning(self, "Advertencia", "Ingresa una extensión.")
            return

        resultado = []
        buscar_por_extension(self.root, ext, resultado)

        if resultado:
            self.textResultado.setPlainText(f"Resultados '{ext}':\n" + "\n".join(resultado))
        else:
            self.textResultado.setPlainText(f"No se encontraron archivos con '{ext}'.")

    def mostrar_recorrido(self, tipo):
        if not self.recorridos:
            QMessageBox.warning(self, "Error", "Primero carga el archivo.")
            return

        recorrido_str = "\n".join(self.recorridos[tipo])
        self.textResultado.setPlainText(f"Recorrido {tipo.capitalize()}:\n" + recorrido_str)

    def exportar_resultados(self):
        if not self.recorridos:
            QMessageBox.warning(self, "Error", "Primero carga el archivo.")
            return
        exportar_csv(self.recorridos['inorder'])
        QMessageBox.information(self, "Listo", "CSV exportado correctamente.")
