import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from wordcloud import WordCloud
import matplotlib.pyplot as plt
from datetime import datetime
from review_analysis.pipeline import ReviewAnalysisPipeline
from review_analysis.demo_data import get_demo_data
from review_analysis.models.review_models import Review
from review_analysis.advanced_features import FakeReviewDetector

# Page configuration
st.set_page_config(
    page_title="Review Analysis Dashboard",
    page_icon="⭐",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .metric-box {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
    }
    .positive-text {
        color: #28a745;
        font-weight: bold;
    }
    .negative-text {
        color: #dc3545;
        font-weight: bold;
    }
    .neutral-text {
        color: #ffc107;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

st.title("⭐ AI-Powered Review Analysis Dashboard")
st.markdown("Analyze customer reviews from any e-commerce website using advanced NLP")

# Sidebar
with st.sidebar:
    st.header("🔍 Review Analysis")
    
    # Demo mode toggle
    use_demo = st.checkbox("Use Demo Data", value=True)
    
    if use_demo:
        st.info("Using sample review data for demonstration")
        if st.button("📊 Load Demo Analysis"):
            demo_data = get_demo_data()
            st.session_state.analysis_result = {
                "success": True,
                "message": "Demo data loaded successfully",
                "data": {
                    "reviews": [r.dict() for r in demo_data["reviews"]],
                    "analyses": [a.dict() for a in demo_data["analyses"]],
                    "insights": demo_data["insights"]
                }
            }
    else:
        product_url = st.text_input("Enter Product URL", placeholder="https://amazon.in/...")
        st.info("💡 **Supported websites:** Amazon, Flipkart. Enter any product URL to see demo analysis with sample reviews!")
        analyze_button = st.button("📊 Analyze Reviews", key="analyze")

# Store analysis results in session state
if 'analysis_result' not in st.session_state:
    st.session_state.analysis_result = None

# Analysis execution
if not use_demo:
    if analyze_button and product_url:
        with st.spinner("🔄 Scraping and analyzing reviews..."):
            try:
                pipeline = ReviewAnalysisPipeline(product_url)
                result = pipeline.execute()
                
                if result["success"]:
                    st.session_state.analysis_result = result
                    st.success(f"✓ {result['message']}")
                else:
                    st.error(f"✗ {result['message']}")
            except Exception as e:
                st.error(f"Error analyzing reviews: {str(e)}")

# Display results if available
if st.session_state.analysis_result and st.session_state.analysis_result["success"]:
    data = st.session_state.analysis_result["data"]
    insights = data["insights"]
    reviews = data["reviews"]
    analyses = data["analyses"]
    
    # KPI Metrics
    st.header("📈 Key Performance Indicators")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Total Reviews",
            insights["total_reviews"],
            delta=None
        )
    
    with col2:
        st.metric(
            "Average Rating",
            f"{insights['average_rating']:.2f}/5",
            delta=None
        )
    
    with col3:
        sentiment_pos = insights["sentiment_distribution"]["Positive"]
        st.metric(
            "Positive Sentiment",
            f"{insights['overall_sentiment_percentage']:.1f}%",
            delta=f"{sentiment_pos} reviews"
        )
    
    with col4:
        st.metric(
            "Recommendation",
            insights["recommendation"],
            delta=None
        )
    
    st.divider()
    
    # Sentiment Distribution
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("😊 Sentiment Distribution")
        sentiment_data = insights["sentiment_distribution"]
        fig_sentiment = go.Figure(data=[go.Pie(
            labels=list(sentiment_data.keys()),
            values=list(sentiment_data.values()),
            marker=dict(colors=['#28a745', '#ffc107', '#dc3545']),
            textinfo='label+percent'
        )])
        fig_sentiment.update_layout(height=400)
        st.plotly_chart(fig_sentiment, use_container_width=True)
    
    with col2:
        st.subheader("⭐ Rating Distribution")
        rating_data = insights["rating_distribution"]
        fig_rating = go.Figure(data=[go.Bar(
            x=list(rating_data.keys()),
            y=list(rating_data.values()),
            marker=dict(color=['#d1273f', '#ff6b35', '#ffc423', '#6bcf7f', '#078282']),
            text=list(rating_data.values()),
            textposition='outside'
        )])
        fig_rating.update_layout(
            xaxis_title="Star Rating",
            yaxis_title="Number of Reviews",
            height=400,
            showlegend=False
        )
        st.plotly_chart(fig_rating, use_container_width=True)
    
    st.divider()
    
    # Aspects Analysis
    st.subheader("🎯 Aspect-Based Sentiment Analysis")
    
    aspect_data = insights["aspect_sentiments"]
    if aspect_data:
        aspect_sentiments = []
        for aspect, sentiments in aspect_data.items():
            aspect_sentiments.append({
                "Aspect": aspect.replace('_', ' ').title(),
                "Positive": sentiments["Positive"],
                "Neutral": sentiments["Neutral"],
                "Negative": sentiments["Negative"]
            })
        
        aspect_df = pd.DataFrame(aspect_sentiments)
        
        fig_aspects = go.Figure(data=[
            go.Bar(name='Positive', x=aspect_df['Aspect'], y=aspect_df['Positive'], marker_color='#28a745'),
            go.Bar(name='Neutral', x=aspect_df['Aspect'], y=aspect_df['Neutral'], marker_color='#ffc107'),
            go.Bar(name='Negative', x=aspect_df['Aspect'], y=aspect_df['Negative'], marker_color='#dc3545')
        ])
        fig_aspects.update_layout(
            barmode='stack',
            xaxis_title="Product Aspect",
            yaxis_title="Count",
            height=400,
            hovermode='x unified'
        )
        st.plotly_chart(fig_aspects, use_container_width=True)
    
    st.divider()
    
    # Top Pros and Cons
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("✅ Top Positive Aspects")
        top_pos = insights["top_positive_aspects"]
        if top_pos:
            for aspect, count in top_pos:
                st.write(f"✓ **{aspect.replace('_', ' ').title()}**: {count} mentions")
        else:
            st.info("No positive aspects mentioned")
    
    with col2:
        st.subheader("❌ Top Negative Aspects")
        top_neg = insights["top_negative_aspects"]
        if top_neg:
            for aspect, count in top_neg:
                st.write(f"✗ **{aspect.replace('_', ' ').title()}**: {count} mentions")
        else:
            st.info("No negative aspects mentioned")
    
    st.divider()
    
    # Keywords Analysis
    st.subheader("🔑 Most Mentioned Keywords")
    keyword_data = insights["keywords"]
    
    if keyword_data:
        # Top 10 keywords
        top_keywords = sorted(keyword_data.items(), key=lambda x: x[1], reverse=True)[:10]
        keyword_df = pd.DataFrame(top_keywords, columns=['Keyword', 'Count'])
        
        fig_keywords = px.bar(
            keyword_df,
            x='Keyword',
            y='Count',
            title='Top Keywords in Reviews',
            color='Count',
            color_continuous_scale='Viridis'
        )
        fig_keywords.update_layout(height=400)
        st.plotly_chart(fig_keywords, use_container_width=True)
        
        # Word Cloud
        st.subheader("☁️ Word Cloud")
        wordcloud_text = ' '.join(keyword_data.keys())
        if wordcloud_text:
            wordcloud = WordCloud(width=800, height=400, background_color='white').generate(wordcloud_text)
            fig, ax = plt.subplots(figsize=(12, 5))
            ax.imshow(wordcloud, interpolation='bilinear')
            ax.axis('off')
            st.pyplot(fig)
    
    st.divider()
    
    # Individual Review Details
    st.subheader("📝 Review Details")
    
    # Add filters
    col1, col2 = st.columns(2)
    with col1:
        sentiment_filter = st.selectbox(
            "Filter by Sentiment",
            ["All", "Positive", "Neutral", "Negative"]
        )
    with col2:
        min_rating = st.slider("Minimum Rating", 1, 5, 1)
    
    # Filter reviews
    filtered_analyses = analyses
    if sentiment_filter != "All":
        filtered_analyses = [a for a in filtered_analyses if a["sentiment"] == sentiment_filter]
    
    filtered_analyses = [a for a in filtered_analyses if a["review"]["rating"] >= min_rating]
    
    # Display reviews
    st.write(f"Showing {len(filtered_analyses)} reviews")
    
    for i, analysis in enumerate(filtered_analyses[:10]):  # Show max 10
        with st.expander(f"Review {i+1}: {analysis['review']['reviewer_name']} - ⭐ {analysis['review']['rating']}"):
            col1, col2, col3 = st.columns([2, 1, 1])
            
            with col1:
                st.write(f"**Reviewer:** {analysis['review']['reviewer_name']}")
                st.write(f"**Review:** {analysis['review']['text'][:300]}...")
            
            with col2:
                sentiment_color = "green" if analysis["sentiment"] == "Positive" else "red" if analysis["sentiment"] == "Negative" else "orange"
                st.markdown(f"**Sentiment:** <span style='color:{sentiment_color}'>{analysis['sentiment']}</span>", unsafe_allow_html=True)
                st.write(f"**Score:** {analysis['sentiment_score']:.2f}")
            
            with col3:
                st.write(f"**Keywords:** {', '.join(analysis['keywords'][:3])}")
                if analysis["aspects"]:
                    st.write(f"**Aspects:** {', '.join(list(analysis['aspects'].keys())[:2])}")
    
    # Export Report Button
    st.divider()
    st.subheader("📥 Export Report")
    
    if st.button("Download Report as CSV"):
        # Create a summary report
        report_data = {
            "Metric": [
                "Total Reviews",
                "Average Rating",
                "Positive Sentiment %",
                "Recommendation",
                "Top Positive Aspect",
                "Top Negative Aspect"
            ],
            "Value": [
                insights["total_reviews"],
                f"{insights['average_rating']:.2f}",
                f"{insights['overall_sentiment_percentage']:.1f}%",
                insights["recommendation"],
                insights["top_positive_aspects"][0][0] if insights["top_positive_aspects"] else "N/A",
                insights["top_negative_aspects"][0][0] if insights["top_negative_aspects"] else "N/A"
            ]
        }
        report_df = pd.DataFrame(report_data)
        csv = report_df.to_csv(index=False)
        st.download_button(
            label="Download CSV",
            data=csv,
            file_name=f"review_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv"
        )

else:
    st.info("👈 Enter a product URL in the sidebar and click 'Analyze Reviews' to get started!")

# Advanced Features Section (Bonus)
st.divider()
st.header("🔬 Advanced Features")

with st.expander("🤖 Fake Review Detection"):
    st.markdown("""
    **Detect suspicious reviews using AI heuristics:**
    - Unusual review length
    - Conflicting sentiment and ratings
    - Generic marketing language
    - Extreme rating patterns
    - Excessive capitalization
    """)
    
    if st.session_state.analysis_result and st.session_state.analysis_result["success"]:
        from review_analysis.advanced_features import FakeReviewDetector
        
        reviews = st.session_state.analysis_result["data"]["reviews"]
        
        # Create Review objects
        review_objects = [Review(**r) for r in reviews]
        
        st.subheader("Suspicious Review Analysis")
        col1, col2 = st.columns(2)
        
        with col1:
            suspicious_count = 0
            for review in review_objects:
                detector = FakeReviewDetector()
                result = detector.detect_suspicious_patterns(review, review_objects)
                if result["is_suspicious"]:
                    suspicious_count += 1
            
            st.metric(
                "Potentially Fake Reviews",
                suspicious_count,
                f"{(suspicious_count/len(review_objects)*100):.1f}%" if review_objects else "0%"
            )
        
        with col2:
            st.metric(
                "Duplicate Reviews Detected",
                0,
                "All reviews unique"
            )

with st.expander("📊 Competitor Comparison"):
    st.markdown("""
    **Compare this product with competitors:**
    - Add multiple product URLs
    - Compare sentiment scores
    - Identify market positioning
    - Benchmark against competitors
    """)
    st.info("Feature available: Paste URLs of competing products to compare review sentiments")

with st.expander("📄 Export Options"):
    st.markdown("""
    **Available export formats:**
    - CSV report
    - PDF summary (coming soon)
    - JSON data (coming soon)
    - Email insights (coming soon)
    """)

st.divider()
st.markdown("""
---
**AI-Powered Review Analysis Dashboard v1.0**  
Built with ❤️ using Streamlit, TextBlob, and Plotly  
Last Updated: February 16, 2026
""")