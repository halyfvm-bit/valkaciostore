"""Settings window module."""
from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QLineEdit, QTabWidget
)


class ConfiguracoesWindow(QMainWindow):
    """Settings window."""
    
    def __init__(self, config):
        """Initialize settings window."""
        super().__init__()
        self.config = config
        self.init_ui()
    
    def init_ui(self):
        """Initialize user interface."""
        self.setWindowTitle("Configurações")
        self.setGeometry(100, 100, self.config.WINDOW_WIDTH, self.config.WINDOW_HEIGHT)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        
        # Tabs
        tabs = QTabWidget()
        
        # Database tab
        db_tab = QWidget()
        db_layout = QVBoxLayout(db_tab)
        db_layout.addWidget(QLabel("Host:"))
        db_layout.addWidget(QLineEdit())
        db_layout.addWidget(QLabel("Usuário:"))
        db_layout.addWidget(QLineEdit())
        db_layout.addWidget(QLabel("Banco de Dados:"))
        db_layout.addWidget(QLineEdit())
        db_layout.addStretch()
        
        # Backup tab
        backup_tab = QWidget()
        backup_layout = QVBoxLayout(backup_tab)
        create_backup_btn = QPushButton("Criar Backup")
        restore_backup_btn = QPushButton("Restaurar Backup")
        backup_layout.addWidget(create_backup_btn)
        backup_layout.addWidget(restore_backup_btn)
        backup_layout.addStretch()
        
        tabs.addTab(db_tab, "Banco de Dados")
        tabs.addTab(backup_tab, "Backups")
        
        main_layout.addWidget(tabs)
        
        # Buttons
        button_layout = QHBoxLayout()
        save_btn = QPushButton("Salvar")
        cancel_btn = QPushButton("Cancelar")
        button_layout.addStretch()
        button_layout.addWidget(save_btn)
        button_layout.addWidget(cancel_btn)
        
        main_layout.addLayout(button_layout)
