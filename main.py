
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QHBoxLayout, QVBoxLayout,
    QListWidget, QListWidgetItem, QStackedWidget, QLabel,
    QFrame, QPushButton
)
from PyQt5.QtCore import (
    Qt, QPoint, QEasingCurve, QPropertyAnimation, QParallelAnimationGroup
)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

SUBDIRS = [
    "ARBOLES BINARIOS",
    "CADENAS",
    "CALCULADORA",
    "FORMULARIOS DE EXPRESIONES",
    "GRAFO"
    
]

for d in SUBDIRS:
    p = os.path.join(BASE_DIR, d)
    if p not in sys.path:
        sys.path.append(p)

imports = {
    "Árboles Binarios": ("arboles_bst", "BSTWidget"),

    "Clasificador de Cadenas": ("Clasificador_Cadenas", "ClasificadorCadenas"),
    "Comparador de Cadenas": ("comparador_cadenas", "ComparadorCadenas"),

    "Calculadora": ("pyclac", "PyCalcWidget"),

    "Formulario/Expresiones": ("ExprecionesRegulares", "RegistroWidget"),

    "Grafo I7": ("grafo7", "Grafo7Widget"),
    "Grafo I9": ("grafo9", "Grafo9Widget"),
}

FULLSCREEN_WIDGETS = ["Grafo I7", "Grafo I9"]

def try_import(module_name, class_name):
    try:
        module = __import__(module_name)
        cls = getattr(module, class_name)
        return cls, None
    except Exception as e:
        return None, str(e)



#   Animacion

class AnimatedStackedWidget(QStackedWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.m_speed = 400
        self.m_animation_type = QEasingCurve.OutCubic
        self.m_active = False

    def setCurrentIndexAnimated(self, index):
        if index == self.currentIndex() or self.m_active:
            return

        self.m_active = True
        widget_now = self.widget(self.currentIndex())
        widget_next = self.widget(index)

        width = int(self.width())
        height = int(self.height())

        widget_next.setGeometry(width, 0, width, height)

        anim_now = QPropertyAnimation(widget_now, b"pos")
        anim_now.setDuration(self.m_speed)
        anim_now.setEasingCurve(self.m_animation_type)
        anim_now.setStartValue(QPoint(0, 0))
        anim_now.setEndValue(QPoint(-width, 0))

        anim_next = QPropertyAnimation(widget_next, b"pos")
        anim_next.setDuration(self.m_speed)
        anim_next.setEasingCurve(self.m_animation_type)
        anim_next.setStartValue(QPoint(width, 0))
        anim_next.setEndValue(QPoint(0, 0))

        group = QParallelAnimationGroup(self)
        group.addAnimation(anim_now)
        group.addAnimation(anim_next)
        group.finished.connect(lambda: self._done(index))
        group.start()

    def _done(self, index):
        self.setCurrentIndex(index)
        self.widget(index).setGeometry(0, 0, self.width(), self.height())
        self.m_active = False


#  Ventana del main

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("SEMESTRAL - Launcher")
        self.resize(1200, 720)

        # Modo oscuro blue
        self.setStyleSheet("""
            QWidget {
                background-color: #0A0F1F;
                color: #E0E6F8;
                font-family: 'Segoe UI';
                font-size: 14px;
            }

            QLabel {
                color: #E0E6F8;
            }

            QPushButton {
                background-color: #12315A;
                border: 1px solid #1E3A5F;
                padding: 10px;
                border-radius: 10px;
                color: #E0E6F8;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #1A3F73;
            }

            QPushButton:pressed {
                background-color: #0D2542;
            }

            QFrame {
                background-color: #0A0F1F;
            }

            QListWidget {
                background-color: #111828;
                border: none;
            }

            QListWidget::item {
                padding: 10px;
            }

            QListWidget::item:selected {
                background-color: #1A3F73;
                color: white;
            }

            QLineEdit {
                background-color: #0F162B;
                border: 1px solid #264B77;
                border-radius: 6px;
                padding: 6px;
                color: #E0E6F8;
            }
        """)

        self.main_stack = QStackedWidget(self)
        layout = QVBoxLayout(self)
        layout.addWidget(self.main_stack)

        self.main_stack.addWidget(self._build_welcome())
        self.main_stack.addWidget(self._build_launcher())

   
    #   Pagina de bienvenida
   
    def _build_welcome(self):
        page = QWidget()
        v = QVBoxLayout(page)

        title = QLabel("BIENVENIDO AL PROYECTO SEMESTRAL")
        title.setStyleSheet("font-size: 42px; font-weight: bold; color: #D7E3FF;")
        title.setAlignment(Qt.AlignCenter)

        subtitle = QLabel("Explora todas las herramientas graficas.")
        subtitle.setStyleSheet("font-size: 20px; color: #A5B4D4;")
        subtitle.setAlignment(Qt.AlignCenter)

        btn = QPushButton("EXPLORAR")
        btn.setFixedSize(260, 60)
        btn.setStyleSheet("""
            QPushButton {
                background-color: #1A3F73;
                border-radius: 12px;
                font-size: 22px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #265A9D;
            }
        """)
        btn.clicked.connect(self._go_to_launcher)

        v.addStretch()
        v.addWidget(title)
        v.addWidget(subtitle)
        v.addSpacing(40)
        v.addWidget(btn, alignment=Qt.AlignCenter)
        v.addStretch()
        return page

    def _go_to_launcher(self):
        self.main_stack.setCurrentIndex(1)

  
    #   Laucher
    
    def _build_launcher(self):
        page = QWidget()
        main_l = QHBoxLayout(page)

        sidebar = QFrame()
        sidebar.setFixedWidth(240)
        sidebar.setStyleSheet("""
            background-color: #111828;
            color: white;
        """)
        side_layout = QVBoxLayout(sidebar)

        header = QLabel("PROYECTOS")
        header.setAlignment(Qt.AlignCenter)
        header.setStyleSheet("font-weight: bold; font-size: 18px; padding: 12px;")
        side_layout.addWidget(header)

        self.list_widget = QListWidget()
        side_layout.addWidget(self.list_widget)
        side_layout.addStretch()

        self.stack = AnimatedStackedWidget()

        main_l.addWidget(sidebar)
        main_l.addWidget(self.stack, 1)

        self._load_modules()

        self.list_widget.currentRowChanged.connect(
            lambda i: self.stack.setCurrentIndexAnimated(i)
        )

        return page


    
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
            background: #142038;
            border: 1px solid #1E3A5F;
            border-radius: 8px;
        """)

        layout.addWidget(header)
        layout.addStretch(1)
        layout.addWidget(widget, alignment=Qt.AlignCenter)
        layout.addStretch(1)

        return container

    def _load_modules(self):
        for name, (mod_name, class_name) in imports.items():
            cls, err = try_import(mod_name, class_name)

            if cls:
                try:
                    widget = cls()
                except Exception as e:
                    widget = self._error_widget(str(e))
            else:
                widget = self._error_widget(err)

            self.list_widget.addItem(QListWidgetItem(name))

            if name in FULLSCREEN_WIDGETS:
                self.stack.addWidget(widget)
            else:
                self.stack.addWidget(self._wrap_center(widget, name))

        self.list_widget.setCurrentRow(0)

    def _error_widget(self, msg):
        lbl = QLabel("ERROR AL CARGAR MÓDULO:\n\n" + msg)
        lbl.setAlignment(Qt.AlignTop)
        lbl.setStyleSheet("color: red; padding: 8px;")
        return lbl


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec_())
