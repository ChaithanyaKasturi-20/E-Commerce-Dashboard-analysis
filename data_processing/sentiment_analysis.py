import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from textblob import TextBlob
from database.connection import reviews_collection, save_data, data

def analyze_sentiment(review_text):
    blob = TextBlob(review_text)
    polarity = blob.sentiment.polarity
    if polarity > 0:
        return "Positive"
    elif polarity < 0:
        return "Negative"
    else:
        return "Neutral"

def update_review_sentiments():
    for i, review in enumerate(reviews_collection):
        if "sentiment" not in review:
            sentiment = analyze_sentiment(review["text"])
            review["sentiment"] = sentiment
            reviews_collection[i] = review
    from database.connection import save_data, data
    save_data(data)