import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../..'))

from scraping.utils import get_soup
from database.models import Product
import re

def scrape_flipkart_product(url):
    soup = get_soup(url)
    
    # Extract product name
    name_elem = soup.find("span", {"class": "B_NuCI"})
    name = name_elem.text.strip() if name_elem else "Unknown"
    
    # Extract price
    price_elem = soup.find("div", {"class": "_30jeq3 _16Jk6d"})
    price = float(price_elem.text.replace("₹", "").replace(",", "")) if price_elem else 0.0
    
    # Extract rating
    rating_elem = soup.find("div", {"class": "_3LWZlK"})
    rating = float(rating_elem.text) if rating_elem else 0.0
    
    # Extract review count
    review_elem = soup.find("span", {"class": "_2_R_DZ"})
    review_count = int(re.search(r"(\d+)", review_elem.text).group(1)) if review_elem else 0
    
    category = "Fashion"  # Placeholder
    
    product = Product(
        name=name,
        category=category,
        price=price,
        rating=rating,
        review_count=review_count,
        url=url,
        website="Flipkart"
    )
    
    return product