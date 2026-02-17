import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from typing import List, Dict
from review_analysis.models.review_models import Review, ReviewAnalysis
import pandas as pd

class FakeReviewDetector:
    """
    Detect potentially fake or suspicious reviews using heuristics.
    """
    
    @staticmethod
    def detect_suspicious_patterns(review: Review, all_reviews: List[Review]) -> Dict:
        """
        Check for suspicious patterns that might indicate fake reviews.
        """
        suspicion_score = 0
        red_flags = []
        
        # Check 1: Extremely short or long review
        text_length = len(review.text.split())
        if text_length < 5:
            suspicion_score += 10
            red_flags.append("Very short review")
        elif text_length > 500:
            suspicion_score += 5
            red_flags.append("Unusually long review")
        
        # Check 2: Extreme ratings (5 or 1 stars) without balanced feedback
        if review.rating in [1, 5]:
            extreme_count = sum(1 for r in all_reviews if r.rating in [1, 5])
            moderate_count = sum(1 for r in all_reviews if r.rating in [2, 3, 4])
            
            if moderate_count == 0 and extreme_count > 3:
                suspicion_score += 15
                red_flags.append("Extreme rating pattern in all reviews")
        
        # Check 3: All caps or unusual punctuation
        caps_ratio = sum(1 for c in review.text if c.isupper()) / max(len(review.text), 1)
        if caps_ratio > 0.5:
            suspicion_score += 10
            red_flags.append("Excessive use of capitals")
        
        # Check 4: Generic review text
        generic_phrases = ['must buy', 'best product', 'total waste', 'don\'t buy', 'fake product']
        if any(phrase in review.text.lower() for phrase in generic_phrases):
            suspicion_score += 8
            red_flags.append("Contains generic marketing language")
        
        # Check 5: Conflicting rating and text
        # (e.g., negative text with 5 stars)
        negative_words = ['bad', 'terrible', 'awful', 'waste', 'poor', 'worst']
        positive_words = ['amazing', 'excellent', 'perfect', 'best', 'great', 'love']
        
        negative_count = sum(1 for word in negative_words if word in review.text.lower())
        positive_count = sum(1 for word in positive_words if word in review.text.lower())
        
        if review.rating >= 4 and negative_count > positive_count:
            suspicion_score += 12
            red_flags.append("Conflict between rating and sentiment")
        elif review.rating <= 2 and positive_count > negative_count:
            suspicion_score += 12
            red_flags.append("Conflict between rating and sentiment")
        
        return {
            "suspicion_score": min(suspicion_score, 100),  # 0-100 scale
            "is_suspicious": suspicion_score > 30,
            "red_flags": red_flags
        }
    
    @staticmethod
    def detect_duplicate_reviews(reviews: List[Review], similarity_threshold: float = 0.9) -> Dict[int, List[int]]:
        """
        Detect duplicate or near-duplicate reviews.
        Returns: mapping of review indices that are duplicates
        """
        duplicates = {}
        
        for i in range(len(reviews)):
            if i in duplicates:
                continue
            
            similar_indices = [i]
            for j in range(i + 1, len(reviews)):
                if j in duplicates:
                    continue
                
                # Simple similarity check based on word overlap
                words_i = set(reviews[i].text.lower().split())
                words_j = set(reviews[j].text.lower().split())
                
                if words_i and words_j:
                    similarity = len(words_i & words_j) / len(words_i | words_j)
                    if similarity > similarity_threshold:
                        similar_indices.append(j)
            
            if len(similar_indices) > 1:
                duplicates[i] = similar_indices
        
        return duplicates

