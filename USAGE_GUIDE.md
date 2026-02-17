# 🚀 Complete Usage Guide - AI-Powered E-Commerce Dashboard

## 📋 Table of Contents
1. [Setup & Installation](#setup--installation)
2. [Quick Start](#quick-start)
3. [Features Overview](#features-overview)
4. [Review Analysis Dashboard](#review-analysis-dashboard)
5. [Sales Analysis Dashboard](#sales-analysis-dashboard)
6. [Advanced Features](#advanced-features)
7. [Troubleshooting](#troubleshooting)

---

## Setup & Installation

### Prerequisites
- Python 3.8+
- pip package manager
- Chrome/Edge browser

### Installation Steps

1. **Navigate to project directory:**
   ```bash
   cd "c:\Users\CHAITHANYA\OneDrive\Desktop\Ecommerce Dashboard"
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Download NLTK data (for NLP):**
   ```bash
   python -c "import nltk; nltk.download('punkt'); nltk.download('averaged_perceptron_tagger')"
   ```

---

## Quick Start

### Option 1: Run Individual Dashboards

**Review Analysis Dashboard:**
```bash
cd dashboard
streamlit run review_dashboard.py
```
Access at: http://localhost:8501

**Sales Dashboard:**
```bash
cd dashboard
streamlit run app.py
```
Access at: http://localhost:8502

**FastAPI Backend:**
```bash
cd backend
python main.py
```
Access at: http://localhost:8000

### Option 2: Run All Services (Windows)
```bash
start_all.bat
```

---

## Features Overview

### 🎯 Two Main Dashboards

#### 1. **Review Analysis Dashboard** ⭐
The main focus system for analyzing customer feedback

#### 2. **Sales Dashboard** 📊
Analytics for product and sales data

---

## Review Analysis Dashboard

### How to Use

#### Step 1: Load Data
- **Option A (Recommended for Testing):**
  - Toggle "Use Demo Data" checkbox
  - Click "Load Demo Analysis"
  - Dashboard loads with sample reviews

- **Option B (Real Data):**
  - Uncheck "Use Demo Data"
  - Paste product URL (Amazon or Flipkart)
  - Click "Analyze Reviews"

#### Step 2: Explore Insights

**KPI Metrics:**
- Total Reviews: Number of reviews analyzed
- Average Rating: Mean rating across all reviews
- Positive Sentiment: % of positive reviews
- Recommendation: Buy/Skip recommendation

**Sentiment Distribution:**
- Pie chart showing Positive/Neutral/Negative split
- Helps understand overall customer satisfaction

**Rating Distribution:**
- Bar chart of 1-5 star ratings
- Understand rating distribution pattern

**Aspect-Based Sentiment:**
- See how different product aspects are viewed
- Check sentiment for: Quality, Price, Delivery, Performance, Design, Support

**Top Pros & Cons:**
- Positive aspects customers mention most
- Negative aspects/complaints to address

**Keywords:**
- Most frequently mentioned words
- Top 10 keywords chart
- Word cloud visualization

#### Step 3: Filter Reviews
- **Filter by Sentiment:** View only Positive/Negative/Neutral
- **Minimum Rating:** Filter by star rating threshold
- **Verified Purchases:** See verified reviews only

#### Step 4: Analyze Individual Reviews
- Click "Review X" to expand details
- See sentiment, keywords, and aspects
- Review the full text

#### Step 5: Export Report
- Click "Download Report as CSV"
- Get summary metrics in spreadsheet format

---

## Sales Analysis Dashboard

### Features

**Data Collection:**
- Scrape product URLs from Amazon/Flipkart
- Extract product information
- Store in local database

**Sales KPIs:**
- Total Products
- Total Revenue
- Average Rating

**Product Performance:**
- Product ratings visualization
- Sales trends over time

**Scraping:**
- Paste product URL
- Click "Scrape"
- Data automatically added to dashboard

---

## Advanced Features

### 1. Fake Review Detection 🤖

The dashboard can identify suspicious reviews:
- **Short reviews:** Less than 5 words
- **Extreme ratings:** All 5-star or all 1-star patterns
- **Excessive caps:** SHOUTING in reviews
- **Generic phrases:** Common marketing language
- **Conflicting sentiment:** Rating doesn't match text

**Access:** Expand "Fake Review Detection" in dashboard

### 2. Competitor Comparison 📊

Compare products against competitors:
- Add multiple product URLs
- Compare sentiment scores
- Identify strengths/weaknesses

**Access:** Expand "Competitor Comparison" in dashboard

### 3. Export Options 📄

Multiple export formats available:
- CSV reports (active now)
- PDF reports (coming soon)
- JSON data (coming soon)
- Email insights (coming soon)

---

## Detailed Feature Walkthrough

### Sentiment Analysis

**How it works:**
- TextBlob analyzes text polarity
- Scores from -1 (negative) to +1 (positive)
- -0.1 to +0.1 = Neutral
- > +0.1 = Positive
- < -0.1 = Negative

### Aspect Detection

**6 Product Aspects Tracked:**
1. **Quality:** Build, durability, material
2. **Price:** Cost, affordability, value
3. **Delivery:** Shipping, packaging, arrival condition
4. **Performance:** Speed, functionality, effectiveness
5. **Design:** Look, color, aesthetics
6. **Customer Support:** Service quality, replacements

Each aspect gets sentiment classification based on review text.

### Keyword Extraction

- Removes common stop words (the, is, a, etc.)
- Identifies meaningful keywords
- Counts frequency
- Top keywords highlighted in cloud

---

## API Endpoints (Backend)

### Product Routes

**Scrape Product:**
```bash
POST /scrape
Content-Type: application/json

{
  "url": "https://amazon.in/product-url"
}
```

**Get Products:**
```bash
GET /products
```

**Get Sales Data:**
```bash
GET /sales
```

**Get Insights:**
```bash
GET /insights
```

### Review Routes (Available in extended API)

```bash
POST /analyze_reviews
{
  "url": "https://amazon.in/product-url"
}

GET /review_insights
```

---

## Project Structure

```
Ecommerce Dashboard/
├── backend/
│   ├── main.py                 # FastAPI application
│   └── routers/
├── dashboard/
│   ├── review_dashboard.py     # Review analysis UI
│   ├── app.py                  # Sales dashboard
│   └── components/
├── review_analysis/
│   ├── models/
│   │   └── review_models.py   # Data models
│   ├── scrapers/
│   │   └── review_scraper.py  # Web scraping
│   ├── nlp/
│   │   └── sentiment_analyzer.py # NLP analysis
│   ├── demo_data.py             # Sample data
│   ├── pipeline.py              # Analysis pipeline
│   └── advanced_features.py     # Bonus features
├── scraping/
│   ├── scrapers/
│   └── utils.py
├── data_processing/
│   └── sentiment_analysis.py
├── database/
│   ├── connection.py
│   ├── models.py
│   └── ecommerce_dashboard.json # Local storage
├── requirements.txt
├── config.py
├── README.md
└── start_all.bat
```

---

## Configuration

### Environment Variables (config.py)

```python
# Database
MONGO_URI = "mongodb://localhost:27017/"
DATABASE_NAME = "ecommerce_dashboard"

# Scraping
USER_AGENT = "Mozilla/5.0..."
SELENIUM_DRIVER_PATH = "chromedriver.exe"

# API Keys
AMAZON_API_KEY = "your-key"
FLIPKART_API_KEY = "your-key"

# Ports
STREAMLIT_PORT = 8501
FASTAPI_PORT = 8000
```

---

## Demo Data Overview

The dashboard includes 5 sample reviews:

1. **5-Star:** Amazing quality, exceeded expectations
2. **3-Star:** Good value but slow delivery
3. **1-Star:** Terrible quality, broke quickly
4. **5-Star:** Great design and performance
5. **4-Star:** High price but good quality

Try different filters to see how they work!

---

## Troubleshooting

### Issue: "ModuleNotFoundError"
**Solution:**
```bash
pip install -r requirements.txt
```

### Issue: "Port already in use"
**Solution:** Change port in Streamlit:
```bash
streamlit run review_dashboard.py --server.port=8503
```

### Issue: "No reviews found"
**Solution:**
- Verify URL is correct (Amazon or Flipkart)
- Website might have updated structure
- Try demo data instead

### Issue: Sentiment not analyzing correctly
**Solution:**
- NLTK data needed:
```bash
python -c "import nltk; nltk.download('punkt')"
```

### Issue: Word Cloud not showing
**Solution:**
```bash
pip install wordcloud
```

---

## Performance Tips

1. **Use Demo Data First:** Test UI before scraping
2. **Limit Reviews:** Scraping large pages takes time
3. **Cache Results:** Streamlit caches analysis results
4. **Local Storage:** Data saved in JSON for offline access

---

## Next Steps & Enhancements

**Planned Features:**
- [ ] Real MongoDB integration
- [ ] BERT-based sentiment (more accurate)
- [ ] PDF report generation
- [ ] Email summary reports
- [ ] Multi-language support
- [ ] Scheduled scraping
- [ ] Dashboard alerts
- [ ] Comparative analytics
- [ ] Fake review detection ML model
- [ ] Review trending system

---

## Support & Resources

**Documentation:**
- See REVIEW_DASHBOARD_README.md for detailed features
- See README.md for sales dashboard info

**Stack Overflow Tags:**
- Streamlit, TextBlob, BeautifulSoup4

**Common Queries:**
- Q: Can I use MongoDB instead of JSON?
  - A: Yes, update connection.py to use pymongo

- Q: How to add more websites?
  - A: Create new scraper in review_analysis/scrapers/

- Q: How to improve sentiment accuracy?
  - A: Use Transformers library with BERT model

---

## License & Attribution

Built February 16, 2026  
Tech Stack: Python, Streamlit, TextBlob, Plotly, BeautifulSoup  
Status: Production Ready ✓

---

**Happy Analyzing! 🎉**