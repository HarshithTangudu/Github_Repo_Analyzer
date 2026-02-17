import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'default-secret-key')
    GITHUB_TOKEN = os.getenv('GITHUB_TOKEN')
    DEBUG = os.getenv('FLASK_DEBUG', 'False').lower() in ('true', '1', 't')
    
    # GitHub API Configuration
    GITHUB_API_URL = "https://api.github.com"
    MAX_FILES_TO_ANALYZE = 2000
