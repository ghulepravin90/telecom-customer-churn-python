import json

nb_path = r"C:\Users\Pravin Ghule\Downloads\BT_Mini_Project\Telecom_Customer_Churn_Python_Project\telecom_customer_churn_analysis.ipynb"

cells = [
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "# 📱 Telecom Customer Churn & Retention Analytics\n",
            "**Author:** Pravin Ghule | Pune, India  \n",
            "**Tools:** Python (Pandas, NumPy, Matplotlib, Seaborn)  \n",
            "**Objective:** Analyze customer churn drivers, evaluate lifecycle risk across contract and payment methods, and model revenue retention ROI."
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 1. Environment Setup & Data Ingestion"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": 1,
        "metadata": {},
        "outputs": [],
        "source": [
            "import pandas as pd\n",
            "import numpy as np\n",
            "import matplotlib.pyplot as plt\n",
            "import seaborn as sns\n",
            "\n",
            "# Visual styling settings\n",
            "sns.set_theme(style='darkgrid')\n",
            "plt.rcParams['figure.figsize'] = (10, 6)\n",
            "\n",
            "# Load dataset\n",
            "df = pd.read_csv('telecom_customer_churn.csv')\n",
            "print(f'Dataset Shape: {df.shape[0]} rows, {df.shape[1]} columns')\n",
            "df.head()"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 2. Data Cleaning & Preprocessing\n",
            "- Check for nulls and whitespace strings in `TotalCharges`.\n",
            "- Convert `TotalCharges` to float, imputing 0.0 for new customers (`tenure == 0`).\n",
            "- Create binary churn flag `Churn_Numeric` for statistical aggregations."
        ]
    },
    {
        "cell_type": "code",
        "execution_count": 2,
        "metadata": {},
        "outputs": [],
        "source": [
            "# Fix blank whitespace in TotalCharges\n",
            "df['TotalCharges'] = pd.to_numeric(df['TotalCharges'].astype(str).str.strip(), errors='coerce')\n",
            "df['TotalCharges'] = df['TotalCharges'].fillna(0.0)\n",
            "\n",
            "# Create binary numerical target\n",
            "df['Churn_Numeric'] = (df['Churn'] == 'Yes').astype(int)\n",
            "\n",
            "# Feature Engineering: Tenure Cohorts\n",
            "def get_cohort(t):\n",
            "    if t <= 12: return '0-12m (New)'\n",
            "    elif t <= 24: return '13-24m (Early)'\n",
            "    elif t <= 48: return '25-48m (Mid)'\n",
            "    else: return '49-72m (Loyal)'\n",
            "\n",
            "df['TenureCohort'] = df['tenure'].apply(get_cohort)\n",
            "print('Data Cleaning & Feature Engineering Complete.')"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 3. Macro Churn Metrics & Financial Revenue Loss"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": 3,
        "metadata": {},
        "outputs": [],
        "source": [
            "total_cust = len(df)\n",
            "churn_cust = df['Churn_Numeric'].sum()\n",
            "churn_rate = (churn_cust / total_cust) * 100\n",
            "\n",
            "total_mrr = df['MonthlyCharges'].sum()\n",
            "lost_mrr = df[df['Churn'] == 'Yes']['MonthlyCharges'].sum()\n",
            "annual_arr_loss = lost_mrr * 12\n",
            "\n",
            "print(f'Total Customer Accounts  : {total_cust:,}')\n",
            "print(f'Churned Accounts         : {churn_cust:,} ({churn_rate:.2f}%)')\n",
            "print(f'Monthly Recurring Revenue: ${total_mrr:,.2f}')\n",
            "print(f'Lost MRR to Churn        : ${lost_mrr:,.2f} / month')\n",
            "print(f'Annualized Revenue Loss  : ${annual_arr_loss:,.2f} / year')"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 4. Churn Drivers Analysis: Contract, Tenure & Payment Methods"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": 4,
        "metadata": {},
        "outputs": [],
        "source": [
            "# Churn by Contract Type\n",
            "contract_analysis = df.groupby('Contract').agg(\n",
            "    Total_Customers=('customerID', 'count'),\n",
            "    Churn_Customers=('Churn_Numeric', 'sum'),\n",
            "    Lost_MRR=('MonthlyCharges', lambda x: x[df.loc[x.index, 'Churn'] == 'Yes'].sum())\n",
            ").reset_index()\n",
            "contract_analysis['Churn_Rate_Pct'] = (contract_analysis['Churn_Customers'] / contract_analysis['Total_Customers']) * 100\n",
            "contract_analysis.sort_values(by='Churn_Rate_Pct', ascending=False)"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": 5,
        "metadata": {},
        "outputs": [],
        "source": [
            "# Churn by Payment Method\n",
            "payment_analysis = df.groupby('PaymentMethod').agg(\n",
            "    Total_Customers=('customerID', 'count'),\n",
            "    Churn_Customers=('Churn_Numeric', 'sum')\n",
            ").reset_index()\n",
            "payment_analysis['Churn_Rate_Pct'] = (payment_analysis['Churn_Customers'] / payment_analysis['Total_Customers']) * 100\n",
            "payment_analysis.sort_values(by='Churn_Rate_Pct', ascending=False)"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 5. Prescriptive Retention Strategy & Revenue Saved (ROI Simulation)\n",
            "- **Strategy 1:** Offer a 10% discount to convert Month-to-Month customers to 1-Year Contracts (retains 20% of M2M churners).\n",
            "- **Strategy 2:** Provide a $5 bill credit to switch Electronic Check users to Auto-Pay (retains 15% of e-check churners)."
        ]
    },
    {
        "cell_type": "code",
        "execution_count": 6,
        "metadata": {},
        "outputs": [],
        "source": [
            "m2m_lost_mrr = df[(df['Contract'] == 'Month-to-month') & (df['Churn'] == 'Yes')]['MonthlyCharges'].sum()\n",
            "echeck_lost_mrr = df[(df['PaymentMethod'] == 'Electronic check') & (df['Churn'] == 'Yes')]['MonthlyCharges'].sum()\n",
            "\n",
            "saved_mrr_campaign = (m2m_lost_mrr * 0.20) + (echeck_lost_mrr * 0.15)\n",
            "saved_arr_campaign = saved_mrr_campaign * 12\n",
            "\n",
            "print(f'Projected Monthly Revenue Saved: ${saved_mrr_campaign:,.2f} / month')\n",
            "print(f'Projected Annual ARR Saved     : ${saved_arr_campaign:,.2f} / year')"
        ]
    }
]

notebook = {
    "cells": cells,
    "metadata": {
        "language_info": {
            "name": "python",
            "version": "3.10"
        }
    },
    "nbformat": 4,
    "nbformat_minor": 4
}

with open(nb_path, "w", encoding="utf-8") as f:
    json.dump(notebook, f, indent=2)

print(f"Generated clean Jupyter Notebook at: {nb_path}")
