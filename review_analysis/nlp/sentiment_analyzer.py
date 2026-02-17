import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../..'))

from textblob import TextBlob
from typing import Dict, List, Tuple
import re
from review_analysis.models.review_models import ReviewAnalysis, Review

# Aspect keywords mapping
ASPECT_KEYWORDS = {
    'quality': ['quality', 'durability', 'build', 'material', 'solid', 'strong'],
    'price': ['price', 'cost', 'expensive', 'affordable', 'worth', 'value'],
    'delivery': ['delivery', 'shipped', 'packaging', 'arrived', 'condition', 'box'],
    'performance': ['performance', 'speed', 'fast', 'slow', 'works', 'function'],
    'design': ['design', 'look', 'color', 'aesthetic', 'appearance', 'style'],
    'customer_support': ['support', 'service', 'help', 'customer', 'replacement']
}

def analyze_sentiment(text: str) -> Tuple[str, float]:
    """
    Analyze sentiment of review text using TextBlob.
    Returns: (sentiment_label, sentiment_score)
    """
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity  # Range: -1 to 1
    
    if polarity > 0.1:
        return "Positive", polarity
    elif polarity < -0.1:
        return "Negative", polarity
    else:
        return "Neutral", polarity

def extract_keywords(text: str, n_keywords: int = 5) -> List[str]:
    """
    Extract common keywords/phrases from review text.
    """
    # Convert to lowercase and split into words
    words = re.findall(r'\b[a-z]+\b', text.lower())
    
    # Remove common stop words
    stop_words = {'the', 'a', 'is', 'it', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with'}
    words = [w for w in words if w not in stop_words and len(w) > 3]
    
    # Count word frequency
    word_freq = {}
    for word in words:
        word_freq[word] = word_freq.get(word, 0) + 1
    
    # Return top N keywords
    sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
    return [word for word, freq in sorted_words[:n_keywords]]

def detect_aspects(text: str) -> Dict[str, str]:
    """
    Detect product aspects mentioned in review and their sentiment.
    """
    text_lower = text.lower()
    aspects_found = {}
    
    # Find which aspects are mentioned
    for aspect, keywords in ASPECT_KEYWORDS.items():
        for keyword in keywords:
            if keyword in text_lower:
                # Analyze sentiment around this aspect
                # Find sentences containing the keyword
                sentences = text.split('.')
                aspect_sentiment = "Neutral"
                
                for sentence in sentences:
                    if keyword in sentence.lower():
                        blob = TextBlob(sentence)
                        polarity = blob.sentiment.polarity
                        if polarity > 0.1:
                            aspect_sentiment = "Positive"
                        elif polarity < -0.1:
                            aspect_sentiment = "Negative"
                        break
                
                aspects_found[aspect] = aspect_sentiment
                break
    
    return aspects_found

def analyze_review(review: Review) -> ReviewAnalysis:
    """
    Perform complete analysis on a review.
    """
    sentiment, score = analyze_sentiment(review.text)
    keywords = extract_keywords(review.text)
    aspects = detect_aspects(review.text)
    
    return ReviewAnalysis(
        review=review,
        sentiment=sentiment,
        sentiment_score=score,
        keywords=keywords,
        aspects=aspects
    )

def analyze_reviews_batch(reviews: List[Review]) -> List[ReviewAnalysis]:
    """
    Analyze multiple reviews.
    """
    return [analyze_review(review) for review in reviews]

def generate_insights(reviews: List[Review], analyses: List[ReviewAnalysis]) -> Dict:
    """
    Generate comprehensive insights from reviews.
    """
    if not reviews:
        return {}
    
    # Calculate average rating
    avg_rating = sum(r.rating for r in reviews) / len(reviews) if reviews else 0
    
    # Sentiment distribution
    sentiment_dist = {
        "Positive": sum(1 for a in analyses if a.sentiment == "Positive"),
        "Neutral": sum(1 for a in analyses if a.sentiment == "Neutral"),
        "Negative": sum(1 for a in analyses if a.sentiment == "Negative")
    }
    
    # Rating distribution
    rating_dist = {
        "5": sum(1 for r in reviews if r.rating == 5),
        "4": sum(1 for r in reviews if r.rating == 4),
        "3": sum(1 for r in reviews if r.rating == 3),
        "2": sum(1 for r in reviews if r.rating == 2),
        "1": sum(1 for r in reviews if r.rating == 1),
    }
    
    # Collect all aspects and their sentiments
    all_aspects = {}
    for analysis in analyses:
        for aspect, sentiment in analysis.aspects.items():
            if aspect not in all_aspects:
                all_aspects[aspect] = {"Positive": 0, "Neutral": 0, "Negative": 0}
            all_aspects[aspect][sentiment] += 1
    
    # Find top positive and negative aspects
    top_positive = sorted(
        [(aspect, counts["Positive"]) for aspect, counts in all_aspects.items()],
        key=lambda x: x[1],
        reverse=True
    )[:3]
    
    top_negative = sorted(
        [(aspect, counts["Negative"]) for aspect, counts in all_aspects.items()],
        key=lambda x: x[1],
        reverse=True
    )[:3]
    
    # Collect all keywords with frequency
    keyword_freq = {}
    for analysis in analyses:
        for keyword in analysis.keywords:
            keyword_freq[keyword] = keyword_freq.get(keyword, 0) + 1
    
    # Generate recommendation based on sentiment
    sentiment_percentage = (sentiment_dist["Positive"] / len(analyses) * 100) if analyses else 0
    if sentiment_percentage >= 75:
        recommendation = "Highly Recommended ✓"
    elif sentiment_percentage >= 50:
        recommendation = "Good Product"
    else:
        recommendation = "Consider Reviews Carefully"
    
    return {
        "total_reviews": len(reviews),
        "average_rating": round(avg_rating, 2),
        "sentiment_distribution": sentiment_dist,
        "rating_distribution": rating_dist,
        "top_positive_aspects": top_positive,
        "top_negative_aspects": top_negative,
        "keywords": keyword_freq,
        "recommendation": recommendation,
        "overall_sentiment_percentage": round(sentiment_percentage, 2),
        "aspect_sentiments": all_aspects
    }