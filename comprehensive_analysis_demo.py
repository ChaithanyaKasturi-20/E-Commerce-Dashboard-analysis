"""
Comprehensive Analysis Demo - Analyze All Reviews
Demonstrates the full power of the E-Commerce Review Analysis Platform
"""
import requests
import json
from datetime import datetime
import sys

def simple_table(data, headers):
    """Simple table formatter without tabulate dependency"""
    col_widths = [max(len(str(h)), max(len(str(row[i])) for row in data)) for i, h in enumerate(headers)]
    
    # Header row
    header_row = " | ".join(h.ljust(col_widths[i]) for i, h in enumerate(headers))
    separator = "-+-".join("-" * col_widths[i] for i in range(len(headers)))
    
    result = [header_row, separator]
    
    # Data rows
    for row in data:
        row_text = " | ".join(str(cell).ljust(col_widths[i]) for i, cell in enumerate(row))
        result.append(row_text)
    
    return "\n".join(result)

class AnalysisDemoRunner:
    def __init__(self, api_url="http://localhost:8000"):
        self.api_url = api_url
        self.result = None
    
    def check_api(self):
        """Check if API is running"""
        try:
            response = requests.get(f"{self.api_url}/health", timeout=5)
            if response.status_code == 200:
                print("✅ API is healthy and running\n")
                return True
        except Exception as e:
            print(f"❌ API Error: {e}")
            print("Make sure to run: python -m uvicorn backend.api:app --port 8000\n")
            return False
    
    def analyze_product(self, url="https://www.amazon.com/dp/B08N5WRWNW", title="Test Product"):
        """Analyze a product from URL"""
        print("=" * 100)
        print("🔍 ANALYZING PRODUCT")
        print("=" * 100)
        print(f"\n📌 Product URL: {url}")
        print(f"📌 Product Title: {title}")
        print(f"📌 Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        
        payload = {'url': url, 'title': title}
        response = requests.post(f"{self.api_url}/api/products/analyze", json=payload)
        
        if response.status_code == 200:
            self.result = response.json().get('data', {})
            return True
        else:
            print(f"❌ Error: {response.status_code}")
            print(response.text)
            return False
    
    def display_overview(self):
        """Display overview metrics"""
        if not self.result or 'analysis' not in self.result:
            return
        
        analysis = self.result['analysis']
        
        print("\n" + "=" * 100)
        print("📊 OVERVIEW METRICS")
        print("=" * 100)
        
        overview_data = [
            ["Reviews Analyzed", analysis.get('review_count', 0)],
            ["Average Rating", f"{analysis.get('avg_rating', 0):.2f} ⭐"],
            ["Sentiment Score", f"{analysis.get('sentiment_score', 0):.3f}"],
            ["Sentiment Label", analysis.get('sentiment_label', 'unknown').upper()],
            ["Analysis Type", analysis.get('analysis_type', 'N/A')]
        ]
        
        print(simple_table(overview_data, ["Metric", "Value"]))
    
    def display_sentiment_distribution(self):
        """Display sentiment distribution"""
        if not self.result or 'analysis' not in self.result:
            return
        
        analysis = self.result['analysis']
        dist = analysis.get('sentiment_distribution', {})
        
        print("\n" + "=" * 100)
        print("📈 SENTIMENT DISTRIBUTION")
        print("=" * 100)
        
        total = dist.get('positive', 0) + dist.get('neutral', 0) + dist.get('negative', 0)
        
        dist_data = [
            ["Positive Reviews", f"{dist.get('positive', 0)} ({(dist.get('positive', 0)/total)*100:.1f}%)"],
            ["Neutral Reviews", f"{dist.get('neutral', 0)} ({(dist.get('neutral', 0)/total)*100:.1f}%)"],
            ["Negative Reviews", f"{dist.get('negative', 0)} ({(dist.get('negative', 0)/total)*100:.1f}%)"]
        ]
        
        print(simple_table(dist_data, ["Category", "Count"]))
        
        # Visual representation
        print("\n📊 Visual Distribution:")
        bar_length = 50
        pos_bar = "█" * int((dist.get('positive', 0)/total) * bar_length)
        neu_bar = "█" * int((dist.get('neutral', 0)/total) * bar_length)
        neg_bar = "█" * int((dist.get('negative', 0)/total) * bar_length)
        
        print(f"Positive: {pos_bar}")
        print(f"Neutral:  {neu_bar}")
        print(f"Negative: {neg_bar}")
    
    def display_key_aspects(self):
        """Display key aspects"""
        if not self.result or 'analysis' not in self.result:
            return
        
        analysis = self.result['analysis']
        aspects = analysis.get('key_aspects', [])
        
        if not aspects:
            return
        
        print("\n" + "=" * 100)
        print("🎯 KEY ASPECTS DISCUSSED")
        print("=" * 100)
        
        aspects_data = [
            [aspect.get('aspect', 'Unknown').replace('_', ' ').title(), aspect.get('mentions', 0)]
            for aspect in aspects
        ]
        
        print(simple_table(aspects_data, ["Aspect", "Mentions"]))
    
    def display_aspect_sentiments(self):
        """Display sentiment by aspect"""
        if not self.result or 'analysis' not in self.result:
            return
        
        analysis = self.result['analysis']
        aspect_sentiments = analysis.get('aspect_sentiments', {})
        
        if not aspect_sentiments:
            return
        
        print("\n" + "=" * 100)
        print("💭 SENTIMENT BY ASPECT")
        print("=" * 100)
        
        aspect_data = []
        for aspect, data in sorted(aspect_sentiments.items(), 
                                   key=lambda x: x[1].get('avg_sentiment', 0), 
                                   reverse=True):
            aspect_data.append([
                aspect.replace('_', ' ').title(),
                data.get('mentions', 0),
                f"{data.get('avg_sentiment', 0):.3f}",
                data.get('sentiment_label', 'N/A').upper()
            ])
        
        print(simple_table(aspect_data, ["Aspect", "Mentions", "Sentiment", "Label"]))
    
    def display_emotions(self):
        """Display emotion analysis"""
        if not self.result or 'analysis' not in self.result:
            return
        
        analysis = self.result['analysis']
        emotions = analysis.get('emotion_analysis', {})
        
        if not emotions:
            return
        
        print("\n" + "=" * 100)
        print("😊 EMOTION ANALYSIS")
        print("=" * 100)
        
        emotion_data = [
            [emotion.title(), count]
            for emotion, count in sorted(emotions.items(), key=lambda x: x[1], reverse=True)
        ]
        
        print(simple_table(emotion_data, ["Emotion", "Occurrences"]))
    
    def display_keywords(self):
        """Display top keywords"""
        if not self.result or 'analysis' not in self.result:
            return
        
        analysis = self.result['analysis']
        keywords = analysis.get('top_keywords', [])
        
        if not keywords:
            return
        
        print("\n" + "=" * 100)
        print("🔑 TOP KEYWORDS")
        print("=" * 100)
        
        keywords_data = [
            [kw.get('word', 'N/A'), kw.get('frequency', 0)]
            for kw in keywords[:20]
        ]
        
        print(simple_table(keywords_data, ["Keyword", "Frequency"]))
        
        # Word cloud text
        print("\n☁️  Word Cloud (top 15):")
        word_cloud = " ".join([f"{kw.get('word', 'N/A')}({kw.get('frequency', 0)})" 
                              for kw in keywords[:15]])
        print(word_cloud)
    
    def display_recommendations(self):
        """Display recommendations"""
        if not self.result or 'analysis' not in self.result:
            return
        
        analysis = self.result['analysis']
        recommendations = analysis.get('recommendations', [])
        
        if not recommendations:
            return
        
        print("\n" + "=" * 100)
        print("💡 ACTIONABLE RECOMMENDATIONS")
        print("=" * 100)
        
        for idx, rec in enumerate(recommendations, 1):
            print(f"\n{idx}. {rec}")
    
    def display_summary(self):
        """Display AI-generated summary"""
        if not self.result or 'analysis' not in self.result:
            return
        
        analysis = self.result['analysis']
        summary = analysis.get('summary', '')
        
        if not summary:
            return
        
        print("\n" + "=" * 100)
        print("📝 ANALYSIS SUMMARY")
        print("=" * 100)
        print(f"\n{summary}")
    
    def display_correlation(self):
        """Display sentiment-rating correlation"""
        if not self.result or 'analysis' not in self.result:
            return
        
        analysis = self.result['analysis']
        correlation = analysis.get('rating_sentiment_correlation', {})
        
        print("\n" + "=" * 100)
        print("✔️  ANALYSIS RELIABILITY")
        print("=" * 100)
        
        corr_data = [
            ["Sentiment-Rating Correlation", f"{correlation.get('match_percentage', 0):.1f}%"],
            ["Correlation Score", f"{correlation.get('correlation', 0):.3f}"],
            ["Note", correlation.get('note', 'N/A')]
        ]
        
        print(simple_table(corr_data, ["Metric", "Value"]))
    
    def display_database_info(self):
        """Display database information"""
        try:
            response = requests.get(f"{self.api_url}/api/stats/overview")
            if response.status_code == 200:
                stats = response.json()
                
                print("\n" + "=" * 100)
                print("💾 DATABASE STATISTICS")
                print("=" * 100)
                
                stats_data = [
                    ["Products Analyzed", stats.get('products_analyzed', 0)],
                    ["Total Reviews Stored", stats.get('total_reviews', 0)],
                    ["Analyses Performed", stats.get('analyses_performed', 0)],
                    ["Average Sentiment", f"{stats.get('average_sentiment', 0):.3f}"]
                ]
                
                print(simple_table(stats_data, ["Metric", "Value"]))
        except Exception as e:
            print(f"Could not fetch database stats: {e}")
    
    def run_full_analysis(self):
        """Run complete analysis and display all results"""
        if not self.check_api():
            return False
        
        if not self.analyze_product():
            return False
        
        # Display all analysis sections
        self.display_overview()
        self.display_sentiment_distribution()
        self.display_key_aspects()
        self.display_aspect_sentiments()
        self.display_emotions()
        self.display_keywords()
        self.display_summary()
        self.display_recommendations()
        self.display_correlation()
        self.display_database_info()
        
        print("\n" + "=" * 100)
        print("✅ ANALYSIS COMPLETE")
        print("=" * 100)
        print("\n📱 Frontend: http://localhost:8080")
        print("📚 API Docs: http://localhost:8000/docs")
        print("🔍 Try analyzing different products!\n")
        
        return True

def main():
    """Main execution"""
    print("\n" + "🎯" * 50)
    print("E-COMMERCE REVIEW ANALYSIS - COMPREHENSIVE DEMO")
    print("🎯" * 50)
    
    demo = AnalysisDemoRunner()
    demo.run_full_analysis()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n🛑 Analysis interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
