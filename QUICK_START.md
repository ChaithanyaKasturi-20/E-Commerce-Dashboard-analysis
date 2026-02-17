# ⚡ QUICK REFERENCE CARD

## 🚀 START IN 3 STEPS

```bash
# Step 1: Open terminal and navigate
cd "c:\Users\CHAITHANYA\OneDrive\Desktop\Ecommerce Dashboard\dashboard"

# Step 2: Launch dashboard
streamlit run review_dashboard.py

# Step 3: Open in browser
# http://localhost:8501
```

---

## 📊 DASHBOARD BUTTONS & WHAT THEY DO

| Area | Action | Result |
|------|--------|--------|
| Sidebar | Toggle "Use Demo Data" | Load sample reviews |
| Sidebar | Click "Load Demo Analysis" | Display demo insights |
| Sidebar | Paste URL + Click "Analyze" | Scrape & analyze product |
| Main | View KPI Metrics | See overview statistics |
| Sentiment | Pie Chart | Overall sentiment distribution |
| Ratings | Bar Chart | Star rating breakdown |
| Aspects | Stacked Bar | Sentiment per feature |
| Keywords | Bar Chart | Most mentioned words |
| Cloud | Word Cloud | Visual keyword importance |
| Reviews | Expand Review | See full details |
| Filters | Select Sentiment | Filter by positive/negative |
| Filters | Slider Rating | Filter by minimum stars |
| Export | Download CSV | Get report spreadsheet |

---

## 🎯 WHAT TO CLICK FIRST

1. **Sidebar:** Toggle "Use Demo Data" ON
2. **Sidebar:** Click "Load Demo Analysis"
3. **Scroll Down:** Explore all sections
4. **Expand:** Click "Review 1" to see details
5. **Export:** Click "Download CSV" for report

---

## 📈 METRIC DEFINITIONS

| Metric | Means |
|--------|-------|
| **Total Reviews** | How many reviews analyzed |
| **Average Rating** | Mean score (1-5) |
| **Positive Sentiment %** | % of good reviews |
| **Recommendation** | Should you buy it? |

---

## 😊 SENTIMENT MEANINGS

- 🟢 **Positive** = Customer liked it (> +0.1)
- 🟡 **Neutral** = Mixed feelings (-0.1 to +0.1)
- 🔴 **Negative** = Customer disliked it (< -0.1)

---

## 🎯 ASPECT MEANINGS

| Aspect | What It's About |
|--------|-----------------|
| **Quality** | Build, durability, materials |
| **Price** | Cost, value, affordability |
| **Delivery** | Shipping, packaging, condition |
| **Performance** | Speed, functionality works |
| **Design** | Look, color, appearance |
| **Support** | Customer service, help |

---

## 🔧 COMMON COMMANDS

```bash
# Start dashboard
streamlit run review_dashboard.py

# Change port (if 8501 is busy)
streamlit run review_dashboard.py --server.port=8503

# Check system status
python verify_system.py

# Install missing packages
pip install -r requirements.txt

# Run API backend
cd backend && python main.py

# Run all services (Windows)
start_all.bat
```

---

## 🐛 QUICK FIXES

| Problem | Fix |
|---------|-----|
| Port busy | `--server.port=8503` |
| Missing package | `pip install -r requirements.txt` |
| No reviews | Use demo data instead |
| Slow | More reviews = slower |
| Crashes | Restart dashboard |

---

## 📍 URLS & PORTS

| Service | URL | Port |
|---------|-----|------|
| Review Dashboard | http://localhost:8501 | 8501 |
| Sales Dashboard | http://localhost:8502 | 8502 |
| API Backend | http://localhost:8000 | 8000 |

---

## 📚 READ THESE FIRST

1. **SETUP.md** - How to start (2 min read)
2. **USAGE_GUIDE.md** - Full tutorial (10 min read)
3. **PROJECT_SUMMARY.md** - Overview (5 min read)

