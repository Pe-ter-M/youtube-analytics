# config.py - Secure configuration with environment variables
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# YouTube API Configuration from environment variables
API_KEY = os.getenv('YOUTUBE_API_KEY')

# Channel IDs to monitor
CHANNEL_IDS = [
    "UC_x5XG1OV2P6uZZ5FSM9Ttw",  # Google Developers
    "UCBJycsmduvYEL83R_U4JriQ",  # Marques Brownlee
    "UCsXVk37bltHxD1rDPwtNM8Q",  # Kurzgesagt
    "UCXuqSBlHAE6Xw-yeJA0Tunw",  # Linus Tech Tips
]

# Database configuration
DATABASE_NAME = os.getenv('DATABASE_NAME', 'youtube_analytics.db')  # Default value if not set

# Validate required environment variables
def validate_config():
    """Validate that all required environment variables are set"""
    if not API_KEY:
        raise ValueError("❌ YOUTUBE_API_KEY environment variable is not set. Please check your .env file")
    
    if not API_KEY.startswith('AIza'):
        raise ValueError("❌ Invalid YouTube API key format. Should start with 'AIza'")
    
    print("✅ Configuration validated successfully!")
    return True

# Test configuration when module is imported
if __name__ == "__main__":
    validate_config()