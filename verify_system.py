import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

print("\n" + "="*80)
print("🔍 E-COMMERCE DASHBOARD - SYSTEM VERIFICATION")
print("="*80 + "\n")

# Check Python version
print("✓ Python Version:", sys.version.split()[0])

# Check key packages
required_packages = [
    "fastapi", "uvicorn", "streamlit", "pandas", "plotly",
    "textblob", "beautifulsoup4", "selenium", "wordcloud"
]

print("\n✓ Package Status:")
missing = []
for package in required_packages:
    try:
        __import__(package)
        print(f"  ✓ {package}")
    except ImportError:
        print(f"  ✗ {package} (MISSING)")
        missing.append(package)

if missing:
    print(f"\n⚠️  Missing packages: {', '.join(missing)}")
    print("Run: pip install -r requirements.txt")
else:
    print("\n✅ All packages installed!")

# Check project structure
print("\n✓ Project Structure:")
required_files = [
    "dashboard/review_dashboard.py",
    "dashboard/app.py",
    "backend/main.py",
    "review_analysis/pipeline.py",
    "review_analysis/nlp/sentiment_analyzer.py",
    "review_analysis/scrapers/review_scraper.py",
    "config.py",
    "requirements.txt"
]

for file in required_files:
    path = os.path.join(os.path.dirname(__file__), file)
    if os.path.exists(path):
        print(f"  ✓ {file}")
    else:
        print(f"  ✗ {file} (NOT FOUND)")

# Test NLP functionality
print("\n✓ Testing NLP Capabilities:")
try:
    from review_analysis.nlp.sentiment_analyzer import analyze_sentiment
    
    test_texts = [
        ("This product is amazing!", "Positive"),
        ("It's okay, nothing special", "Neutral"),
        ("Terrible quality and broke immediately", "Negative")
    ]
    
    for text, expected in test_texts:
        sentiment, score = analyze_sentiment(text)
        status = "✓" if (sentiment == expected) else "✗"
        print(f"  {status} '{text[:40]}...' → {sentiment} ({score:.2f})")
    
except Exception as e:
    print(f"  ✗ NLP Test Failed: {str(e)}")

# Test demo data
print("\n✓ Testing Demo Data:")
try:
    from review_analysis.demo_data import get_demo_data
    
    demo = get_demo_data()
    print(f"  ✓ Loaded {demo['insights']['total_reviews']} demo reviews")
    print(f"  ✓ Average rating: {demo['insights']['average_rating']:.2f}/5")
    print(f"  ✓ Positive sentiment: {demo['insights']['overall_sentiment_percentage']:.1f}%")
    
except Exception as e:
    print(f"  ✗ Demo Data Test Failed: {str(e)}")

# Check data storage
print("\n✓ Data Storage:")
db_file = os.path.join(os.path.dirname(__file__), "ecommerce_dashboard.json")
if os.path.exists(db_file):
    file_size = os.path.getsize(db_file)
    print(f"  ✓ Database file exists ({file_size} bytes)")
else:
    print(f"  ℹ️  Database will be created on first use")

print("\n" + "="*80)
print("📊 SYSTEM STATUS: ", end="")
if not missing:
    print("✅ READY TO USE")
    print("\n🚀 To start the Review Analysis Dashboard:")
    print("   cd dashboard")
    print("   streamlit run review_dashboard.py")
    print("\n🌐 Access at: http://localhost:8501")
else:
    print("⚠️  MISSING DEPENDENCIES")
    print("\n📦 To fix:")
    print("   pip install " + " ".join(missing))

print("="*80 + "\n")