class ReviewComparison:
    """
    Compare reviews across multiple products or competitors.
    """
    
    @staticmethod
    def compare_products(product_analyses: Dict[str, Dict]) -> Dict:
        """
        Compare sentiment and ratings across multiple products.
        
        product_analyses format:
        {
            "Product A": {"reviews": [...], "analyses": [...], "insights": {...}},
            "Product B": {"reviews": [...], "analyses": [...], "insights": {...}},
            ...
        }
        """
        comparison = {}
        
        for product_name, data in product_analyses.items():
            insights = data.get("insights", {})
            comparison[product_name] = {
                "avg_rating": insights.get("average_rating", 0),
                "sentiment_percentage": insights.get("overall_sentiment_percentage", 0),
                "total_reviews": insights.get("total_reviews", 0),
                "recommendation": insights.get("recommendation", "N/A")
            }
        
        # Rank products
        ranked = sorted(
            comparison.items(),
            key=lambda x: (x[1]["sentiment_percentage"], x[1]["avg_rating"]),
            reverse=True
        )
        
        return {
            "comparison": comparison,
            "ranked_products": [prod[0] for prod in ranked],
            "best_product": ranked[0][0] if ranked else "N/A",
            "worst_product": ranked[-1][0] if ranked else "N/A"
        }

class PDFReportGenerator:
    """
    Generate PDF reports from review analysis.
    """
    
    @staticmethod
    def generate_summary_report(insights: Dict) -> str:
        """
        Generate a text-based summary report.
        """
        report = f"""
        ╔══════════════════════════════════════════════════════════════╗
        ║        PRODUCT REVIEW ANALYSIS REPORT                        ║
        ╚══════════════════════════════════════════════════════════════╝
        
        📊 OVERVIEW
        ────────────────────────────────────────────────────────────
        Total Reviews Analyzed:    {insights.get('total_reviews', 0)}
        Average Rating:            {insights.get('average_rating', 0):.2f}/5.0
        Overall Sentiment:         {insights.get('overall_sentiment_percentage', 0):.1f}% Positive
        Recommendation:            {insights.get('recommendation', 'N/A')}
        
        😊 SENTIMENT BREAKDOWN
        ────────────────────────────────────────────────────────────
        Positive Reviews:          {insights.get('sentiment_distribution', {}).get('Positive', 0)}
        Neutral Reviews:           {insights.get('sentiment_distribution', {}).get('Neutral', 0)}
        Negative Reviews:          {insights.get('sentiment_distribution', {}).get('Negative', 0)}
        
        ⭐ RATING DISTRIBUTION
        ────────────────────────────────────────────────────────────
        5-Star:                    {insights.get('rating_distribution', {}).get('5', 0)} reviews
        4-Star:                    {insights.get('rating_distribution', {}).get('4', 0)} reviews
        3-Star:                    {insights.get('rating_distribution', {}).get('3', 0)} reviews
        2-Star:                    {insights.get('rating_distribution', {}).get('2', 0)} reviews
        1-Star:                    {insights.get('rating_distribution', {}).get('1', 0)} reviews
        
        ✅ TOP POSITIVE ASPECTS
        ────────────────────────────────────────────────────────────
        """
        
        for aspect, count in insights.get('top_positive_aspects', []):
            report += f"\n        • {aspect.replace('_', ' ').title()}: {count} mentions"
        
        report += f"\n\n        ❌ TOP NEGATIVE ASPECTS\n        ────────────────────────────────────────────────────────────\n"
        
        for aspect, count in insights.get('top_negative_aspects', []):
            report += f"\n        • {aspect.replace('_', ' ').title()}: {count} mentions"
        
        report += f"\n\n        🔑 TOP KEYWORDS\n        ────────────────────────────────────────────────────────────\n"
        
        keywords = insights.get('keywords', {})
        top_keywords = sorted(keywords.items(), key=lambda x: x[1], reverse=True)[:10]
        
        for keyword, count in top_keywords:
            report += f"\n        • {keyword}: {count} mentions"
        
        report += f"\n\n        ════════════════════════════════════════════════════════════════\n"
        report += f"        Report Generated: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        report += f"        ════════════════════════════════════════════════════════════════\n"
        
        return report