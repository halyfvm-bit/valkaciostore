"""Main entry point for ERP ValkacioStore application."""
import sys
from ui.login import LoginWindow
from config import load_config


def main():
    """Initialize and run the application."""
    # Load configuration
    config = load_config()
    
    # Initialize login window
    app = LoginWindow(config)
    app.run()


if __name__ == "__main__":
    main()
