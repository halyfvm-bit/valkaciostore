"""Dashboard window module."""
from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel
)
from PyQt5.QtCore import Qt


class DashboardWindow(QMainWindow):
    """Main dashboard window."""
    
    def __init__(self, config):
        """Initialize dashboard window."""
        super().__init__()
        self.config = config
        self.init_ui()
    
    def init_ui(self):
        """Initialize user interface."""
        self.setWindowTitle(f"{self.config.APP_NAME} - Dashboard")
        self.setGeometry(100, 100, self.config.WINDOW_WIDTH, self.config.WINDOW_HEIGHT)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        
        # Title
        title = QLabel("Dashboard")
        title.setStyleSheet("font-size: 24px; font-weight: bold;")
        main_layout.addWidget(title)
        
        # Menu buttons layout
        menu_layout = QHBoxLayout()
        
        # Menu buttons
        buttons = [
            ("Pedidos", self.open_pedidos),
            ("Clientes", self.open_clientes),
            ("Produtos", self.open_produtos),
            ("Estoque", self.open_estoque),
            ("Financeiro", self.open_financeiro),
            ("Relatórios", self.open_relatorios),
            ("Configurações", self.open_configuracoes),
        ]
        
        for button_text, callback in buttons:
            btn = QPushButton(button_text)
            btn.clicked.connect(callback)
            menu_layout.addWidget(btn)
        
        main_layout.addLayout(menu_layout)
        main_layout.addStretch()
    
    def open_pedidos(self):
        """Open orders window."""
        # TODO: Implement
        pass
    
    def open_clientes(self):
        """Open clients window."""
        # TODO: Implement
        pass
    
    def open_produtos(self):
        """Open products window."""
        # TODO: Implement
        pass
    
    def open_estoque(self):
        """Open inventory window."""
        # TODO: Implement
        pass
    
    def open_financeiro(self):
        """Open financial window."""
        # TODO: Implement
        pass
    
    def open_relatorios(self):
        """Open reports window."""
        # TODO: Implement
        pass
    
    def open_configuracoes(self):
        """Open settings window."""
        # TODO: Implement
        pass
