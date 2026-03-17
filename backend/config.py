import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    OWM_API_KEY = os.getenv('OWM_API_KEY', '')
    OWM_BASE_URL = 'https://api.openweathermap.org/data/2.5'
    CACHE_TTL = int(os.getenv('CACHE_TTL', 600))       # seconds (default 10 min)
    DEBUG = os.getenv('FLASK_ENV', 'development') == 'development'
    PORT = int(os.getenv('PORT', 5000))
    ALLOWED_ORIGINS = os.getenv(
        'ALLOWED_ORIGINS', 'http://localhost:3000,http://127.0.0.1:5500'
    ).split(',')
