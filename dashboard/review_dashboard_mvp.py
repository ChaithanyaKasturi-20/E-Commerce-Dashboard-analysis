import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

# Use existing scrapers and analysis engine
from review_analysis.scrapers.review_scraper import get_reviews_from_url
from backend.advanced_analysis import AdvancedAnalysisEngine

st.set_page_config(page_title="Review Insight MVP", layout="wide")

st.title("Review Insight MVP — Paste a product URL and click Analyze")

url = st.text_input("Product URL", "")
max_reviews = st.number_input("Max reviews to analyze (0 = all fallback)", min_value=0, value=0, step=10)
if st.button("Analyze Reviews") and url:
    with st.spinner("Fetching reviews and running analysis..."):
        try:
            reviews = get_reviews_from_url(url)
            # Convert Review objects to simple dicts
            review_dicts = [
                {
                    'text': r.text,
                    'rating': float(r.rating),
                    'reviewer_name': getattr(r, 'reviewer_name', None),
                    'verified_purchase': getattr(r, 'verified_purchase', False),
                    'helpful_votes': getattr(r, 'helpful_votes', 0),
                    'date': getattr(r, 'date', datetime.now()),
                    'website': getattr(r, 'website', '')
                }
                for r in reviews
            ]
            if max_reviews and len(review_dicts) > max_reviews:
                review_dicts = review_dicts[:int(max_reviews)]

            engine = AdvancedAnalysisEngine()
            analysis = engine.analyze_reviews(review_dicts)

            st.header("Summary")
            st.write(analysis.get('summary', {}))

            st.subheader('Key metrics')
            col1, col2, col3 = st.columns(3)
            col1.metric('Total reviews', analysis.get('review_count', len(review_dicts)))
            col2.metric('Average rating', f"{analysis.get('avg_rating', 0):.2f}")
            col3.metric('Sentiment score', f"{analysis.get('sentiment_score', 0):.3f}")

            st.subheader('Rating distribution')
            df = pd.DataFrame([{'rating': r['rating'], 'date': pd.to_datetime(r['date']), 'text': r['text'], 'verified': r['verified_purchase'], 'helpful_votes': r['helpful_votes']} for r in review_dicts])
            if not df.empty:
                rating_counts = df['rating'].value_counts().sort_index()
                fig = px.bar(x=rating_counts.index.astype(int), y=rating_counts.values, labels={'x': 'Stars', 'y': 'Count'})
                st.plotly_chart(fig, use_container_width=True)

                # Trend
                df_time = df.groupby(pd.Grouper(key='date', freq='D')).size().reset_index(name='count')
                fig2 = px.line(df_time, x='date', y='count', title='Reviews over time')
                st.plotly_chart(fig2, use_container_width=True)

            st.subheader('Top keywords')
            top_keywords = analysis.get('top_keywords', [])
            if isinstance(top_keywords, list) and top_keywords:
                kw_df = pd.DataFrame(top_keywords)
                st.dataframe(kw_df.sort_values('frequency', ascending=False).head(30))

            st.subheader('Aspect sentiments')
            asp = analysis.get('aspect_sentiments', {})
            if asp:
                asp_df = pd.DataFrame([{'aspect': k, 'score': v.get('sentiment_score', 0)} for k, v in asp.items()])
                st.dataframe(asp_df)

            st.subheader('Sample reviews')
            if not df.empty:
                st.dataframe(df[['date','rating','verified','helpful_votes','text']].sort_values('date', ascending=False).head(100))

        except Exception as e:
            st.error(f"Failed: {e}")
else:
    st.info('Enter a product URL and click Analyze')
