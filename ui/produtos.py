"""Products management window module."""
from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QTableWidget
)


class ProdutosWindow(QMainWindow):
    """Products management window."""
    
    def __init__(self, config):
        """Initialize products window."""
        super().__init__()
        self.config = config
        self.init_ui()
    
    def init_ui(self):
        """Initialize user interface."""
        self.setWindowTitle("Gerenciar Produtos")
        self.setGeometry(100, 100, self.config.WINDOW_WIDTH, self.config.WINDOW_HEIGHT)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        
        # Buttons layout
        button_layout = QHBoxLayout()
        new_product_btn = QPushButton("Novo Produto")
        edit_product_btn = QPushButton("Editar")
        delete_product_btn = QPushButton("Deletar")
        
        button_layout.addWidget(new_product_btn)
        button_layout.addWidget(edit_product_btn)
        button_layout.addWidget(delete_product_btn)
        button_layout.addStretch()
        
        main_layout.addLayout(button_layout)
        
        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels(["ID", "Código", "Nome", "Categoria", "Custo", "Venda", "Status"])
        main_layout.addWidget(self.table)
