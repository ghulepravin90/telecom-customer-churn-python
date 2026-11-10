import csv
import math
import os

csv_path = r"C:\Users\Pravin Ghule\Downloads\BT_Mini_Project\Telecom_Customer_Churn_Python_Project\telecom_customer_churn.csv"

print("=" * 85)
print("TELECOM CUSTOMER CHURN: EXPLORATORY DATA ANALYSIS & RETENTION STRATEGY")
print("Author: Pravin Ghule | Data Analytics Portfolio")
print("=" * 85)

# Step 1: Ingestion & Data Cleaning
raw_rows = []
with open(csv_path, mode="r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for r in reader:
        raw_rows.append(r)

total_count = len(raw_rows)
print(f"\n[1] DATA INGESTION: Loaded {total_count:,} telecom customer records.")

cleaned_data = []
blank_total_charges = 0

for r in raw_rows:
    # Handle TotalCharges missing/whitespace values
    raw_tc = r["TotalCharges"].strip()
    if raw_tc == "":
        blank_total_charges += 1
        total_charges = 0.0 # Tenure = 0, new customer
    else:
        total_charges = float(raw_tc)

    monthly_charges = float(r["MonthlyCharges"])
    tenure = int(r["tenure"])

    # Feature Engineering: Tenure Cohorts
    if tenure <= 12:
        tenure_cohort = "0 - 12 Months (New/High Risk)"
    elif tenure <= 24:
        tenure_cohort = "13 - 24 Months (Early Stage)"
    elif tenure <= 48:
        tenure_cohort = "25 - 48 Months (Established)"
    else:
        tenure_cohort = "49 - 72 Months (Loyal Veteran)"

    # Feature Engineering: Payment Category (Automatic vs Manual)
    if "automatic" in r["PaymentMethod"].lower():
        payment_type = "Automatic (Bank/Card)"
    else:
        payment_type = "Manual (Electronic/Mailed Check)"

    # Feature Engineering: Monthly Charges Tier
    if monthly_charges < 35.0:
        charge_tier = "Budget (< $35)"
    elif monthly_charges <= 70.0:
        charge_tier = "Mid-Tier ($35 - $70)"
    else:
        charge_tier = "High-Tier (> $70)"

    # Feature Engineering: Tech Protection Bundle Count
    tech_services = [r["OnlineSecurity"], r["OnlineBackup"], r["DeviceProtection"], r["TechSupport"]]
    protection_count = sum(1 for s in tech_services if s == "Yes")

    cleaned_data.append({
        "customerID": r["customerID"],
        "gender": r["gender"],
        "SeniorCitizen": int(r["SeniorCitizen"]),
        "Partner": r["Partner"],
        "Dependents": r["Dependents"],
        "tenure": tenure,
        "tenure_cohort": tenure_cohort,
        "PhoneService": r["PhoneService"],
        "MultipleLines": r["MultipleLines"],
        "InternetService": r["InternetService"],
        "OnlineSecurity": r["OnlineSecurity"],
        "OnlineBackup": r["OnlineBackup"],
        "DeviceProtection": r["DeviceProtection"],
        "TechSupport": r["TechSupport"],
        "StreamingTV": r["StreamingTV"],
        "StreamingMovies": r["StreamingMovies"],
        "Contract": r["Contract"],
        "PaperlessBilling": r["PaperlessBilling"],
        "PaymentMethod": r["PaymentMethod"],
        "PaymentType": payment_type,
        "MonthlyCharges": monthly_charges,
        "ChargeTier": charge_tier,
        "TotalCharges": total_charges,
        "ProtectionCount": protection_count,
        "Churn": r["Churn"],
        "Churn_Num": 1 if r["Churn"] == "Yes" else 0
    })

print(f"[2] DATA CLEANING: Fixed {blank_total_charges} blank TotalCharges (imputed $0.0 for new tenure=0 customers).")
print(f"[3] FEATURE ENGINEERING: Created 'tenure_cohort', 'PaymentType', 'ChargeTier', and 'ProtectionCount'.")

# Helper function to compute churn statistics by segment
def compute_churn_stats(data_subset, group_field):
    grouped = {}
    for d in data_subset:
        key = d[group_field]
        if key not in grouped:
            grouped[key] = {"total": 0, "churn": 0, "mrr": 0.0, "churn_mrr": 0.0}
        grouped[key]["total"] += 1
        grouped[key]["mrr"] += d["MonthlyCharges"]
        if d["Churn"] == "Yes":
            grouped[key]["churn"] += 1
            grouped[key]["churn_mrr"] += d["MonthlyCharges"]
    return grouped

def print_table(title, grouped_dict, label_col="Segment"):
    print(f"\n>>> {title}:")
    header = f"{label_col:<35} | {'Total Cust':<12} | {'Churn Cust':<12} | {'Churn Rate %':<14} | {'Total MRR ($)':<16} | {'Lost MRR ($)':<16}"
    print("-" * len(header))
    print(header)
    print("-" * len(header))
    for k, v in sorted(grouped_dict.items(), key=lambda x: (x[1]["churn"] / x[1]["total"]), reverse=True):
        rate = (v["churn"] / v["total"]) * 100.0
        print(f"{k:<35} | {v['total']:<12,d} | {v['churn']:<12,d} | {rate:<14.2f}% | ${v['mrr']:<15,.2f} | ${v['churn_mrr']:<15,.2f}")

# 1. Executive Summary: Macro Churn Rate & MRR Loss
total_churned = sum(1 for d in cleaned_data if d["Churn"] == "Yes")
total_retained = total_count - total_churned
churn_rate = (total_churned / total_count) * 100.0

total_mrr = sum(d["MonthlyCharges"] for d in cleaned_data)
lost_mrr = sum(d["MonthlyCharges"] for d in cleaned_data if d["Churn"] == "Yes")
annual_lost_arr = lost_mrr * 12

print("\n" + "=" * 85)
print("EXECUTIVE MACRO KPI SUMMARY:")
print("=" * 85)
print(f"Total Customer Base       : {total_count:,} accounts")
print(f"Active Retained Customers : {total_retained:,} accounts ({100 - churn_rate:.2f}%)")
print(f"Churned Customers         : {total_churned:,} accounts ({churn_rate:.2f}%)")
print(f"Total Monthly Revenue     : ${total_mrr:,.2f} / month")
print(f"Lost Monthly Revenue (MRR): ${lost_mrr:,.2f} / month")
print(f"Annualized Run-Rate Loss  : ${annual_lost_arr:,.2f} / year")

# 2. Churn Drivers Analysis
print_table("1. CHURN ACROSS CONTRACT TYPES (Top Structural Driver)", compute_churn_stats(cleaned_data, "Contract"), "Contract Type")
print_table("2. CHURN ACROSS TENURE COHORTS (Customer Lifecycle Risk)", compute_churn_stats(cleaned_data, "tenure_cohort"), "Tenure Cohort")
print_table("3. CHURN ACROSS PAYMENT METHODS (Friction vs Automation)", compute_churn_stats(cleaned_data, "PaymentMethod"), "Payment Method")
print_table("4. CHURN ACROSS INTERNET SERVICE (Tech Infrastructure)", compute_churn_stats(cleaned_data, "InternetService"), "Internet Service")
print_table("5. CHURN ACROSS TECH SUPPORT COVERAGE", compute_churn_stats(cleaned_data, "TechSupport"), "Tech Support Status")
print_table("6. CHURN ACROSS MONTHLY BILLING TIERS", compute_churn_stats(cleaned_data, "ChargeTier"), "Monthly Billing Tier")

# 3. Prescriptive Analytics: Financial Retention Impact Model
print("\n" + "=" * 85)
print("PRESCRIPTIVE RETENTION IMPACT SIMULATION (ROI MODEL)")
print("=" * 85)

m2m_churn_mrr = sum(d["MonthlyCharges"] for d in cleaned_data if d["Contract"] == "Month-to-month" and d["Churn"] == "Yes")
echeck_churn_mrr = sum(d["MonthlyCharges"] for d in cleaned_data if d["PaymentMethod"] == "Electronic check" and d["Churn"] == "Yes")

# Scenario A: Retain 20% of Month-to-Month churners by converting them to 1-Year Contract
saved_mrr_a = m2m_churn_mrr * 0.20
saved_arr_a = saved_mrr_a * 12

# Scenario B: Incentive for switching Electronic Check users to Auto-Pay (Save 15% of e-check churn)
saved_mrr_b = echeck_churn_mrr * 0.15
saved_arr_b = saved_mrr_b * 12

print("Scenario A: Contract Optimization Campaign")
print(f"• If a targeted 10% annual contract incentive retains just 20% of Month-to-Month churners:")
print(f"  --> Monthly Revenue Saved: ${saved_mrr_a:,.2f} / month")
print(f"  --> Annual Revenue Saved : ${saved_arr_a:,.2f} / year")
print()
print("Scenario B: Auto-Pay Adoption Campaign")
print(f"• If a $5 bill credit converts Electronic Check users to Auto-Pay, reducing e-check churn by 15%:")
print(f"  --> Monthly Revenue Saved: ${saved_mrr_b:,.2f} / month")
print(f"  --> Annual Revenue Saved : ${saved_arr_b:,.2f} / year")
print()
print(f"COMBINED REVENUE RETENTION IMPACT: ${saved_arr_a + saved_arr_b:,.2f} / year")
print("=" * 85)
