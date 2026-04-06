# Configuration file for Web Scraper Application

import os
from pathlib import Path

# Project directories
PROJECT_ROOT = Path(__file__).parent
DATA_DIR = PROJECT_ROOT / "data"
LOGS_DIR = PROJECT_ROOT / "logs"

# Create directories if they don't exist
DATA_DIR.mkdir(exist_ok=True)
LOGS_DIR.mkdir(exist_ok=True)

# Scraping configuration
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}

REQUEST_TIMEOUT = 10
MAX_RETRIES = 3
RETRY_DELAY = 2

# Pagination
DEFAULT_PAGE_LIMIT = 10
DEFAULT_ITEMS_PER_PAGE = 20

# Proxy settings
USE_PROXY = False
PROXY_LIST = []

# Rate limiting
MIN_REQUEST_DELAY = 1  # seconds between requests
MAX_CONCURRENT_REQUESTS = 3

# File export formats
EXPORT_FORMATS = ['CSV', 'JSON', 'Excel']

# Logging
LOG_LEVEL = 'INFO'
LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'

# Legal compliance
RESPECT_ROBOTS_TXT = True
CHECK_TERMS_OF_SERVICE = True