"""Inventory management window module."""
from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QTableWidget
)


class EstoqueWindow(QMainWindow):
    """Inventory management window."""
    
    def __init__(self, config):
        """Initialize inventory window."""
        super().__init__()
        self.config = config
        self.init_ui()
    
    def init_ui(self):
        """Initialize user interface."""
        self.setWindowTitle("Gerenciar Estoque")
        self.setGeometry(100, 100, self.config.WINDOW_WIDTH, self.config.WINDOW_HEIGHT)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        
        # Buttons layout
        button_layout = QHBoxLayout()
        add_stock_btn = QPushButton("Adicionar Estoque")
        remove_stock_btn = QPushButton("Remover Estoque")
        adjust_btn = QPushButton("Ajustar")
        
        button_layout.addWidget(add_stock_btn)
        button_layout.addWidget(remove_stock_btn)
        button_layout.addWidget(adjust_btn)
        button_layout.addStretch()
        
        main_layout.addLayout(button_layout)
        
        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["ID Produto", "Nome Produto", "Quantidade", "Mínimo", "Localização", "Status"])
        main_layout.addWidget(self.table)
