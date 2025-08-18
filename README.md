# CUSTOMER SEGMENTATION ANALYSIS (MS SQL Server · Python · Power BI)

## 📌 PROJECT OVERVIEW
In this project, I explored a retail sales dataset and performed **customer segmentation using the RFM technique**.  
I used **MS SQL Server** for data cleaning and RFM scoring, automated the pipeline with **Python**, and built an **interactive dashboard in Power BI** to derive actionable business insights.  

The final outcome provided clear strategies to **improve customer retention, optimize marketing campaigns, and maximize revenue from different customer groups**.  

---

## 🔹 WHAT IS RFM?

**RFM (Recency, Frequency, Monetary)** is a classic technique to analyze customer purchase behavior:

- **Recency (R):** How recently a customer made a purchase.  
  - Example: A customer who purchased **last week** has **high recency (good)**.  
  - Example: A customer who purchased **2 years ago** has **low recency (bad)**.  

- **Frequency (F):** How often a customer makes purchases.  
  - Example: A customer who buys **10 times a year** is more valuable than one who buys **once**.  

- **Monetary (M):** How much money a customer spends.  
  - Example: A customer spending **₹50,000** is more valuable than one spending **₹500**.  

👉 Customers are scored (1–5) across R, F, and M, combined into a **3-digit RFM code**, and mapped into **segments** such as Champions, Loyal, At Risk, Slipping Away, and Lost.

---

## 🔹 HOW RFM WORKS
1. Each customer is scored (e.g., 1–5) on **R, F, and M** using quantiles, ranks, or thresholds.  
2. The three scores are combined into a **3-digit RFM code**.  
   - Example: `555` → a **Champion customer** (recent, frequent, high-spending).  
   - Example: `111` → a **Lost customer** (inactive, low frequency, low spend).  
3. These codes are then mapped into **segments** such as:  
   - Champions  
   - Loyal  
   - At Risk  
   - Lost  
   - New  

---
# 📊 BUSINESS SOLUTIONS FROM CUSTOMER SEGMENTATION

After segmenting customers with RFM, we can design **targeted strategies** for each group:

### 1. Lost Customers
- Identify reasons for inactivity (refund issues, product dissatisfaction).  
- Re-engage with surveys, but limit heavy spend if ROI is low.  

### 2. Slipping Away (Big Spenders at Risk)
- Provide discounts and win-back campaigns.  
- Offer convenience (home delivery, digital payment options).  

### 3. New Customers
- Reward with loyalty points or vouchers.  
- Collect feedback on early shopping experience.  
- Educate with product recommendations.  

### 4. Potential Churners
- Provide personalized coupons on frequently bought items.  
- Offer bundles/combos to encourage repeat purchases.  

### 5. Active Customers (Frequent, Low-Spend)
- Offer affordable smaller packs & add-on discounts.  
- Upsell through credit billing / easy installments.  

### 6. Loyal Customers (Frequent, High-Spend)
- Provide VIP treatment (exclusive previews, premium offers).  
- Anticipate their purchase cycles and send reminders.  
- Deliver products to any location of their choice.  

---

# 🛒 PRODUCT BUNDLING INSIGHTS

Along with customer segmentation, frequently purchased **product pairs/groups** can drive sales:

- Introduce combo offers for products often bought together.  
- Place bundled products close in-store or near billing counters.  
- Recommend alternatives/upgrades at checkout.  
- Add reminders in customer profiles for recurring purchases.  

---
# 🔮 RFM IN MODERN CONTEXT

While RFM is a **classic segmentation technique**, it is still widely used today as the **first layer of customer segmentation**.  
Its simplicity and interpretability make it valuable for quickly identifying customer groups.  

In modern analytics, RFM often serves as the **foundation** for more advanced techniques such as:  
- **Clustering (K-Means, Hierarchical, DBSCAN):** Groups customers based on multiple behavioral features beyond just RFM.  
- **Churn Prediction Models:** Uses machine learning to predict which customers are likely to leave.  
- **Customer Lifetime Value (CLV) Forecasting:** Predicts future spending and long-term value of each customer.  
- **Recommendation Systems:** Suggests personalized offers based on purchase behavior.  

👉 In short, **RFM provides an interpretable baseline**, and advanced ML/AI models are layered on top for deeper insights.

---

# ✅ CONCLUSION

This project highlights how **SQL + Python + Power BI** can be combined to:

- Build an automated RFM segmentation pipeline.  
- Derive meaningful customer insights.  
- Provide **business-ready strategies** to boost retention and sales.  
