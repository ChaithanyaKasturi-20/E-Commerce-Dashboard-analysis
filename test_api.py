import requests
import json

# Test product analysis endpoint
payload = {
    'url': 'https://www.amazon.com/dp/B08N5WRWNW',
    'title': 'Test Product'
}

print('Analyzing product...')
response = requests.post('http://localhost:8000/api/products/analyze', json=payload)

if response.status_code == 200:
    result = response.json()
    print('✅ Analysis successful!')
    print(f'Message: {result.get("message")}')
    data = result.get('data', {})
    print(f'Product ID: {data.get("product_id")}')
    print(f'Reviews analyzed: {data.get("reviews")}')
    
    analysis = data.get('analysis', {})
    print(f'Sentiment Score: {analysis.get("sentiment_score", 0):.3f}')
    print(f'Average Rating: {analysis.get("avg_rating", 0):.2f}⭐')
    print(f'Sentiment Label: {analysis.get("sentiment_label", "unknown")}')
    print(f'Top Keywords: {[kw["word"] for kw in analysis.get("top_keywords", [])[:5]]}')
    
    print("\n📊 Full Analysis Result:")
    print(json.dumps(analysis, indent=2)[:500] + "...")
else:
    print(f'❌ Error: {response.status_code}')
    print(response.text)
