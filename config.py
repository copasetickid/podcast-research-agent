import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# API Configuration
LISTEN_NOTES_API_KEY = os.getenv('LISTEN_NOTES_API_KEY')

# App Configuration
APP_NAME = "Podcast Research Agent"
DEFAULT_SEARCH_LIMIT = 10
DEBUG_MODE = True

# Validation
if not LISTEN_NOTES_API_KEY:
    print("Warning: LISTEN_NOTES_API_KEY not found in environment variables")