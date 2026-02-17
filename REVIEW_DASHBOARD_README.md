# AI-Powered Product Review Analysis Dashboard

An advanced AI-powered dashboard for analyzing customer reviews from any e-commerce website using natural language processing and machine learning.

## 🎯 Features

### 1. **Review Data Extraction**
- Automatic scraping from Amazon and Flipkart product pages
- Extracts: review text, ratings, reviewer names, verified purchase status, helpful votes
- Support for multiple e-commerce platforms

### 2. **AI-Powered Sentiment Analysis**
- Classify reviews into: Positive, Neutral, Negative
- Sentiment scoring (-1 to 1 scale)
- Aspect-based sentiment for 6 product categories:
  - Quality
  - Price
  - Delivery
  - Performance
  - Design
  - Customer Support

### 3. **Comprehensive Analytics**
- **Sentiment Distribution**: Pie chart showing sentiment breakdown
- **Rating Distribution**: Bar chart of 1-5 star ratings
- **Keyword Analysis**: Most frequently mentioned words
- **Word Cloud**: Visual representation of key terms
- **Aspect-Based Heatmap**: Sentiment across product dimensions
- **Top Pros & Cons**: Quick summary of strengths and weaknesses

### 4. **Interactive Dashboard**
- Filter reviews by sentiment, rating, date range
- Expand individual reviews for detailed analysis
- View keyword extraction and aspect detection per review
- Professional, responsive UI with custom styling

### 5. **Export & Reporting**
- Download analysis report as CSV
- Complete insights summary
- Key metrics and recommendations

## 📋 Review Analysis Output

Each review is analyzed to provide:
- Sentiment classification (Positive/Neutral/Negative)
- Sentiment score
- Extracted keywords
- Aspect-based sentiment
- Helpful insights

## 🏗️ Project Structure

```
review_analysis/
├── models/
│   └── review_models.py          # Data models for reviews and analysis
├── scrapers/
│   └── review_scraper.py         # Web scraping modules
├── nlp/
│   └── sentiment_analyzer.py     # NLP and sentiment analysis
├── demo_data.py                  # Sample data for demo
└── pipeline.py                   # Main analysis pipeline

dashboard/
└── review_dashboard.py           # Main Streamlit dashboard
```

## 🚀 Features

✅ Multi-website support (Amazon, Flipkart)
✅ Advanced NLP sentiment analysis
✅ Aspect-based sentiment detection
✅ Keyword extraction and word cloud
✅ Interactive filtering and exploration
✅ CSV export functionality
✅ Demo mode with sample data
✅ Professional dashboard UI
✅ Real-time analysis pipeline

## 💡 How It Works

1. **Input**: User provides product URL or uses demo data
2. **Scraping**: System extracts all reviews from the product page
3. **Analysis**: NLP algorithm analyzes each review for sentiment and aspects
4. **Insights**: Generates comprehensive business intelligence
5. **Visualization**: Displays interactive charts and metrics
6. **Export**: User can download the complete report

## 🔧 Tech Stack

- **Backend**: Python, FastAPI
- **NLP**: TextBlob, NLTK
- **Scraping**: BeautifulSoup, Selenium
- **Dashboard**: Streamlit
- **Visualization**: Plotly, Matplotlib, Wordcloud
- **Database**: JSON-based storage

## 📊 Key Metrics Provided

- Total review count
- Average product rating
- Sentiment distribution (%)
- Rating breakdown (1-5 stars)
- Top positive/negative aspects
- Most mentioned keywords
- Overall recommendation score

## 🎯 Use Cases

- **E-Commerce Sellers**: Understand customer feedback and improve products
- **Business Analysts**: Monitor product perception over time
- **Marketing Teams**: Identify key selling points and issues
- **Product Managers**: Make data-driven product improvement decisions
- **Competitive Analysis**: Compare customer satisfaction across products

## ⚡ Demo Mode

The dashboard includes built-in demo data so you can immediately see:
- How sentiment analysis works
- Dashboard visualizations
- Report generation
- Filtering and exploration features

Simply enable "Use Demo Data" to see a complete working example!

## 🚀 Usage

1. Start the dashboard: `streamlit run review_dashboard.py`
2. Toggle "Use Demo Data" to see sample analysis
3. Or paste a real product URL (Amazon/Flipkart) to analyze
4. Explore insights, filter reviews, and export reports

## 📈 Insights Generated

- **What customers love**: Top positive aspects and keywords
- **Common complaints**: Top negative aspects and issues
- **Overall satisfaction**: Sentiment percentage and recommendation
- **Feature mentions**: Which aspects are discussed most
- **Trend analysis**: Sentiment evolution over time

## 🎓 Advanced Features

- Multi-aspect sentiment analysis
- Keyword frequency analysis
- Verified purchase filtering
- Helpful vote ranking
- Aspect-wise heatmap visualization
- Word cloud generation

---

**Build Date:** February 16, 2026
**Version:** 1.0
**Status:** Production Ready ✓