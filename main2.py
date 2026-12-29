#!/usr/bin/env python3
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QHBoxLayout, QVBoxLayout,
    QListWidget, QListWidgetItem, QStackedWidget, QLabel, QFrame
)
from PyQt5.QtCore import (
    Qt, QRect, QPropertyAnimation, QEasingCurve, 
    QPoint, QParallelAnimationGroup
)

BASE_DIR = os.getcwd()
SUBDIRS = [
    "ARBOLES BINARIOS",
    "CADENAS",
    "CALCULADORA",
    "FORMULARIOS DE EXPRESIONES",
    "GRAFO"
]

# Agregamos las carpetas al PATH
for d in SUBDIRS:
    p = os.path.join(BASE_DIR, d)
    if p not in sys.path:
        sys.path.append(p)

imports = {
    "Árboles Binarios": ("arboles_bst", "BSTWidget"),
    "Comparador de Cadenas": ("comparador_cadenas", "ComparadorCadenas"),
    "Clasificador de Cadenas": ("Clasificador_Cadenas", "ClasificadorCadenas"),
    "Calculadora": ("pyclac", "PyCalcWidget"),
    "Formulario/Expresiones": ("ExprecionesRegulares", "RegistroWidget"),
    "Grafo I7": ("grafo7", "Grafo7Widget"),
    "Grafo I9": ("grafo9", "Grafo9Widget"),
}

FULLSCREEN_WIDGETS = ["Grafo I7", "Grafo I9"]

def try_import(module_name, class_name):
    try:
        mod = __import__(module_name)
        return getattr(mod, class_name), None
    except Exception as e:
        return None, f"{module_name}.{class_name} -> {e}"

# === CLASE DE ANIMACIÓN AGREGADA ===
class AnimatedStackedWidget(QStackedWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.m_speed = 400  # Duración de la animación en ms
        self.m_animation_type = QEasingCurve.OutCubic
        self.m_active = False

    def setCurrentIndexAnimated(self, index):
        # Si ya está en ese índice o hay animación en curso, no hacemos nada
        if index == self.currentIndex() or self.m_active:
            return

        self.m_active = True
        
        # Obtenemos widgets actual y siguiente
        widget_now = self.widget(self.currentIndex())
        widget_next = self.widget(index)
        
        # Obtenemos dimensiones COMO ENTEROS
        width = int(self.width())
        height = int(self.height())
        
        # Preparamos el siguiente widget fuera de la pantalla (a la derecha)
        widget_next.setGeometry(width, 0, width, height)
        
        # Animación para mover el widget actual hacia la izquierda
        anim_now = QPropertyAnimation(widget_now, b"pos")
        anim_now.setDuration(self.m_speed)
        anim_now.setEasingCurve(self.m_animation_type)
        anim_now.setStartValue(QPoint(0, 0))
        anim_now.setEndValue(QPoint(-width, 0))

        # Animación para mover el siguiente widget desde la derecha hacia el centro
        anim_next = QPropertyAnimation(widget_next, b"pos")
        anim_next.setDuration(self.m_speed)
        anim_next.setEasingCurve(self.m_animation_type)
        anim_next.setStartValue(QPoint(width, 0))
        anim_next.setEndValue(QPoint(0, 0))

        # Agrupamos las animaciones para que ocurran a la vez
        self.animgroup = QParallelAnimationGroup(self)
        self.animgroup.addAnimation(anim_now)
        self.animgroup.addAnimation(anim_next)
        
        # Conectamos el final de la animación para limpiar
        self.animgroup.finished.connect(lambda: self._animation_done(index))
        self.animgroup.start()

    def _animation_done(self, index):
        self.setCurrentIndex(index)
        # Aseguramos que el widget quede bien posicionado al terminar
        self.widget(index).setGeometry(0, 0, self.width(), self.height())
        self.m_active = False

# === VENTANA PRINCIPAL ===
class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("SEMESTRAL - Launcher")
        self.resize(1200, 720)
        self._build_ui()
        self._load_modules()

    def _wrap_center(self, widget, title):
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setContentsMargins(20, 20, 20, 20)

        header = QLabel(title)
        header.setAlignment(Qt.AlignCenter)
        header.setStyleSheet("""
            font-size: 20px;
            font-weight: bold;
            padding: 10px;
            background: #eeeeee;
            border: 1px solid #cccccc;
            border-radius: 6px;
        """)

        layout.addWidget(header)
        layout.addStretch(1)
        layout.addWidget(widget, alignment=Qt.AlignCenter)
        layout.addStretch(1)

        return container

    def _build_ui(self):
        main_l = QHBoxLayout(self)

        sidebar = QFrame()
        sidebar.setFixedWidth(240)
        sidebar.setStyleSheet("background: #1f1f1f; color: white;")
        side_layout = QVBoxLayout(sidebar)

        header = QLabel("PROYECTOS")
        header.setAlignment(Qt.AlignCenter)
        header.setStyleSheet("font-weight:bold; font-size: 16px; padding:10px;")
        side_layout.addWidget(header)

        self.list_widget = QListWidget()
        self.list_widget.setStyleSheet(
            "QListWidget{ background:#2b2b2b; color:white; }"
            "QListWidget::item:selected{ background:#3a3a3a; }"
        )
        side_layout.addWidget(self.list_widget)
        side_layout.addStretch()

        # AQUÍ USAMOS LA CLASE PERSONALIZADA
        self.stack = AnimatedStackedWidget() 
        
        main_l.addWidget(sidebar)
        main_l.addWidget(self.stack, 1)

        self.module_info = imports
        # Conectamos la señal de cambio de fila
        self.list_widget.currentRowChanged.connect(self._on_row_changed)

    def _load_modules(self):
        for name, (mod_name, class_name) in self.module_info.items():
            cls, err = try_import(mod_name, class_name)

            if cls:
                try:
                    widget = cls()
                except Exception as e:
                    widget = self._make_error_widget(str(e))
            else:
                widget = self._make_error_widget(err)

            self.list_widget.addItem(QListWidgetItem(name))

            if name in FULLSCREEN_WIDGETS:
                self.stack.addWidget(widget)
            else:
                wrapped = self._wrap_center(widget, name)
                self.stack.addWidget(wrapped)

        self.list_widget.setCurrentRow(0)

    def _make_error_widget(self, msg):
        lbl = QLabel("ERROR AL CARGAR MÓDULO:\n\n" + msg)
        lbl.setAlignment(Qt.AlignTop)
        lbl.setStyleSheet("color: red; padding: 8px;")
        return lbl

    def _on_row_changed(self, index):
        # LLAMAMOS A LA FUNCIÓN ANIMADA
        self.stack.setCurrentIndexAnimated(index)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec_())