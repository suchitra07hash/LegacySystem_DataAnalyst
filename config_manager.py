"""
Configuration Management for LegacySystem_Analyst Agent

This module handles loading and managing configuration from config.json
"""

import json
import os
import logging
from typing import Dict, Any, Optional
from pathlib import Path

logger = logging.getLogger(__name__)


class ConfigManager:
    """Manages agent configuration"""
    
    def __init__(self, config_path: str = 'config.json'):
        """
        Initialize configuration manager
        
        Args:
            config_path: Path to config.json file
        """
        self.config_path = config_path
        self.config = {}
        self.load_config()
    
    def load_config(self):
        """Load configuration from JSON file"""
        try:
            if os.path.exists(self.config_path):
                with open(self.config_path, 'r') as f:
                    self.config = json.load(f)
                logger.info(f"✓ Configuration loaded from {self.config_path}")
            else:
                logger.warning(f"Configuration file not found: {self.config_path}")
                self.config = self._get_default_config()
        except Exception as e:
            logger.error(f"Error loading config: {e}")
            self.config = self._get_default_config()
    
    def save_config(self, path: Optional[str] = None):
        """
        Save configuration to file
        
        Args:
            path: Optional path to save config (defaults to original path)
        """
        save_path = path or self.config_path
        try:
            with open(save_path, 'w') as f:
                json.dump(self.config, f, indent=2)
            logger.info(f"✓ Configuration saved to {save_path}")
        except Exception as e:
            logger.error(f"Error saving config: {e}")
    
    def get_database_config(self) -> Dict[str, Any]:
        """Get database configuration"""
        db_config = self.config.get('database', {})
        db_type = db_config.get('type', 'sqlite').lower()
        
        return {
            'type': db_type,
            'params': db_config.get(db_type, {})
        }
    
    def get_email_config(self) -> Dict[str, Any]:
        """Get email configuration"""
        return self.config.get('email', {
            'enabled': False,
            'sender_email': '',
            'password': ''
        })
    
    def get_output_config(self) -> Dict[str, Any]:
        """Get output configuration"""
        return self.config.get('output', {
            'report_filename': 'Database_Analysis_Report.pptx',
            'diagram_filename': 'er_diagram.png',
            'output_directory': './'
        })
    
    def get_recipients(self) -> Dict[str, str]:
        """Get email recipients"""
        return self.config.get('recipients', {
            'primary': 'suchitra.sahoo@accenture.com',
            'secondary': 'jeetu.rawal@accenture.com'
        })
    
    def get_analysis_config(self) -> Dict[str, bool]:
        """Get analysis options"""
        return self.config.get('analysis', {
            'include_row_counts': True,
            'include_business_insights': True,
            'generate_er_diagram': True,
            'generate_powerpoint': True
        })
    
    def update_database_config(self, db_type: str, params: Dict[str, Any]):
        """Update database configuration"""
        if 'database' not in self.config:
            self.config['database'] = {}
        
        self.config['database']['type'] = db_type
        self.config['database'][db_type] = params
        self.save_config()
    
    def update_email_config(self, email_config: Dict[str, Any]):
        """Update email configuration"""
        if 'email' not in self.config:
            self.config['email'] = {}
        
        self.config['email'].update(email_config)
        self.save_config()
    
    @staticmethod
    def _get_default_config() -> Dict[str, Any]:
        """Get default configuration"""
        return {
            "database": {
                "type": "sqlite",
                "sqlite": {
                    "database_path": "banking.db"
                }
            },
            "email": {
                "enabled": False,
                "sender_email": "",
                "password": ""
            },
            "recipients": {
                "primary": "suchitra.sahoo@accenture.com",
                "secondary": "jeetu.rawal@accenture.com"
            },
            "output": {
                "report_filename": "Database_Analysis_Report.pptx",
                "diagram_filename": "er_diagram.png",
                "output_directory": "./"
            },
            "analysis": {
                "include_row_counts": True,
                "include_business_insights": True,
                "generate_er_diagram": True,
                "generate_powerpoint": True
            }
        }


class EnvironmentConfig:
    """Load configuration from environment variables"""
    
    @staticmethod
    def load_from_env() -> Dict[str, Any]:
        """Load configuration from environment variables"""
        return {
            'database': {
                'type': os.getenv('DB_TYPE', 'sqlite'),
                'host': os.getenv('DB_HOST'),
                'port': os.getenv('DB_PORT'),
                'user': os.getenv('DB_USER'),
                'password': os.getenv('DB_PASSWORD'),
                'database': os.getenv('DB_NAME'),
                'database_path': os.getenv('DB_PATH', 'banking.db')
            },
            'email': {
                'enabled': os.getenv('EMAIL_ENABLED', 'false').lower() == 'true',
                'sender_email': os.getenv('EMAIL_SENDER'),
                'password': os.getenv('EMAIL_PASSWORD'),
                'smtp_server': os.getenv('SMTP_SERVER', 'smtp.gmail.com'),
                'smtp_port': int(os.getenv('SMTP_PORT', 587))
            },
            'recipients': {
                'primary': os.getenv('EMAIL_PRIMARY', 'suchitra.sahoo@accenture.com'),
                'secondary': os.getenv('EMAIL_SECONDARY', 'jeetu.rawal@accenture.com')
            }
        }


def get_config(source: str = 'file') -> Dict[str, Any]:
    """
    Get configuration from specified source
    
    Args:
        source: 'file' for config.json or 'env' for environment variables
        
    Returns:
        Configuration dictionary
    """
    if source == 'env':
        return EnvironmentConfig.load_from_env()
    else:
        config_manager = ConfigManager()
        return {
            'database': config_manager.get_database_config(),
            'email': config_manager.get_email_config(),
            'recipients': config_manager.get_recipients(),
            'output': config_manager.get_output_config(),
            'analysis': config_manager.get_analysis_config()
        }


if __name__ == '__main__':
    # Test configuration loading
    logging.basicConfig(level=logging.INFO)
    
    print("Loading configuration...")
    config = ConfigManager()
    
    print("\n=== Database Configuration ===")
    db_config = config.get_database_config()
    print(f"Type: {db_config['type']}")
    print(f"Params: {db_config['params']}")
    
    print("\n=== Email Configuration ===")
    email_config = config.get_email_config()
    print(f"Enabled: {email_config.get('enabled', False)}")
    print(f"Sender: {email_config.get('sender_email', 'Not configured')}")
    
    print("\n=== Recipients ===")
    recipients = config.get_recipients()
    print(f"Primary: {recipients.get('primary')}")
    print(f"Secondary: {recipients.get('secondary')}")
    
    print("\n✓ Configuration test completed")
