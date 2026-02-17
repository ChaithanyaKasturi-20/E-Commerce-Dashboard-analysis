"""
FastAPI backend for E-Commerce Review Analysis Platform
"""
from fastapi import FastAPI, HTTPException, BackgroundTasks, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime
import sys
import os
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from backend.database import ReviewDatabase
from backend.advanced_analysis import AdvancedAnalysisEngine
from review_analysis.scrapers.review_scraper import get_reviews_from_url

# Initialize FastAPI app
app = FastAPI(
    title="E-Commerce Review Analysis API",
    description="Advanced platform for analyzing e-commerce product reviews",
    version="2.0.0"
)

# Add CORS middleware for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize database and analysis engine
db = ReviewDatabase()
analysis_engine = AdvancedAnalysisEngine()

# ==================== Pydantic Models ====================

class ReviewInput(BaseModel):
    text: str
    rating: float = Field(..., ge=1, le=5)
    reviewer_name: Optional[str] = None
    verified_purchase: Optional[bool] = None
    helpful_votes: Optional[int] = 0
    website: Optional[str] = None

class ProductRequest(BaseModel):
    url: str
    title: Optional[str] = None

class AnalysisResponse(BaseModel):
    success: bool
    message: str
    data: Optional[Dict[str, Any]] = None
    timestamp: datetime = Field(default_factory=datetime.now)

class ComparisonRequest(BaseModel):
    urls: List[str] = Field(..., min_items=2, max_items=5)
    include_trends: bool = False

# ==================== Health Check ====================

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "version": "2.0.0"
    }

# ==================== Product Endpoints ====================

