import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class Review(BaseModel):
    text: str
    rating: float
    date: datetime
    reviewer_name: Optional[str] = None
    verified_purchase: Optional[bool] = False
    helpful_votes: Optional[int] = 0
    website: str = "Unknown"
    product_url: str = ""
    
class ReviewAnalysis(BaseModel):
    review: Review
    sentiment: str  # Positive, Neutral, Negative
    sentiment_score: float  # -1 to 1
    keywords: list = []
    aspects: dict = {}  # aspect: sentiment
    
class ReviewReport(BaseModel):
    total_reviews: int
    average_rating: float
    sentiment_distribution: dict
    top_positive_aspects: list
    top_negative_aspects: list
    keywords: dict
    recommendations: str
    rating_distribution: dict