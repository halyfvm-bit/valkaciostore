"""Financial management window module."""
from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QTableWidget, QComboBox
)
from PyQt5.QtCore import Qt


class FinanceiroWindow(QMainWindow):
    """Financial management window."""
    
    def __init__(self, config):
        """Initialize financial window."""
        super().__init__()
        self.config = config
        self.init_ui()
    
    def init_ui(self):
        """Initialize user interface."""
        self.setWindowTitle("Gerenciar Financeiro")
        self.setGeometry(100, 100, self.config.WINDOW_WIDTH, self.config.WINDOW_HEIGHT)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        
        # Filter layout
        filter_layout = QHBoxLayout()
        filter_combo = QComboBox()
        filter_combo.addItems(["Todas", "Receitas", "Despesas", "Pendentes", "Pagas"])
        filter_layout.addWidget(filter_combo)
        filter_layout.addStretch()
        main_layout.addLayout(filter_layout)
        
        # Buttons layout
        button_layout = QHBoxLayout()
        new_trans_btn = QPushButton("Nova Transação")
        mark_paid_btn = QPushButton("Marcar como Pago")
        delete_btn = QPushButton("Deletar")
        
        button_layout.addWidget(new_trans_btn)
        button_layout.addWidget(mark_paid_btn)
        button_layout.addWidget(delete_btn)
        button_layout.addStretch()
        
        main_layout.addLayout(button_layout)
        
        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels(["ID", "Descrição", "Tipo", "Valor", "Vencimento", "Status", "Método"])
        main_layout.addWidget(self.table)
