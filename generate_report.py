import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from review_analysis.demo_data import get_demo_data
from review_analysis.advanced_features import PDFReportGenerator
import json

# Generate demo report
demo_data = get_demo_data()
insights = demo_data["insights"]

# Print summary
print("=" * 70)
print("🎉 AI-POWERED REVIEW ANALYSIS DASHBOARD - DEMO REPORT")
print("=" * 70)
print()

# Generate text report
report = PDFReportGenerator.generate_summary_report(insights)
print(report)

# Save to file
with open("DEMO_REPORT.txt", "w") as f:
    f.write(report)

print("\n✓ Demo report saved to DEMO_REPORT.txt")
print("\n📊 To start the dashboard, run:")
print("   streamlit run dashboard/review_dashboard.py")
print("\n🚀 Features included:")
print("   ✓ Sentiment Analysis (Positive/Neutral/Negative)")
print("   ✓ Rating Distribution Charts")
print("   ✓ Aspect-Based Sentiment Analysis")
print("   ✓ Keyword Extraction & Word Cloud")
print("   ✓ Interactive Filtering")
print("   ✓ CSV Export")
print("   ✓ Fake Review Detection")
print("   ✓ Competitor Comparison")
print("\n" + "=" * 70)