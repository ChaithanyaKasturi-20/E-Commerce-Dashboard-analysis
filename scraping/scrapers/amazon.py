import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../..'))

from scraping.utils import get_soup
from database.models import Product
import re

def scrape_amazon_product(url):
    soup = get_soup(url)
    
    # Extract product name
    name_elem = soup.find("span", {"id": "productTitle"})
    name = name_elem.text.strip() if name_elem else "Unknown"
    
    # Extract price
    price_elem = soup.find("span", {"class": "a-price-whole"})
    price = float(price_elem.text.replace(",", "").replace("₹", "")) if price_elem else 0.0
    
    # Extract rating
    rating_elem = soup.find("span", {"class": "a-icon-alt"})
    rating = float(re.search(r"(\d+\.\d+)", rating_elem.text).group(1)) if rating_elem else 0.0
    
    # Extract review count
    review_elem = soup.find("span", {"id": "acrCustomerReviewText"})
    review_count = int(re.search(r"(\d+)", review_elem.text).group(1)) if review_elem else 0
    
    # Category (simplified)
    category = "Electronics"  # Placeholder, need better extraction
    
    product = Product(
        name=name,
        category=category,
        price=price,
        rating=rating,
        review_count=review_count,
        url=url,
        website="Amazon"
    )
    
    return product