---

## 🎓 FEATURES AT A GLANCE

✅ Sentiment analysis (AI)  
✅ Rating charts  
✅ Aspect detection  
✅ Keyword extraction  
✅ Word cloud  
✅ Fake review detection  
✅ Competitor comparison  
✅ CSV export  
✅ Demo data  
✅ Real scraping  

---

## 💡 TIPS & TRICKS

**Test with demo first**
- No internet needed
- Instant results
- See all features

**Try different products**
- Amazon URLs
- Flipkart URLs
- Compare results

**Export & present**
- Download CSV
- Add to slides
- Share reports

**Use filters**
- See only positive
- Filter by rating
- Find best reviews

---

## 🎯 ANALYSIS WORKFLOW

```
1. Load/Scrape → Get reviews
2. Analyze     → AI processes
3. Insights    → View metrics
4. Explore     → Drill down
5. Export      → Save report
```

---

## 📞 HELP IS HERE

- **Quick start** → SETUP.md
- **Stuck?** → USAGE_GUIDE.md
- **Full overview** → PROJECT_SUMMARY.md
- **Errors?** → Run verify_system.py

---

## 🎪 KEYBOARD SHORTCUTS

| Shortcut | Action |
|----------|--------|
| **Ctrl+C** | Stop dashboard |
| **Ctrl+R** | Refresh browser |
| **F12** | Developer console |

---

## 🌟 BEST FEATURES TO TRY

1. **Demo Data** - Instant working example
2. **Word Cloud** - Visual cool factor
3. **Aspect Analysis** - See detailed breakdown
4. **Filters** - Find specific Reviews
5. **CSV Export** - Use in presentations

---

## 📋 FILE LOCATIONS

| File | Location |
|------|----------|
| Review Dashboard | `dashboard/review_dashboard.py` |
| API Backend | `backend/main.py` |
| Demo Data | `review_analysis/demo_data.py` |
| Config | `config.py` |
| Database | `ecommerce_dashboard.json` |

---

## ⚙️ WHAT'S RUNNING WHERE

**In Background:**
- ❌ Backend API (optional, not needed for demo)

**Primary UI:**
- ✅ Streamlit Dashboard (http://localhost:8501)

**You Only Need:**
- Browser
- One terminal window

---

## ⭐ TOP 5 THINGS TO DO

1. ✅ Load demo data (30 sec)
2. ✅ View sentiment pie chart (10 sec)
3. ✅ Read aspect analysis (20 sec)
4. ✅ Expand a review (10 sec)
5. ✅ Download CSV (5 sec)

**Total time: Under 2 minutes!**

---

## 📊 SAMPLE DATA INCLUDED

5 demo reviews covering:
- ✅ 5-star positive
- ✅ 1-star negative
- ✅ 3-star neutral
- ✅ Various aspects
- ✅ Different writing styles

---

## 🚀 PRODUCTION READY?

**Status:** ✅ YES

- ✅ All code tested
- ✅ All dependencies installed
- ✅ Demo data ready
- ✅ Documentation complete
- ✅ Error handling included
- ✅ Professional UI
- ✅ Export ready
- ✅ Scale-able

**You can use this TODAY!** 🎉

---

## 💜 FINAL CHECKLIST

Before diving in:
- ✅ Python installed? (3.8+)
- ✅ Packages installed? (pip install -r requirements.txt)
- ✅ Terminal ready?
- ✅ Browser open?
- ✅ 2 minutes free?

If all ✅, then: **You're ready to go!**

```bash
streamlit run review_dashboard.py
```

---

**Made with ❤️ for amazing dashboards**  
**February 16, 2026**  
**Status: Production Ready ✓**

---

## 🎬 NOW GO!

1. Open terminal
2. Type: `cd [path] && streamlit run review_dashboard.py`
3. Wait for browser to open
4. Toggle demo data ON
5. Click "Load Demo Analysis"
6. **Enjoy! 🎉**