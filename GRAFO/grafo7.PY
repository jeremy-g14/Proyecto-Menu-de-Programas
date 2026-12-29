import networkx as nx
from PyQt5.QtWidgets import (
    QWidget, QPushButton, QLineEdit, QLabel,
    QHBoxLayout, QVBoxLayout, QFrame, QInputDialog, QMessageBox
)
from PyQt5.QtGui import QPainter, QPen, QBrush, QColor, QFont
from PyQt5.QtCore import Qt

NODE_RADIUS = 20


class GraphCanvas(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAutoFillBackground(True)
        p = self.palette()
        p.setColor(self.backgroundRole(), QColor("#FFFFFF"))
        self.setPalette(p)

        self.positions = {}
        self.labels = {}
        self.edges = []
        self.G = nx.Graph()

        self.dragging_node = None
        self.drag_offset = (0, 0)

        self.path_nodes = []
        self.path_edges = []

    def paintEvent(self, event):
        qp = QPainter(self)
        qp.setRenderHint(QPainter.Antialiasing)

        # draw edges
        for u, v in self.edges:
            if u not in self.positions or v not in self.positions:
                continue
            x1, y1 = self.positions[u]
            x2, y2 = self.positions[v]

            if (u, v) in self.path_edges or (v, u) in self.path_edges:
                qp.setPen(QPen(QColor(255, 0, 0), 6))
            else:
                qp.setPen(QPen(Qt.black, 3))

            qp.drawLine(int(x1), int(y1), int(x2), int(y2))

        # draw nodes
        for n, (x, y) in self.positions.items():

            if n in self.path_nodes:
                brush = QBrush(QColor(255, 220, 0))
            else:
                brush = QBrush(QColor(230, 0, 0))

            qp.setPen(QPen(Qt.black, 4))
            qp.setBrush(brush)
            qp.drawEllipse(int(x - NODE_RADIUS), int(y - NODE_RADIUS),
                           NODE_RADIUS * 2, NODE_RADIUS * 2)

            qp.setPen(QPen(Qt.black))
            font = QFont("Arial", 12, QFont.Bold)
            qp.setFont(font)

            text = self.labels.get(n, str(n))
            fm = qp.fontMetrics()
            w = fm.horizontalAdvance(text)
            qp.drawText(int(x - w/2), int(y + 6), text)

    def node_at(self, x, y):
        for n, (nx_, ny_) in self.positions.items():
            if (nx_ - x) ** 2 + (ny_ - y) ** 2 <= NODE_RADIUS ** 2:
                return n
        return None


class Grafo7Widget(QWidget):
    def __init__(self):
        super().__init__()
        
        # Panel lateral
        self.panel_width = 200

        self.build_ui()

        # Canvas
        self.canvas = GraphCanvas(self)
        self.load_graph7()

        # Layout principal
        self.main_layout.addWidget(self.canvas)

        # Delegar eventos del canvas
        self.canvas.mousePressEvent = self.canvas_mousePressEvent
        self.canvas.mouseMoveEvent = self.canvas_mouseMoveEvent
        self.canvas.mouseReleaseEvent = self.canvas_mouseReleaseEvent
        self.canvas.mouseDoubleClickEvent = self.canvas_mouseDoubleClickEvent

    def build_ui(self):
        panel = QFrame()
        panel.setStyleSheet("""
            background-color: #222;
            color: white;
            border: 1px solid #555;
        """)
        panel.setFixedWidth(self.panel_width)

        # Entradas
        self.start_input = QLineEdit()
        self.start_input.setPlaceholderText("Inicio")
        self.start_input.setStyleSheet("background:#333; color:white;")

        self.end_input = QLineEdit()
        self.end_input.setPlaceholderText("Fin")
        self.end_input.setStyleSheet("background:#333; color:white;")

        run_btn = QPushButton("Recorrer BFS")
        clear_btn = QPushButton("Limpiar")

        button_style = """
        QPushButton {
            background:#444;
            color:white;
            border:1px solid #666;
            padding:6px;
        }
        QPushButton:hover {
            background:#555;
        }"""

        run_btn.setStyleSheet(button_style)
        clear_btn.setStyleSheet(button_style)

        run_btn.clicked.connect(self.on_run_bfs)
        clear_btn.clicked.connect(self.clear_path)

        # Layout panel
        pv = QVBoxLayout(panel)
        pv.addWidget(QLabel("CONTROLES"))
        pv.addSpacing(10)
        pv.addWidget(QLabel("Inicio:"))
        pv.addWidget(self.start_input)
        pv.addWidget(QLabel("Fin:"))
        pv.addWidget(self.end_input)
        pv.addWidget(run_btn)
        pv.addWidget(clear_btn)
        pv.addStretch()

        # Layout principal
        self.main_layout = QHBoxLayout(self)
        self.main_layout.addWidget(panel)
        self.main_layout.addSpacing(10)

    def load_graph7(self):
        edges = [(1,4), (2,4), (3,4), (4,5), (5,6)]
        self.canvas.G = nx.Graph()
        self.canvas.G.add_edges_from(edges)
        self.canvas.edges = edges

        # Posiciones
        x_offset = self.panel_width + 10
        self.canvas.positions = {
            1: (x_offset + 80, 200),
            2: (x_offset + 260, 60),
            3: (x_offset + 500, 180),
            4: (x_offset + 280, 260),
            5: (x_offset + 300, 400),
            6: (x_offset + 140, 480),
        }

        self.canvas.labels = {n: str(n) for n in self.canvas.G.nodes()}
        self.clear_path()

    # ================= EVENTOS DEL CANVAS ==================

    def canvas_mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            clicked = self.canvas.node_at(event.x(), event.y())
            if clicked:
                self.canvas.dragging_node = clicked
                px, py = self.canvas.positions[clicked]
                self.canvas.drag_offset = (px - event.x(), py - event.y())

    def canvas_mouseMoveEvent(self, event):
        if self.canvas.dragging_node is not None:
            x = event.x() + self.canvas.drag_offset[0]
            y = event.y() + self.canvas.drag_offset[1]

            # límites
            min_x = self.panel_width + NODE_RADIUS + 10
            max_x = self.width() - NODE_RADIUS - 10
            min_y = NODE_RADIUS + 10
            max_y = self.height() - NODE_RADIUS - 10

            x = max(min_x, min(max_x, x))
            y = max(min_y, min(max_y, y))

            self.canvas.positions[self.canvas.dragging_node] = (x, y)
            self.canvas.update()

    def canvas_mouseReleaseEvent(self, event):
        self.canvas.dragging_node = None

    def canvas_mouseDoubleClickEvent(self, event):
        clicked = self.canvas.node_at(event.x(), event.y())
        if clicked:
            new_label, ok = QInputDialog.getText(
                self, "Editar nodo", "Nuevo nombre:", 
                text=self.canvas.labels[clicked]
            )
            if ok and new_label.strip():
                self.canvas.labels[clicked] = new_label.strip()
                self.canvas.update()

    # =============== LOGICA BFS ===================

    def on_run_bfs(self):
        try:
            s = int(self.start_input.text())
            t = int(self.end_input.text())
        except:
            QMessageBox.warning(self, "Error", "Inicio y Fin deben ser números válidos.")
            return

        if s not in self.canvas.G.nodes() or t not in self.canvas.G.nodes():
            QMessageBox.warning(self, "Error", "Inicio o Fin no existen en el grafo.")
            return

        try:
            path = nx.shortest_path(self.canvas.G, s, t)
        except nx.NetworkXNoPath:
            QMessageBox.information(self, "Sin camino", "No existe camino entre los nodos.")
            return

        self.canvas.path_nodes = path
        self.canvas.path_edges = [(path[i], path[i+1]) for i in range(len(path)-1)]
        self.canvas.update()

    def clear_path(self):
        self.canvas.path_nodes = []
        self.canvas.path_edges = []
        self.canvas.update()
