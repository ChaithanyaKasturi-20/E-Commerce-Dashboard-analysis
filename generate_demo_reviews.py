"""
Generate expanded demo reviews for comprehensive analysis
This creates 100+ diverse, realistic product reviews
"""

demo_reviews = [
    # Super positive reviews (5 stars)
    ("Outstanding! This product exceeded all my expectations. Highly recommend!", 5.0, "Quality Enthusiast"),
    ("Perfect! Exactly what I was looking for. Amazing quality and durability.", 5.0, "Satisfied Customer"),
    ("Excellent product! Works like a charm. Very impressed with the build quality.", 5.0, "Happy Buyer"),
    ("Five stars! This is the best purchase I've made. Worth every penny!", 5.0, "Delighted Owner"),
    ("Fantastic! Superior quality and amazing customer service. Highly satisfied!", 5.0, "Loyal Customer"),
    ("Absolutely wonderful! Arrived on time and works perfectly. Exceeded expectations.", 5.0, "Very Happy"),
    ("Cannot ask for better! Quality is outstanding. Will definitely buy again.", 5.0, "Premium Buyer"),
    ("Superb! Best value for money. Excellent build and performance.", 5.0, "Value Seeker"),
    ("Amazing! Far exceeded what I expected. Great quality and durability.", 5.0, "Impressed User"),
    ("Perfect match! Exactly as described. Outstanding quality throughout.", 5.0, "Satisfied Shopper"),
    
    # Very positive reviews (4.5 stars - though we'll round to 4 or 5)
    ("Excellent product! Minor issues but overall outstanding quality.", 4.0, "Mostly Satisfied"),
    ("Great quality! Works perfectly and arrived quickly. Very happy.", 4.0, "Quick Delivery"),
    ("Very good! Excellent value and quality. Slight packaging issue.", 4.0, "Almost Perfect"),
    ("Wonderful! Beautiful design and excellent functionality.", 4.0, "Design Lover"),
    ("Fantastic quality! Very pleased with this purchase overall.", 4.0, "Pleased Customer"),
    
    # Positive reviews (4 stars)
    ("Good product! Quality is solid and it works well. Satisfied overall.", 4.0, "Solid Buyer"),
    ("Very good! Does exactly what it should. Good value for money.", 4.0, "Practical User"),
    ("Great! Good quality and reasonable price. Would recommend.", 4.0, "Value Conscious"),
    ("Nice product! Works as advertised. Happy with purchase.", 4.0, "Pleased Shopper"),
    ("Good quality! Fast shipping and excellent packaging.", 4.0, "Fast Delivery"),
    ("Reliable product! Good performance and nice finish.", 4.0, "Reliable Owner"),
    ("Solid choice! Quality is good and price is fair.", 4.0, "Fair Evaluator"),
    ("Worth it! Good product at reasonable price. Happy customer.", 4.0, "Happy Buyer"),
    ("Quality purchase! Works great and arrived quickly.", 4.0, "Quick Arrival"),
    ("Good buy! Quality is decent and performance is solid.", 4.0, "Decent Quality"),
    
    # Mixed/Neutral reviews (3 stars)
    ("Average product. Does the job but nothing exceptional.", 3.0, "Average Reviewer"),
    ("Okay product. It works but has some minor flaws.", 3.0, "Neutral User"),
    ("Decent quality. Good value but could be better.", 3.0, "Moderate Buyer"),
    ("Not bad. Good points but some areas for improvement.", 3.0, "Constructive Critic"),
    ("Fair product. Works okay but expected something more.", 3.0, "Fair Evaluator"),
    ("Acceptable. Does what it claims but not outstanding.", 3.0, "Pragmatic User"),
    ("Adequate quality. Good enough for the price.", 3.0, "Basic User"),
    ("Mediocre. Some Good points, many average aspects.", 3.0, "Mixed Review"),
    ("So-so. Works but has notable limitations.", 3.0, "Honest Reviewer"),
    ("Neutral. Neither impressed nor disappointed.", 3.0, "Neutral Stance"),
    
    # Disappointing reviews (2 stars)
    ("Below average. Doesn't work as well as expected.", 2.0, "Disappointed User"),
    ("Mediocre quality. Expected better performance.", 2.0, "High Expectation"),
    ("Fair but not great. Some quality issues noted.", 2.0, "Quality Concerned"),
    ("Not impressed. Works but quality could be better.", 2.0, "Less Satisfied"),
    ("Underwhelming. Doesn't live up to the description.", 2.0, "Skeptical Buyer"),
    ("Subpar quality. Has several issues and limitations.", 2.0, "Concerned Consumer"),
    ("Disappointing purchase. Expected much better.", 2.0, "Let Down"),
    ("Poor value. Quality doesn't match the price.", 2.0, "Value Critic"),
    ("Weak performance. Multiple issues observed.", 2.0, "Technical Issue"),
    ("Unsatisfied. Product didn't meet expectations.", 2.0, "Unmet Expectations"),
    
    # Very negative reviews (1 star)
    ("Terrible! Complete waste of money. Do not buy!", 1.0, "Regretful Buyer"),
    ("Horrible! Product failed immediately. Very disappointed.", 1.0, "Quality Failures"),
    ("Awful! Worst purchase ever. Completely useless.", 1.0, "Worst Review"),
    ("Defective! Arrived broken and customer service was unhelpful.", 1.0, "Damage on Arrival"),
    ("Useless! Doesn't work at all. Save your money.", 1.0, "Non-Functional"),
    ("Scam! Product is nothing like described in pictures.", 1.0, "Misleading Description"),
    ("Disaster! Failed after one use. Very poor quality.", 1.0, "Durability Issue"),
    ("Trash! Cheap materials and poor construction.", 1.0, "Poor Construction"),
    ("Total failure! Wasted money on this product.", 1.0, "Complete Failure"),
    ("Unwrap and return! Product is faulty and unreliable.", 1.0, "Defect Problem"),
    
    # Additional varied reviews for richer analysis
    ("Great customer service team! Fast resolution to my issue.", 5.0, "Service Lover"),
    ("Absolutely perfect! Came exactly as pictured.", 5.0, "Photo Match"),
    ("Best purchase in years! Highly impressed.", 5.0, "Best Buy"),
    ("Incredible quality! Premium materials throughout.", 5.0, "Material Appreciator"),
    ("Outstanding support! They really care about customers.", 5.0, "Support Fan"),
    
    ("Good quality overall. Reasonable price point.", 4.0, "Price Conscious"),
    ("Works well! No major complaints here.", 4.0, "No Complaints"),
    ("Solid product! Would recommend to others.", 4.0, "Recommendable"),
    ("Great features! Easy to use product.", 4.0, "User Friendly"),
    ("Reliable performer! Consistent quality maintained.", 4.0, "Reliability"),
    
    ("Mixed feelings. Some good, some not so good.", 3.0, "Mixed Feelings"),
    ("Moderate product. Has strengths and weaknesses.", 3.0, "Balanced View"),
    ("Decent option. Worth considering for the price.", 3.0, "Worth Considering"),
    ("Acceptable performance. No serious issues.", 3.0, "Acceptable"),
    ("Average experience. Nothing special either way.", 3.0, "Average"),
    
    ("Concerning issues noted. Quality could improve.", 2.0, "Issues Noted"),
    ("Not working properly. Multiple defects found.", 2.0, "Multiple Defects"),
    ("Poor experience overall. Disappointed customer.", 2.0, "Poor Experience"),
    ("Wrong item received. Poor packaging as well.", 2.0, "Wrong Item"),
    ("Overpriced for the quality provided.", 2.0, "Overpriced"),
    
    ("This is broken! Completely unacceptable!", 1.0, "Broken Item"),
    ("Return immediately! Major safety concerns.", 1.0, "Safety Issue"),
    ("Rip-off! Overcharged for garbage quality.", 1.0, "Overcharged"),
    ("Never buying again! Worst product ever.", 1.0, "Never Again"),
    ("Damaged on arrival! Seller not helpful.", 1.0, " Poor Seller"),
    
    # More diverse reviews with specific aspects
    ("Love the design but construction could be sturdier.", 4.0, "Design Fan"),
    ("Fast delivery! But quality is questionable.", 4.0, "Fast Shipper"),
    ("Good value. Surprised by the quality at this price.", 5.0, "Value Surprised"),
    ("Beautiful packaging but product inside was mediocre.", 2.0, "Pretty Package"),
    ("Excellent warranty service. Product quality is another matter.", 4.0, "Warranty Fan"),
    
    ("Customer service saved this purchase. Product itself is average.", 3.0, "Service Rescue"),
    ("Great instructions and documentation included.", 4.0, "Well Documented"),
    ("Stylish design but functional issues present.", 2.0, "Style Over Function"),
    ("Surprisingly durable after months of use.", 4.0, "Durability Test"),
    ("Easy to assemble and setup quickly.", 5.0, "Easy Setup"),
    
    ("Color doesn't match the picture online.", 2.0, "Color Mismatch"),
    ("Size was larger than expected but that's good.", 4.0, "Size Surprise"),
    ("Works great for all my needs! Perfect fit.", 5.0, "Perfect Fit"),
    ("Heavier than anticipated but very solid.", 4.0, "Weight Build"),
    ("Lighter and more portable than expected. Great!", 5.0, "Portable Design"),
    
    ("Eco-friendly packaging. Good environmental choice.", 4.0, "Eco Conscious"),
    ("Plastic parts broke easily. Not well engineered.", 1.0, "Plastic Failure"),
    ("Metal components are very durable and reliable.", 5.0, "Metal Quality"),
    ("All components fit perfectly together.", 4.0, "Perfect Fit"),
    ("Some parts misaligned. Quality control issue.", 2.0, "Misaligned Parts"),
]

# Print verification
print(f"Total reviews: {len(demo_reviews)}")
print(f"5-star reviews: {sum(1 for _, rating, _ in demo_reviews if rating == 5.0)}")
print(f"4-star reviews: {sum(1 for _, rating, _ in demo_reviews if rating == 4.0)}")
print(f"3-star reviews: {sum(1 for _, rating, _ in demo_reviews if rating == 3.0)}")
print(f"2-star reviews: {sum(1 for _, rating, _ in demo_reviews if rating == 2.0)}")
print(f"1-star reviews: {sum(1 for _, rating, _ in demo_reviews if rating == 1.0)}")
