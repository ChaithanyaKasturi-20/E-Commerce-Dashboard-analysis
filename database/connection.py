import json
import os
from config import DATABASE_NAME

DATA_FILE = f"{DATABASE_NAME}.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return {"products": [], "sales": [], "customers": [], "reviews": []}

def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=4)

data = load_data()

# Collections (simulated)
products_collection = data["products"]
sales_collection = data["sales"]
customers_collection = data["customers"]
reviews_collection = data["reviews"]

def insert_one(collection, item):
    collection.append(item)
    save_data(data)

def find(collection, query={}, projection=None):
    # Simple find, ignore query for now
    return collection

def count_documents(collection, query={}):
    return len(collection)

def aggregate(collection, pipeline):
    # Simple aggregate for avg
    if pipeline and "$group" in str(pipeline):
        values = [item["rating"] for item in collection if "rating" in item]
        if values:
            return [{"avg_rating": sum(values)/len(values)}]
    return []