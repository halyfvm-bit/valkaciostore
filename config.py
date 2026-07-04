"""Application configuration module."""
import os
import json
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Base configuration class."""
    
    # Application
    APP_NAME = "ValkacioStore ERP"
    APP_VERSION = "1.0.0"
    DEBUG = os.getenv("DEBUG", "False") == "True"
    
    # Database
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = int(os.getenv("DB_PORT", 3306))
    DB_USER = os.getenv("DB_USER", "root")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "")
    DB_NAME = os.getenv("DB_NAME", "valkaciostore")
    
    # Database URL
    SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    
    # UI
    WINDOW_WIDTH = 1200
    WINDOW_HEIGHT = 800
    THEME_FILE = "assets/theme.json"
    
    # File paths
    REPORTS_DIR = "reports/"
    BACKUP_DIR = "backup/"
    DATA_DIR = "data/"
    
    # Logging
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE = "logs/app.log"


class DevelopmentConfig(Config):
    """Development configuration."""
    DEBUG = True


class ProductionConfig(Config):
    """Production configuration."""
    DEBUG = False


def load_config():
    """Load configuration based on environment."""
    env = os.getenv("ENVIRONMENT", "development").lower()
    
    config_map = {
        "development": DevelopmentConfig,
        "production": ProductionConfig,
    }
    
    return config_map.get(env, DevelopmentConfig)
