"""Database backup functionality."""
import os
import subprocess
from datetime import datetime
from config import Config
from loguru import logger


class BackupManager:
    """Handle database backups."""
    
    def __init__(self):
        """Initialize backup manager."""
        self.backup_dir = Config.BACKUP_DIR
        os.makedirs(self.backup_dir, exist_ok=True)
    
    def create_backup(self, backup_name=None):
        """Create database backup."""
        if backup_name is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_name = f"backup_{timestamp}.sql"
        
        backup_path = os.path.join(self.backup_dir, backup_name)
        
        try:
            command = (
                f"mysqldump -h {Config.DB_HOST} -u {Config.DB_USER} "
                f"-p{Config.DB_PASSWORD} {Config.DB_NAME} > {backup_path}"
            )
            subprocess.run(command, shell=True, check=True)
            logger.info(f"Backup created successfully: {backup_path}")
            return backup_path
        except subprocess.CalledProcessError as e:
            logger.error(f"Backup failed: {e}")
            raise
    
    def restore_backup(self, backup_path):
        """Restore database from backup."""
        if not os.path.exists(backup_path):
            logger.error(f"Backup file not found: {backup_path}")
            raise FileNotFoundError(f"Backup file not found: {backup_path}")
        
        try:
            command = (
                f"mysql -h {Config.DB_HOST} -u {Config.DB_USER} "
                f"-p{Config.DB_PASSWORD} {Config.DB_NAME} < {backup_path}"
            )
            subprocess.run(command, shell=True, check=True)
            logger.info(f"Backup restored successfully from: {backup_path}")
        except subprocess.CalledProcessError as e:
            logger.error(f"Restore failed: {e}")
            raise
    
    def list_backups(self):
        """List all available backups."""
        backups = []
        for filename in os.listdir(self.backup_dir):
            if filename.endswith(".sql"):
                filepath = os.path.join(self.backup_dir, filename)
                size = os.path.getsize(filepath)
                mtime = datetime.fromtimestamp(os.path.getmtime(filepath))
                backups.append({
                    "name": filename,
                    "path": filepath,
                    "size": size,
                    "date": mtime
                })
        return sorted(backups, key=lambda x: x["date"], reverse=True)