@app.post("/api/products/analyze", response_model=AnalysisResponse)
async def analyze_product(request: ProductRequest, background_tasks: BackgroundTasks):
    """
    Analyze reviews for a product from the provided URL
    """
    try:
        # Extract title from URL if not provided
        title = request.title or request.url.split('/')[-1]
        
        # Get product platform
        url_lower = request.url.lower()
        if 'amazon' in url_lower:
            platform = 'Amazon'
        elif 'flipkart' in url_lower:
            platform = 'Flipkart'
        else:
            platform = 'Unknown'
        
        # Add product to database
        product_id = db.add_product(request.url, title, platform)
        
        # Scrape reviews
        reviews = get_reviews_from_url(request.url)
        
        if not reviews:
            raise HTTPException(status_code=400, detail="No reviews found for this product")
        
        # Store reviews in database
        db.add_reviews(product_id, [
            {
                'text': r.text,
                'rating': r.rating,
                'reviewer_name': r.reviewer_name,
                'verified_purchase': r.verified_purchase,
                'helpful_votes': r.helpful_votes,
                'website': r.website,
                'date': r.date
            } for r in reviews
        ])
        
        # Perform analysis
        analysis_result = analysis_engine.analyze_reviews([
            {
                'text': r.text,
                'rating': r.rating,
                'reviewer_name': r.reviewer_name,
                'verified_purchase': r.verified_purchase,
                'helpful_votes': r.helpful_votes
            } for r in reviews
        ])
        
        # Save analysis to database
        db.save_analysis(product_id, analysis_result)
        
        # Save sentiment trends in background
        background_tasks.add_task(
            db.save_trend,
            product_id,
            {
                'avg_sentiment': analysis_result['sentiment_score'],
                'review_count': len(reviews),
                'positive_count': analysis_result['sentiment_distribution']['positive'],
                'neutral_count': analysis_result['sentiment_distribution']['neutral'],
                'negative_count': analysis_result['sentiment_distribution']['negative']
            }
        )
        
        return AnalysisResponse(
            success=True,
            message=f"Successfully analyzed {len(reviews)} reviews",
            data={
                'product_id': product_id,
                'product_url': request.url,
                'platform': platform,
                'reviews': len(reviews),
                'analysis': analysis_result
            }
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")

@app.get("/api/products/{product_id}")
async def get_product(product_id: int):
    """Get product details and latest analysis"""
    try:
        product = db.get_product(product_id)
        if not product:
            raise HTTPException(status_code=404, detail="Product not found")
        
        reviews = db.get_product_reviews(product_id)
        analysis = db.get_product_analysis(product_id)
        trends = db.get_trends(product_id, limit=30)
        
        return {
            'product': dict(product),
            'reviews_count': len(reviews),
            'analysis': analysis,
            'trends': trends
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/products/{product_id}/reviews")
async def get_reviews(
    product_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=500),
    sort_by: str = Query("date", regex="^(date|rating|helpful)$")
):
    """Get paginated reviews for a product"""
    try:
        reviews = db.get_product_reviews(product_id)
        
        # Sort reviews
        if sort_by == "rating":
            reviews = sorted(reviews, key=lambda x: x['rating'], reverse=True)
        elif sort_by == "helpful":
            reviews = sorted(reviews, key=lambda x: x['helpful_votes'], reverse=True)
        
        # Paginate
        total = len(reviews)
        reviews_page = reviews[skip:skip + limit]
        
        return {
            'total': total,
            'skip': skip,
            'limit': limit,
            'reviews': reviews_page
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/products/{product_id}/trends")
async def get_product_trends(product_id: int, days: int = Query(30, ge=1, le=365)):
    """Get sentiment trends over time"""
    try:
        trends = db.get_trends(product_id, limit=days)
        return {
            'product_id': product_id,
            'trend_count': len(trends),
            'trends': trends
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ==================== Comparison Endpoints ====================

@app.post("/api/products/compare")
async def compare_products(request: ComparisonRequest):
    """
    Compare multiple products side-by-side
    """
    try:
        if len(request.urls) < 2:
            raise HTTPException(status_code=400, detail="Provide at least 2 product URLs")
        
        comparison_data = []
        
        for url in request.urls:
            # Analyze each product
            product_request = ProductRequest(url=url)
            
            # Get reviews
            reviews = get_reviews_from_url(url)
            if not reviews:
                comparison_data.append({'url': url, 'error': 'No reviews found'})
                continue
            
            # Analyze
            analysis = analysis_engine.analyze_reviews([
                {
                    'text': r.text,
                    'rating': r.rating,
                    'reviewer_name': r.reviewer_name,
                    'verified_purchase': r.verified_purchase,
                    'helpful_votes': r.helpful_votes
                } for r in reviews
            ])
            
            comparison_data.append({
                'url': url,
                'reviews_count': len(reviews),
                'sentiment_score': analysis['sentiment_score'],
                'sentiment_label': analysis['sentiment_label'],
                'avg_rating': analysis['avg_rating'],
                'top_keywords': analysis['top_keywords'][:5],
                'key_aspects': analysis['key_aspects']
            })
        
        return {
            'success': True,
            'comparison': comparison_data,
            'timestamp': datetime.now().isoformat()
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ==================== Analysis Endpoints ====================

@app.post("/api/analyze/custom")
async def custom_analysis(reviews: List[ReviewInput]):
    """
    Perform analysis on custom reviews provided directly
    """
    try:
        if not reviews:
            raise HTTPException(status_code=400, detail="Provide at least one review")
        
        review_dicts = [
            {
                'text': r.text,
                'rating': r.rating,
                'reviewer_name': r.reviewer_name or 'Anonymous',
                'verified_purchase': r.verified_purchase or False,
                'helpful_votes': r.helpful_votes or 0
            } for r in reviews
        ]
        
        analysis = analysis_engine.analyze_reviews(review_dicts)
        
        return AnalysisResponse(
            success=True,
            message=f"Successfully analyzed {len(reviews)} reviews",
            data={
                'reviews_count': len(reviews),
                'analysis': analysis
            }
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ==================== Statistics Endpoints ====================

@app.get("/api/stats/overview")
async def get_statistics():
    """Get overall platform statistics"""
    try:
        conn = db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM products")
        product_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM reviews")
        review_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM analyses")
        analysis_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT AVG(sentiment_score) FROM analyses")
        avg_sentiment = cursor.fetchone()[0] or 0
        
        conn.close()
        
        return {
            'products_analyzed': product_count,
            'total_reviews': review_count,
            'analyses_performed': analysis_count,
            'average_sentiment': round(avg_sentiment, 3),
            'timestamp': datetime.now().isoformat()
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ==================== Error Handlers ====================

@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    return {
        'success': False,
        'message': exc.detail,
        'status_code': exc.status_code,
        'timestamp': datetime.now().isoformat()
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
