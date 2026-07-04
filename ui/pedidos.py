"""Orders management window module."""
from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QTableWidget, QTableWidgetItem
)
from PyQt5.QtCore import Qt


class PedidosWindow(QMainWindow):
    """Orders management window."""
    
    def __init__(self, config):
        """Initialize orders window."""
        super().__init__()
        self.config = config
        self.init_ui()
    
    def init_ui(self):
        """Initialize user interface."""
        self.setWindowTitle("Gerenciar Pedidos")
        self.setGeometry(100, 100, self.config.WINDOW_WIDTH, self.config.WINDOW_HEIGHT)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        
        # Buttons layout
        button_layout = QHBoxLayout()
        new_order_btn = QPushButton("Novo Pedido")
        edit_order_btn = QPushButton("Editar")
        delete_order_btn = QPushButton("Deletar")
        
        button_layout.addWidget(new_order_btn)
        button_layout.addWidget(edit_order_btn)
        button_layout.addWidget(delete_order_btn)
        button_layout.addStretch()
        
        main_layout.addLayout(button_layout)
        
        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["ID", "Número", "Cliente", "Data", "Status", "Total"])
        main_layout.addWidget(self.table)
