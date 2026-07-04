"""Login window module."""
from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton
)
from PyQt5.QtCore import Qt
from ui.dashboard import DashboardWindow


class LoginWindow(QMainWindow):
    """Login window for user authentication."""
    
    def __init__(self, config):
        """Initialize login window."""
        super().__init__()
        self.config = config
        self.init_ui()
    
    def init_ui(self):
        """Initialize user interface."""
        self.setWindowTitle(self.config.APP_NAME)
        self.setGeometry(100, 100, 400, 300)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        
        # Title
        title = QLabel(self.config.APP_NAME)
        title.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(title)
        
        # Username
        username_label = QLabel("Usuário:")
        self.username_input = QLineEdit()
        main_layout.addWidget(username_label)
        main_layout.addWidget(self.username_input)
        
        # Password
        password_label = QLabel("Senha:")
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.Password)
        main_layout.addWidget(password_label)
        main_layout.addWidget(self.password_input)
        
        # Button layout
        button_layout = QHBoxLayout()
        login_btn = QPushButton("Entrar")
        login_btn.clicked.connect(self.on_login)
        button_layout.addWidget(login_btn)
        main_layout.addLayout(button_layout)
    
    def on_login(self):
        """Handle login button click."""
        username = self.username_input.text()
        password = self.password_input.text()
        
        if username and password:
            # TODO: Implement actual authentication
            self.open_dashboard()
        else:
            # TODO: Show error message
            pass
    
    def open_dashboard(self):
        """Open dashboard window."""
        self.dashboard = DashboardWindow(self.config)
        self.dashboard.show()
        self.close()
    
    def run(self):
        """Run the application."""
        self.show()


if __name__ == "__main__":
    import sys
    from PyQt5.QtWidgets import QApplication
    app = QApplication(sys.argv)
    window = LoginWindow(None)
    window.show()
    sys.exit(app.exec_())
