import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

# Create sample reviews for demonstration
from review_analysis.models.review_models import Review
from review_analysis.nlp.sentiment_analyzer import analyze_reviews_batch, generate_insights
from datetime import datetime

# Sample reviews for demo
sample_reviews = [
    Review(
        text="Amazing quality! The product exceeded my expectations. Highly recommend.",
        rating=5,
        date=datetime.now(),
        reviewer_name="John Doe",
        verified_purchase=True,
        helpful_votes=15,
        website="Amazon"
    ),
    Review(
        text="Good value for money but delivery took too long. Product is okay.",
        rating=3,
        date=datetime.now(),
        reviewer_name="Jane Smith",
        verified_purchase=True,
        helpful_votes=8,
        website="Amazon"
    ),
    Review(
        text="Terrible quality. The product broke after 2 days. Very disappointed.",
        rating=1,
        date=datetime.now(),
        reviewer_name="Bob Wilson",
        verified_purchase=True,
        helpful_votes=20,
        website="Amazon"
    ),
    Review(
        text="Great design and performance. Would buy again!",
        rating=5,
        date=datetime.now(),
        reviewer_name="Alice Brown",
        verified_purchase=True,
        helpful_votes=12,
        website="Amazon"
    ),
    Review(
        text="Price is a bit high but quality justifies it. Good purchase.",
        rating=4,
        date=datetime.now(),
        reviewer_name="Charlie Davis",
        verified_purchase=True,
        helpful_votes=5,
        website="Amazon"
    ),
]

def get_demo_data():
    """Get demo analysis data for testing."""
    analyses = analyze_reviews_batch(sample_reviews)
    insights = generate_insights(sample_reviews, analyses)
    
    return {
        "reviews": sample_reviews,
        "analyses": analyses,
        "insights": insights
    }