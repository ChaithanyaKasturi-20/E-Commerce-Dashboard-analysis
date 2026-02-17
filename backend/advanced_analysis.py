"""
Advanced NLP Analysis Engine with sophisticated sentiment and aspect detection
"""
from typing import List, Dict, Any, Tuple
from collections import Counter, defaultdict
import re
from textblob import TextBlob
import json

class AdvancedAnalysisEngine:
    """Enhanced NLP analysis with aspect-based sentiment, emotion detection, and topic modeling"""
    
    def __init__(self):
        # Define aspects/features commonly discussed in reviews
        self.aspects = {
            'quality': ['quality', 'build', 'material', 'durable', 'solid', 'robust', 'craftsmanship'],
            'performance': ['performance', 'speed', 'efficiency', 'works', 'function', 'operates', 'responsive'],
            'value': ['value', 'price', 'cost', 'expensive', 'cheap', 'worth', 'money', 'affordable'],
            'shipping': ['shipping', 'delivery', 'delivery time', 'fast', 'slow', 'packaged', 'packaging'],
            'design': ['design', 'looks', 'appearance', 'aesthetic', 'style', 'color', 'elegant', 'attractive'],
            'customer_service': ['service', 'support', 'customer service', 'responsive', 'helpful', 'rude', 'professional'],
            'reliability': ['reliable', 'consistent', 'stable', 'dependable', 'breakage', 'failure', 'issues'],
            'battery': ['battery', 'battery life', 'charging', 'power', 'endurance'],
            'screen': ['screen', 'display', 'resolution', 'brightness', 'pixels'],
            'packaging': ['package', 'packaging', 'box', 'unboxing', 'presentation']
        }
        
        # Emotion keywords
        self.emotions = {
            'happy': ['happy', 'satisfied', 'pleased', 'delighted', 'love', 'amazing', 'wonderful', 'excellent'],
            'disappointed': ['disappointed', 'disappointed', 'let down', 'underwhelmed', 'regret'],
            'frustrated': ['frustrated', 'annoyed', 'angry', 'upset', 'terrible', 'awful', 'horrible'],
            'neutral': ['okay', 'alright', 'average', 'decent', 'meh'],
            'surprised': ['surprised', 'shocked', 'unexpected', 'amazed', 'unexpected pleasure']
        }
    
    def analyze_reviews(self, reviews: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Comprehensive analysis of multiple reviews"""
        if not reviews:
            return self._empty_analysis()
        
        # Basic sentiment analysis
        sentiments = [self._analyze_sentiment(r['text']) for r in reviews]
        ratings = [r.get('rating', 3) for r in reviews]
        
        # Aspect-based analysis
        aspect_sentiments = self._analyze_aspects(reviews)
        
        # Emotion detection
        emotions = self._detect_emotions(reviews)
        
        # Key themes and topics
        key_aspects = self._extract_key_aspects(reviews)
        top_keywords = self._extract_keywords(reviews)
        
        # Calculate statistics
        avg_sentiment = sum(s['polarity'] for s in sentiments) / len(sentiments)
        sentiment_label = self._get_sentiment_label(avg_sentiment)
        
        # Sentiment distribution by rating
        positive = sum(1 for s in sentiments if s['polarity'] > 0.1)
        neutral = sum(1 for s in sentiments if -0.1 <= s['polarity'] <= 0.1)
        negative = sum(1 for s in sentiments if s['polarity'] < -0.1)
        
        # Generate summary
        summary = self._generate_summary(
            len(reviews), avg_sentiment, positive, neutral, negative, aspect_sentiments
        )
        
        # Generate recommendations
        recommendations = self._generate_recommendations(
            aspect_sentiments, negative, len(reviews)
        )
        
        return {
            'analysis_type': 'comprehensive',
            'sentiment_score': round(avg_sentiment, 3),
            'sentiment_label': sentiment_label,
            'review_count': len(reviews),
            'avg_rating': round(sum(ratings) / len(ratings), 2),
            'sentiment_distribution': {
                'positive': positive,
                'neutral': neutral,
                'negative': negative
            },
            'key_aspects': key_aspects,
            'top_keywords': top_keywords,
            'aspect_sentiments': aspect_sentiments,
            'emotion_analysis': emotions,
            'summary': summary,
            'recommendations': recommendations,
            'rating_sentiment_correlation': self._check_correlation(sentiments, ratings)
        }
    
    def _analyze_sentiment(self, text: str) -> Dict[str, float]:
        """Analyze sentiment of a single review"""
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        subjectivity = blob.sentiment.subjectivity
        return {
            'polarity': polarity,
            'subjectivity': subjectivity,
            'label': self._get_sentiment_label(polarity)
        }
    
    def _analyze_aspects(self, reviews: List[Dict[str, Any]]) -> Dict[str, Dict]:
        """Extract and analyze sentiment for each aspect"""
        aspect_data = defaultdict(lambda: {'mentions': 0, 'sentiments': []})
        
        for review in reviews:
            text = review['text'].lower()
            sentiment = self._analyze_sentiment(review['text'])['polarity']
            
            for aspect, keywords in self.aspects.items():
                for keyword in keywords:
                    if keyword in text:
                        aspect_data[aspect]['mentions'] += 1
                        aspect_data[aspect]['sentiments'].append(sentiment)
                        break  # Count each aspect only once per review
        
        # Calculate average sentiment per aspect
        result = {}
        for aspect, data in aspect_data.items():
            if data['sentiments']:
                avg_sentiment = sum(data['sentiments']) / len(data['sentiments'])
                result[aspect] = {
                    'mentions': data['mentions'],
                    'avg_sentiment': round(avg_sentiment, 3),
                    'sentiment_label': self._get_sentiment_label(avg_sentiment)
                }
        
        return result
    
    def _detect_emotions(self, reviews: List[Dict[str, Any]]) -> Dict[str, int]:
        """Detect emotions expressed in reviews"""
        emotion_counts = {emotion: 0 for emotion in self.emotions.keys()}
        
        for review in reviews:
            text = review['text'].lower()
            for emotion, keywords in self.emotions.items():
                for keyword in keywords:
                    if keyword in text:
                        emotion_counts[emotion] += 1
                        break
        
        # Return only emotions that were found
        return {k: v for k, v in emotion_counts.items() if v > 0}
    
    def _extract_key_aspects(self, reviews: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Extract the most discussed aspects"""
        aspect_mentions = defaultdict(int)
        
        for review in reviews:
            text = review['text'].lower()
            for aspect, keywords in self.aspects.items():
                for keyword in keywords:
                    if keyword in text:
                        aspect_mentions[aspect] += 1
                        break
        
        # Return top aspects
        top_aspects = sorted(aspect_mentions.items(), key=lambda x: x[1], reverse=True)[:5]
        return [{'aspect': aspect, 'mentions': count} for aspect, count in top_aspects]
    
    def _extract_keywords(self, reviews: List[Dict[str, Any]], top_n: int = 15) -> List[Dict[str, Any]]:
        """Extract most common keywords from reviews"""
        # Stop words to filter out
        stop_words = {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with',
            'is', 'are', 'was', 'were', 'be', 'been', 'this', 'that', 'these', 'those', 'i',
            'you', 'he', 'she', 'it', 'we', 'they', 'my', 'your', 'his', 'her', 'its', 'our',
            'product', 'review', 'bought', 'purchase', 'item', 'it', 'have', 'has'
        }
        
        words = []
        for review in reviews:
            # Extract words (basic tokenization)
            text = review['text'].lower()
            text = re.sub(r'[^a-z\s]', '', text)  # Remove special characters
            review_words = text.split()
            words.extend([w for w in review_words if w not in stop_words and len(w) > 2])
        
        # Count word frequency
        word_freq = Counter(words)
        top_keywords = word_freq.most_common(top_n)
        
        return [{'word': word, 'frequency': count} for word, count in top_keywords]
    
    def _get_sentiment_label(self, polarity: float) -> str:
        """Convert polarity score to label"""
        if polarity > 0.2:
            return 'positive'
        elif polarity < -0.2:
            return 'negative'
        else:
            return 'neutral'
    
    def _generate_summary(self, review_count: int, avg_sentiment: float, 
                         positive: int, neutral: int, negative: int, 
                         aspect_sentiments: Dict) -> str:
        """Generate human-readable summary"""
        sentiment_pct = {
            'positive': round(positive / review_count * 100, 1),
            'neutral': round(neutral / review_count * 100, 1),
            'negative': round(negative / review_count * 100, 1)
        }
        
        # Find best and worst aspects
        best_aspect = max(aspect_sentiments.items(), 
                         key=lambda x: x[1]['avg_sentiment'], default=(None, {}))
        worst_aspect = min(aspect_sentiments.items(), 
                          key=lambda x: x[1]['avg_sentiment'], default=(None, {}))
        
        summary = f"Based on {review_count} reviews, this product has an overall sentiment score of {avg_sentiment:.2f}. "
        summary += f"The sentiment distribution shows {sentiment_pct['positive']}% positive, "
        summary += f"{sentiment_pct['neutral']}% neutral, and {sentiment_pct['negative']}% negative reviews. "
        
        if best_aspect[0]:
            summary += f"Customers are most pleased with the {best_aspect[0].replace('_', ' ')} (score: {best_aspect[1]['avg_sentiment']:.2f}). "
        
        if worst_aspect[0]:
            summary += f"The main area for improvement is {worst_aspect[0].replace('_', ' ')} (score: {worst_aspect[1]['avg_sentiment']:.2f})."
        
        return summary
    
    def _generate_recommendations(self, aspect_sentiments: Dict, 
                                 negative_count: int, total_reviews: int) -> List[str]:
        """Generate actionable recommendations"""
        recommendations = []
        
        # Find aspects with low sentiment
        low_aspects = [(aspect, data['avg_sentiment']) for aspect, data in aspect_sentiments.items() 
                      if data['avg_sentiment'] < 0]
        low_aspects.sort(key=lambda x: x[1])
        
        for aspect, sentiment in low_aspects[:3]:
            aspect_name = aspect.replace('_', ' ')
            recommendations.append(f"Improve {aspect_name}: Reviews indicate concerns in this area (sentiment: {sentiment:.2f})")
        
        # General recommendations based on negative percentage
        negative_pct = (negative_count / total_reviews) * 100
        if negative_pct > 30:
            recommendations.append("Consider a significant product review - high percentage of negative feedback")
        elif negative_pct > 15:
            recommendations.append("Address common complaints mentioned in negative reviews")
        
        if not recommendations:
            recommendations.append("Overall positive reception - maintain product quality and customer service standards")
        
        return recommendations[:5]  # Top 5 recommendations
    
    def _check_correlation(self, sentiments: List[Dict], ratings: List[float]) -> Dict[str, Any]:
        """Check correlation between sentiment analysis and actual ratings"""
        if len(sentiments) < 2:
            return {'correlation': 0, 'match_percentage': 0}
        
        # Count matches
        matches = 0
        for sentiment, rating in zip(sentiments, ratings):
            sentiment_expected = (rating - 1) / 4  # Convert 1-5 rating to -0.25 to 1 scale
            if abs(sentiment['polarity'] - sentiment_expected) < 0.5:  # Tolerance
                matches += 1
        
        match_percentage = round((matches / len(sentiments)) * 100, 2)
        
        return {
            'correlation': round(match_percentage / 100, 3),
            'match_percentage': match_percentage,
            'note': 'Indicates how well sentiment analysis aligns with numerical ratings'
        }
    
    def _empty_analysis(self) -> Dict[str, Any]:
        """Return empty analysis structure"""
        return {
            'analysis_type': 'empty',
            'sentiment_score': 0,
            'sentiment_label': 'neutral',
            'review_count': 0,
            'sentiment_distribution': {'positive': 0, 'neutral': 0, 'negative': 0},
            'key_aspects': [],
            'top_keywords': [],
            'aspect_sentiments': {},
            'emotion_analysis': {},
            'summary': 'No reviews to analyze',
            'recommendations': [],
            'rating_sentiment_correlation': {'correlation': 0, 'match_percentage': 0}
        }
