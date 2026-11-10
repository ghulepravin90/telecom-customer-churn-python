# Telecom Customer Churn | Interview Preparation Guide

This guide prepares you to speak confidently about the **Telecom Customer Churn Analysis** project during data analytics job interviews.

---

## 1. The 60-Second "Elevator Pitch"

**Question:** *"Can you tell me about your Telecom Customer Churn project?"*

> **Sample Answer:**
> "In this project, I used **Python** to analyze 7,043 telecom customer records to uncover the root drivers of customer churn and build a prescriptive revenue retention strategy.
> 
> I performed end-to-end Exploratory Data Analysis (EDA):
> 1. **Data Cleaning & Engineering:** Cleaned blank strings in `TotalCharges` (imputing $0 for 11 brand-new customers with 0 tenure), and engineered lifecycle features such as `TenureCohort` (0-12m, 13-24m, 25-48m, 49-72m) and `PaymentType` (Automatic vs. Manual).
> 2. **Macro Metrics & Financial Impact:** Found an overall churn rate of **47.55%**, which represents **$244,364 in lost Monthly Recurring Revenue (MRR)**, or an annualized loss of **$2.93 Million/year**.
> 3. **Root Driver Discovery:** Pinpointed that **Month-to-Month contracts (63.5% churn)** and **Electronic Check payments (66.0% churn)** were the top structural drivers of customer attrition.
> 4. **Prescriptive Retention Model:** Simulated two targeted retention campaigns (converting 20% of M2M churners to annual contracts and switching 15% of e-check users to auto-pay), projecting a savings of **$647,541 per year in retained ARR**."

---

## 2. Technical Python & Pandas Interview Questions

### Q1: Why were there missing or blank values in `TotalCharges`, and how did you handle them in Python?
> **Answer:**
> "In telecom billing datasets, new customers who signed up in the current billing cycle have `tenure = 0` and have not yet received their first monthly bill. As a result, `TotalCharges` contained blank whitespace strings rather than numerical nulls.
> 
> In Python/Pandas:
> ```python
> df['TotalCharges'] = pd.to_numeric(df['TotalCharges'].astype(str).str.strip(), errors='coerce')
> df['TotalCharges'] = df['TotalCharges'].fillna(0.0)
> ```
> Imputing `0.0` was the mathematically and commercially correct approach because these customers had incurred $0 in cumulative historical billing."

---

### Q2: What is the difference between `groupby()` and `pivot_table()` in Pandas?
> **Answer:**
> - `groupby()` is used for grouping data across one or more dimensions and applying aggregation functions like `.sum()`, `.mean()`, or `.count()`.
> - `pivot_table()` is designed for multi-dimensional cross-tabulation, allowing you to define row indexes, column headers, values, and fill missing intersections with `fill_value=0`.
> 
> "I used `groupby('Contract')` to compute churn counts and lost MRR, and `pivot_table` when comparing churn rates across both Contract and PaymentMethod simultaneously."

---

### Q3: Why is Churn Rate alone not enough for business executives?
> **Answer:**
> "A raw churn rate (e.g., 25%) only counts account volume, but ignores customer value. In subscription businesses, **Monthly Recurring Revenue (MRR) Churn** is often more critical:
> - Losing 100 budget customers paying $20/month = $2,000 lost MRR.
> - Losing 50 premium fiber-optic enterprise customers paying $120/month = $6,000 lost MRR.
> 
> That's why I paired account churn % with **Lost MRR and Annualized Run-Rate Loss (ARR)** to prioritize retention efforts on high-revenue accounts."

---

## 3. Core Behavioral Insights & Retention Strategy

### Insight 1: Contract Commitment is the #1 Retention Shield
- **Month-to-Month contracts** experienced a **63.47% churn rate** ($179.8K/mo lost MRR).
- **Two-year contracts** had only a **22.97% churn rate**.
- **Action:** Offer a targeted 10% discount or free streaming perk at month 3 to convert Month-to-Month subscribers into a 1-year agreement.

### Insight 2: The First-Year Onboarding Cliff (Tenure 0–12 Months)
- Customers in their first 12 months churned at **63.92%**, compared to **28.77% for customers with 48+ months of tenure**.
- **Action:** Implement an automated onboarding check-in at Day 30 and Day 90 to ensure services are operating smoothly before frustration builds.

### Insight 3: Payment Friction (Electronic Check vs Auto-Pay)
- Electronic check users churned at **65.97%**, while bank transfer and credit card auto-pay churned at ~36%. Manual payment methods trigger monthly decision fatigue.
- **Action:** Provide a one-time $10 bill credit for enrolling in Auto-Pay, removing monthly payment friction.
