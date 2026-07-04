"""Clients management window module."""
from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QTableWidget
)


class ClientesWindow(QMainWindow):
    """Clients management window."""
    
    def __init__(self, config):
        """Initialize clients window."""
        super().__init__()
        self.config = config
        self.init_ui()
    
    def init_ui(self):
        """Initialize user interface."""
        self.setWindowTitle("Gerenciar Clientes")
        self.setGeometry(100, 100, self.config.WINDOW_WIDTH, self.config.WINDOW_HEIGHT)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        
        # Buttons layout
        button_layout = QHBoxLayout()
        new_client_btn = QPushButton("Novo Cliente")
        edit_client_btn = QPushButton("Editar")
        delete_client_btn = QPushButton("Deletar")
        
        button_layout.addWidget(new_client_btn)
        button_layout.addWidget(edit_client_btn)
        button_layout.addWidget(delete_client_btn)
        button_layout.addStretch()
        
        main_layout.addLayout(button_layout)
        
        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["ID", "Nome", "Email", "Telefone", "Cidade", "Status"])
        main_layout.addWidget(self.table)
