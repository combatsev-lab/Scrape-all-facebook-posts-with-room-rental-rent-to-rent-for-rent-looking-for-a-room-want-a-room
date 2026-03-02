# Configuration Settings for Facebook Scraper

# Keywords to look for
KEYWORDS = ["room rental", "rent to rent", "looking for a room", "want a room"]

# Output paths
OUTPUT_PATH = './output/'

# Scraper parameters
SCRAPER_PARAMETERS = {
    'limit': 100,
    'timeout': 5,
    'headers': {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
    }
}