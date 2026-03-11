"""
Configuration module for Employee Training Analytics
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Config:
    """Application configuration"""
    
    # Database settings
    DB_TYPE = os.getenv('DB_TYPE', 'postgresql')
    DB_HOST = os.getenv('DB_HOST', 'localhost')
    DB_PORT = os.getenv('DB_PORT', '5432')
    DB_NAME = os.getenv('DB_NAME', 'training_db')
    DB_USER = os.getenv('DB_USER', 'postgres')
    DB_PASSWORD = os.getenv('DB_PASSWORD', '')
    
    # Dashboard settings
    DASH_HOST = os.getenv('DASH_HOST', '0.0.0.0')
    DASH_PORT = int(os.getenv('DASH_PORT', '8050'))
    DASH_DEBUG = os.getenv('DASH_DEBUG', 'True').lower() == 'true'
    
    # Report settings
    REPORT_OUTPUT_DIR = os.getenv('REPORT_OUTPUT_DIR', 'exports')
    REPORT_TIMEZONE = os.getenv('REPORT_TIMEZONE', 'UTC')
    
    # SQL queries directory
    SQL_DIR = 'sql'
    
    @classmethod
    def get_database_url(cls):
        """Generate database connection URL"""
        if cls.DB_TYPE == 'postgresql':
            return f"postgresql://{cls.DB_USER}:{cls.DB_PASSWORD}@{cls.DB_HOST}:{cls.DB_PORT}/{cls.DB_NAME}"
        elif cls.DB_TYPE == 'mysql':
            return f"mysql+pymysql://{cls.DB_USER}:{cls.DB_PASSWORD}@{cls.DB_HOST}:{cls.DB_PORT}/{cls.DB_NAME}"
        else:
            raise ValueError(f"Unsupported database type: {cls.DB_TYPE}")
