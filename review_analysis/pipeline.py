import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../..'))

from typing import List, Dict
from review_analysis.models.review_models import Review, ReviewAnalysis
from review_analysis.scrapers.review_scraper import get_reviews_from_url
from review_analysis.nlp.sentiment_analyzer import analyze_reviews_batch, generate_insights

class ReviewAnalysisPipeline:
    """
    Complete pipeline for scraping, analyzing, and generating insights from reviews.
    """
    
    def __init__(self, url: str):
        self.url = url
        self.reviews = []
        self.analyses = []
        self.insights = {}
    
    def execute(self) -> Dict:
        """
        Execute the complete pipeline.
        """
        # Step 1: Scrape reviews
        self.reviews = get_reviews_from_url(self.url)
        
        if not self.reviews:
            return {
                "success": False,
                "message": f"Unable to scrape reviews from this URL. Try using the Demo Data option to see the dashboard features, or ensure you're using a valid Amazon/Flipkart product URL.",
                "data": None
            }
        
        # Step 2: Analyze reviews
        self.analyses = analyze_reviews_batch(self.reviews)
        
        # Step 3: Generate insights
        self.insights = generate_insights(self.reviews, self.analyses)
        
        return {
            "success": True,
            "message": f"Successfully analyzed {len(self.reviews)} reviews",
            "data": {
                "reviews": [r.dict() for r in self.reviews],
                "analyses": [a.dict() for a in self.analyses],
                "insights": self.insights
            }
        }
    
    def get_insights(self) -> Dict:
        """Get the generated insights."""
        return self.insights
    
    def get_analyses(self) -> List[ReviewAnalysis]:
        """Get all review analyses."""
        return self.analyses
    
    def get_reviews(self) -> List[Review]:
        """Get all reviews."""
        return self.reviews