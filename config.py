import os

# Database Configuration
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
DATABASE_NAME = "ecommerce_dashboard"

# Scraping Configuration
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
SELENIUM_DRIVER_PATH = os.getenv("SELENIUM_DRIVER_PATH", "chromedriver.exe")

# API Keys (if needed)
AMAZON_API_KEY = os.getenv("AMAZON_API_KEY")
FLIPKART_API_KEY = os.getenv("FLIPKART_API_KEY")

# Dashboard Configuration
STREAMLIT_PORT = 8501
FASTAPI_PORT = 8000