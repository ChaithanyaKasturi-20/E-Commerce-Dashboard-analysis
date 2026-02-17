"""Non-interactive test runner for review analysis pipeline"""
from review_analysis.scrapers.review_scraper import get_reviews_from_url
from backend.advanced_analysis import AdvancedAnalysisEngine

TEST_URL = 'https://www.amazon.com/dp/B08N5WRWNW'

if __name__ == '__main__':
    print('Testing review fetch for:', TEST_URL)
    reviews = get_reviews_from_url(TEST_URL)
    print('Reviews fetched:', len(reviews))
    if not reviews:
        print('No reviews returned by scraper')
        exit(1)

    # Convert to dicts
    review_dicts = [
        {'text': r.text, 'rating': float(r.rating), 'date': getattr(r, 'date', None), 'verified': getattr(r, 'verified_purchase', False)}
        for r in reviews
    ]

    engine = AdvancedAnalysisEngine()
    analysis = engine.analyze_reviews(review_dicts)

    print('\nAnalysis summary:')
    summary = analysis.get('summary', {})
    # summary may be dict or string depending on implementation
    if isinstance(summary, dict):
        for k, v in summary.items():
            print(f'  {k}: {v}')
    else:
        print(' ', summary)

    print('\nSentiment score:', analysis.get('sentiment_score'))
    print('Average rating:', analysis.get('avg_rating'))
    print('Top keywords (sample):', analysis.get('top_keywords', [])[:10])
