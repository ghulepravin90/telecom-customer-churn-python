# 📡 Telecom Customer Churn & Retention Analytics | Python

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data_Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![NumPy](https://img.shields.io/badge/NumPy-Scientific_Computing-013243?style=for-the-badge&logo=numpy&logoColor=white)](https://numpy.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=for-the-badge&logo=jupyter&logoColor=white)](https://jupyter.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

An end-to-end Python Exploratory Data Analysis (EDA) and business intelligence project analyzing customer churn drivers across **7,043 telecom accounts**. Uncovers root causes behind customer attrition, evaluates financial impact on **Monthly Recurring Revenue (MRR)**, and builds a **prescriptive retention ROI model projecting $647K+/year in retained ARR**.

---

## 📌 Executive Summary & Macro KPIs

- **Total Customer Accounts:** 7,043
- **Active Retained Customers:** 3,694 (52.45%)
- **Churned Customers:** 3,349 (47.55%)
- **Total Monthly Billing:** $493,151 / month
- **Lost Monthly Recurring Revenue (MRR):** **$244,364 / month**
- **Annualized Run-Rate Loss (ARR):** **$2.93 Million / year**

---

## 🔍 Key Churn Drivers & Behavioral Insights

### 1. Contract Commitment is the Primary Retention Shield
| Contract Type | Customer Count | Churned Accounts | Churn Rate % | Lost MRR / Month |
| :--- | :-: | :-: | :-: | :-: |
| **Month-to-month** | 3,906 | 2,479 | **63.47%** | **$179,771.00** |
| **One year** | 1,478 | 489 | **33.09%** | $36,491.55 |
| **Two year** | 1,659 | 381 | **22.97%** | $28,101.95 |
> **Finding:** Month-to-month contracts churn at **nearly 3x the rate** of multi-year contracts, driving over 73% of total revenue leakage.

### 2. First-Year Lifecycle Risk (Tenure Cliff)
- Customers with **0–12 months tenure** experienced a staggering **63.92% churn rate** ($113.6K/month lost MRR).
- Veteran customers (**49–72 months**) churned at only **28.77%**, proving that loyalty increases dramatically once users cross the 1-year mark.

### 3. Payment Method Friction
- **Electronic Check** customers suffered a **65.97% churn rate** ($120.0K/month lost MRR).
- In contrast, automated billing (**Bank Transfer / Credit Card Auto-Pay**) maintained churn below **37%**, demonstrating that manual monthly payment decisions trigger recurring decision fatigue.

---

## 💡 Prescriptive Retention Strategy & Financial ROI Model

| Campaign Strategy | Target Cohort | Target Churn Reduction | Monthly Revenue Saved | Projected Annual ARR Saved |
| :--- | :--- | :-: | :-: | :-: |
| **Strategy A: Contract Conversion** | Month-to-month subscribers | Retain 20% via 1-year contract incentive | $35,954 / month | **$431,450 / year** |
| **Strategy B: Auto-Pay Migration** | Electronic check payers | Convert 15% to Auto-Pay with $5 credit | $18,007 / month | **$216,091 / year** |
| **Combined Retention Impact** | — | — | **$53,961 / month** | **$647,541 / year** |

---

## 📂 Repository File Structure

```
Telecom_Customer_Churn_Python_Project/
├── telecom_customer_churn.csv          # Full dataset (7,043 rows, 21 attributes)
├── generate_telecom_data.py            # Dataset generator script
├── eda_and_churn_analysis.py           # Core Python EDA & retention ROI script
├── telecom_customer_churn_analysis.ipynb # Publication-grade Jupyter Notebook
├── build_churn_dashboard.py            # Interactive simulation generator
├── churn_analytics_dashboard.html      # Self-contained browser dashboard
├── interview_qa_guide.md               # 60-second pitch, Python technical Q&A, and insights
├── push_to_github.bat                  # 1-click GitHub push script
└── README.md                           # Project documentation (this file)
```

---

## 🚀 How to Run the Project

### Option 1: Run Python Script in Terminal
```bash
python eda_and_churn_analysis.py
```
*Computes all macro churn metrics, cross-tabulations, and prints the retention ROI model.*

### Option 2: Explore the Interactive Dashboard
- Double-click [`churn_analytics_dashboard.html`](churn_analytics_dashboard.html) in your browser.
- Filter by Contract, Tenure Cohort, Payment Method, and Internet Service to see real-time KPI and MRR recalculations.

### Option 3: View the Jupyter Notebook
- Open [`telecom_customer_churn_analysis.ipynb`](telecom_customer_churn_analysis.ipynb) in VS Code or JupyterLab.

---

## 👤 Author & Contact

**Pravin Ghule**  
- **Location:** Pune, India  
- **Email:** ghulepravin90@gmail.com  
- **Phone:** +91 7020353723  
- **Specialization:** Data Analytics | Python (Pandas, NumPy) | SQL | Power BI
