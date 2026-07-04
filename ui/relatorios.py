"""Reports generation window module."""
from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QComboBox, QLabel
)


class RelatoriosWindow(QMainWindow):
    """Reports generation window."""
    
    def __init__(self, config):
        """Initialize reports window."""
        super().__init__()
        self.config = config
        self.init_ui()
    
    def init_ui(self):
        """Initialize user interface."""
        self.setWindowTitle("Relatórios")
        self.setGeometry(100, 100, self.config.WINDOW_WIDTH, self.config.WINDOW_HEIGHT)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        
        # Report selection
        report_label = QLabel("Selecione um relatório:")
        report_combo = QComboBox()
        report_combo.addItems([
            "Vendas por Período",
            "Clientes Ativos",
            "Produtos mais Vendidos",
            "Movimentação de Estoque",
            "Fluxo de Caixa",
            "Contas a Pagar",
            "Contas a Receber"
        ])
        
        main_layout.addWidget(report_label)
        main_layout.addWidget(report_combo)
        
        # Buttons
        button_layout = QHBoxLayout()
        generate_btn = QPushButton("Gerar Relatório")
        export_pdf_btn = QPushButton("Exportar PDF")
        export_excel_btn = QPushButton("Exportar Excel")
        
        button_layout.addWidget(generate_btn)
        button_layout.addWidget(export_pdf_btn)
        button_layout.addWidget(export_excel_btn)
        button_layout.addStretch()
        
        main_layout.addLayout(button_layout)
        main_layout.addStretch()
