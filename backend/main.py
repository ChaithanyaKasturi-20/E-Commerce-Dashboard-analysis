import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from database.connection import products_collection, sales_collection, customers_collection, reviews_collection, insert_one, find, count_documents, aggregate
from scraping.scrapers.amazon import scrape_amazon_product
from scraping.scrapers.flipkart import scrape_flipkart_product
from data_processing.sentiment_analysis import update_review_sentiments
import pandas as pd

app = FastAPI(title="E-Commerce Dashboard API")

class ScrapeRequest(BaseModel):
    url: str

@app.post("/scrape")
def scrape_product(request: ScrapeRequest):
    url = request.url
    if "amazon" in url.lower() or "amzn" in url.lower():
        product = scrape_amazon_product(url)
    elif "flipkart" in url.lower():
        product = scrape_flipkart_product(url)
    else:
        raise HTTPException(status_code=400, detail="Unsupported website")
    
    insert_one(products_collection, product.dict())
    return {"message": "Product scraped successfully", "product": product.dict()}

@app.get("/products")
def get_products():
    return products_collection

@app.get("/sales")
def get_sales():
    return sales_collection

@app.get("/insights")
def get_insights():
    # Simple insights
    total_products = len(products_collection)
    total_sales = sum(sale.get("revenue", 0) for sale in sales_collection)
    avg_rating_result = aggregate(products_collection, [{"$group": {"_id": None, "avg_rating": {"$avg": "$rating"}}}])
    avg_rating = avg_rating_result[0]["avg_rating"] if avg_rating_result else 0
    
    return {
        "total_products": total_products,
        "total_revenue": total_sales,
        "average_rating": avg_rating
    }

@app.post("/update_sentiments")
def update_sentiments():
    update_review_sentiments()
    return {"message": "Sentiments updated"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)