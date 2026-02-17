"""
Report generation module for creating comprehensive analysis reports
"""
from datetime import datetime
from typing import Dict, List, Any
import json
from pathlib import Path

class ReportGenerator:
    """Generate comprehensive analysis reports in multiple formats"""
    
    def __init__(self, output_dir: str = "reports"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
    
    def generate_text_report(self, product_data: Dict[str, Any], analysis_result: Dict[str, Any]) -> str:
        """Generate a comprehensive text report"""
        report = []
        report.append("=" * 80)
        report.append("E-COMMERCE REVIEW ANALYSIS REPORT")
        report.append("=" * 80)
        report.append(f"\nGenerated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append(f"Product URL: {product_data.get('url', 'N/A')}")
        report.append(f"Platform: {product_data.get('platform', 'N/A')}")
        
        # Executive Summary
        report.append("\n" + "-" * 80)
        report.append("EXECUTIVE SUMMARY")
        report.append("-" * 80)
        report.append(f"\n{analysis_result.get('summary', 'N/A')}")
        
        # Key Metrics
        report.append("\n" + "-" * 80)
        report.append("KEY METRICS")
        report.append("-" * 80)
        report.append(f"\nTotal Reviews Analyzed: {analysis_result.get('review_count', 0)}")
        report.append(f"Average Rating: {analysis_result.get('avg_rating', 0):.2f} ⭐")
        report.append(f"Sentiment Score: {analysis_result.get('sentiment_score', 0):.3f}")
        report.append(f"Sentiment Label: {analysis_result.get('sentiment_label', 'N/A').upper()}")
        
        # Sentiment Distribution
        report.append("\n" + "-" * 80)
        report.append("SENTIMENT DISTRIBUTION")
        report.append("-" * 80)
        dist = analysis_result.get('sentiment_distribution', {})
        total = dist.get('positive', 0) + dist.get('neutral', 0) + dist.get('negative', 0)
        if total > 0:
            positive_pct = (dist.get('positive', 0) / total) * 100
            neutral_pct = (dist.get('neutral', 0) / total) * 100
            negative_pct = (dist.get('negative', 0) / total) * 100
            
            report.append(f"\nPositive: {dist.get('positive', 0)} ({positive_pct:.1f}%)")
            report.append(f"Neutral:  {dist.get('neutral', 0)} ({neutral_pct:.1f}%)")
            report.append(f"Negative: {dist.get('negative', 0)} ({negative_pct:.1f}%)")
        
        # Key Aspects
        report.append("\n" + "-" * 80)
        report.append("KEY ASPECTS DISCUSSED")
        report.append("-" * 80)
        aspects = analysis_result.get('key_aspects', [])
        if aspects:
            for aspect in aspects:
                report.append(f"\n• {aspect.get('aspect', 'Unknown').replace('_', ' ').title()}")
                report.append(f"  Mentions: {aspect.get('mentions', 0)}")
        else:
            report.append("\nNo specific aspects identified")
        
        # Aspect Sentiments
        report.append("\n" + "-" * 80)
        report.append("SENTIMENT BY ASPECT")
        report.append("-" * 80)
        aspect_sentiments = analysis_result.get('aspect_sentiments', {})
        if aspect_sentiments:
            for aspect, data in aspect_sentiments.items():
                report.append(f"\n{aspect.replace('_', ' ').title()}")
                report.append(f"  Mentions: {data.get('mentions', 0)}")
                report.append(f"  Sentiment: {data.get('avg_sentiment', 0):.3f} ({data.get('sentiment_label', 'N/A')})")
        else:
            report.append("\nNo aspect-specific sentiment data available")
        
        # Top Keywords
        report.append("\n" + "-" * 80)
        report.append("TOP KEYWORDS")
        report.append("-" * 80)
        keywords = analysis_result.get('top_keywords', [])
        if keywords:
            report.append("")
            keyword_list = ", ".join([f"{kw.get('word', 'N/A')} ({kw.get('frequency', 0)})" 
                                     for kw in keywords[:15]])
            report.append(keyword_list)
        
        # Emotion Analysis
        report.append("\n" + "-" * 80)
        report.append("EMOTION ANALYSIS")
        report.append("-" * 80)
        emotions = analysis_result.get('emotion_analysis', {})
        if emotions:
            for emotion, count in emotions.items():
                report.append(f"\n{emotion.title()}: {count} mentions")
        else:
            report.append("\nNo specific emotions detected")
        
        # Recommendations
        report.append("\n" + "-" * 80)
        report.append("RECOMMENDATIONS")
        report.append("-" * 80)
        recommendations = analysis_result.get('recommendations', [])
        if recommendations:
            for idx, rec in enumerate(recommendations, 1):
                report.append(f"\n{idx}. {rec}")
        else:
            report.append("\nNo specific recommendations at this time")
        
        # Additional Analysis
        correlation = analysis_result.get('rating_sentiment_correlation', {})
        report.append("\n" + "-" * 80)
        report.append("ANALYSIS RELIABILITY")
        report.append("-" * 80)
        report.append(f"\nSentiment-Rating Correlation: {correlation.get('match_percentage', 0):.1f}%")
        report.append(f"Note: {correlation.get('note', 'N/A')}")
        
        # Footer
        report.append("\n" + "=" * 80)
        report.append("END OF REPORT")
        report.append("=" * 80)
        
        return "\n".join(report)
    
    def generate_json_report(self, product_data: Dict[str, Any], analysis_result: Dict[str, Any]) -> Dict:
        """Generate a comprehensive JSON report"""
        return {
            "report_metadata": {
                "generated_at": datetime.now().isoformat(),
                "version": "2.0.0",
                "report_type": "comprehensive_analysis"
            },
            "product_information": {
                "url": product_data.get('url', 'N/A'),
                "title": product_data.get('title', 'N/A'),
                "platform": product_data.get('platform', 'N/A')
            },
            "analysis_results": analysis_result,
            "insights": {
                "summary": analysis_result.get('summary', 'N/A'),
                "recommendations": analysis_result.get('recommendations', []),
                "key_strengths": self._extract_strengths(analysis_result),
                "key_weaknesses": self._extract_weaknesses(analysis_result)
            }
        }
    
    def generate_csv_data(self, reviews: List[Dict[str, Any]]) -> str:
        """Generate CSV format for reviews"""
        if not reviews:
            return ""
        
        lines = []
        # Header
        headers = ["Review Text", "Rating", "Reviewer", "Verified Purchase", "Helpful Votes", "Review Date"]
        lines.append(",".join(headers))
        
        # Data rows
        for review in reviews:
            row = [
                f'"{review.get("review_text", "").replace(chr(34), chr(34)*2)}"',  # Escape quotes
                str(review.get("rating", "")),
                f'"{review.get("reviewer_name", "Unknown")}"',
                str(review.get("verified_purchase", False)),
                str(review.get("helpful_votes", 0)),
                str(review.get("review_date", ""))
            ]
            lines.append(",".join(row))
        
        return "\n".join(lines)
    
    def save_report(self, filename: str, content: str, format: str = ".txt") -> Path:
        """Save report to file"""
        filepath = self.output_dir / f"{filename}{format}"
        filepath.write_text(content, encoding='utf-8')
        return filepath
    
    def save_json_report(self, filename: str, data: Dict) -> Path:
        """Save JSON report to file"""
        filepath = self.output_dir / f"{filename}.json"
        filepath.write_text(json.dumps(data, indent=2), encoding='utf-8')
        return filepath
    
    def _extract_strengths(self, analysis_result: Dict) -> List[str]:
        """Extract strengths from analysis"""
        strengths = []
        
        # Check overall sentiment
        sentiment_score = analysis_result.get('sentiment_score', 0)
        if sentiment_score > 0.2:
            strengths.append(f"Overall positive sentiment ({sentiment_score:.1%})")
        
        # Check aspect sentiments
        aspect_sentiments = analysis_result.get('aspect_sentiments', {})
        positive_aspects = [
            aspect.replace('_', ' ').title() 
            for aspect, data in aspect_sentiments.items() 
            if data.get('avg_sentiment', 0) > 0.2
        ]
        if positive_aspects:
            strengths.append(f"Customers praise: {', '.join(positive_aspects)}")
        
        # Check sentiment distribution
        dist = analysis_result.get('sentiment_distribution', {})
        if dist.get('positive', 0) > dist.get('negative', 0):
            strengths.append("More positive than negative reviews")
        
        return strengths if strengths else ["Product has some positive reception"]
    
    def _extract_weaknesses(self, analysis_result: Dict) -> List[str]:
        """Extract weaknesses from analysis"""
        weaknesses = []
        
        # Check overall sentiment
        sentiment_score = analysis_result.get('sentiment_score', 0)
        if sentiment_score < -0.2:
            weaknesses.append(f"Overall negative sentiment ({sentiment_score:.1%})")
        
        # Check aspect sentiments
        aspect_sentiments = analysis_result.get('aspect_sentiments', {})
        negative_aspects = [
            aspect.replace('_', ' ').title() 
            for aspect, data in aspect_sentiments.items() 
            if data.get('avg_sentiment', 0) < -0.2
        ]
        if negative_aspects:
            weaknesses.append(f"Customer concerns: {', '.join(negative_aspects)}")
        
        # Check sentiment distribution
        dist = analysis_result.get('sentiment_distribution', {})
        if dist.get('negative', 0) > dist.get('positive', 0):
            weaknesses.append("More negative than positive reviews")
        
        # Check for low ratings
        avg_rating = analysis_result.get('avg_rating', 0)
        if avg_rating < 3:
            weaknesses.append(f"Low average rating ({avg_rating:.1f}/5)")
        
        return weaknesses if weaknesses else ["Limited negative feedback"]


# Example usage
if __name__ == "__main__":
    generator = ReportGenerator("reports")
    
    # Sample data
    product = {
        "url": "https://amazon.com/dp/sample",
        "title": "Sample Product",
        "platform": "Amazon"
    }
    
    analysis = {
        "sentiment_score": 0.65,
        "sentiment_label": "positive",
        "review_count": 100,
        "avg_rating": 4.2,
        "summary": "This is a sample summary",
        "recommendations": ["Improve shipping time"],
        "key_aspects": [{"aspect": "quality", "mentions": 50}],
        "top_keywords": [{"word": "good", "frequency": 25}],
        "emotion_analysis": {"happy": 50, "neutral": 30},
        "aspect_sentiments": {},
        "sentiment_distribution": {"positive": 70, "neutral": 20, "negative": 10},
        "rating_sentiment_correlation": {"match_percentage": 85}
    }
    
    # Generate reports
    text_report = generator.generate_text_report(product, analysis)
    json_report = generator.generate_json_report(product, analysis)
    
    print(text_report)
    print("\n\nJSON Report:", json.dumps(json_report, indent=2)[:500])
