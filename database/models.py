from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class Product(BaseModel):
    name: str
    category: str
    price: float
    discount: Optional[float] = 0.0
    rating: Optional[float] = 0.0
    review_count: Optional[int] = 0
    stock: Optional[int] = 0
    url: str
    website: str
    scraped_at: datetime = datetime.now()

class Sale(BaseModel):
    product_id: str
    quantity: int
    revenue: float
    date: datetime
    customer_id: Optional[str]

class Customer(BaseModel):
    name: Optional[str]
    email: Optional[str]
    location: Optional[str]
    purchase_history: List[str] = []

class Review(BaseModel):
    product_id: str
    rating: int
    text: str
    sentiment: Optional[str]
    date: datetime