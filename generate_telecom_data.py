import csv
import random

random.seed(42)

csv_path = r"C:\Users\Pravin Ghule\Downloads\BT_Mini_Project\Telecom_Customer_Churn_Python_Project\telecom_customer_churn.csv"

total_records = 7043
records = []

contracts = ["Month-to-month", "One year", "Two year"]
contract_weights = [0.55, 0.21, 0.24]

payment_methods = [
    "Electronic check",
    "Mailed check",
    "Bank transfer (automatic)",
    "Credit card (automatic)"
]

internet_services = ["Fiber optic", "DSL", "No"]
internet_weights = [0.44, 0.34, 0.22]

for i in range(1, total_records + 1):
    # Customer ID (e.g. 7590-VHVEG)
    prefix = f"{random.randint(1000, 9999)}"
    suffix = "".join(random.choices("ABCDEFGHIJKLMNOPQRSTUVWXYZ", k=5))
    cust_id = f"{prefix}-{suffix}"

    gender = random.choice(["Female", "Male"])
    senior = random.choices([0, 1], weights=[0.84, 0.16])[0]
    partner = random.choice(["Yes", "No"])
    dependents = "Yes" if partner == "Yes" and random.random() < 0.50 else "No"

    # Tenure: 0 to 72 months
    # 11 new customers have tenure = 0 (industry standard for missing TotalCharges)
    if i <= 11:
        tenure = 0
    else:
        # Bimodal: many short-term (1-12m) and many long-term (60-72m)
        if random.random() < 0.35:
            tenure = random.randint(1, 12)
        elif random.random() < 0.65:
            tenure = random.randint(13, 50)
        else:
            tenure = random.randint(51, 72)

    phone_service = random.choices(["Yes", "No"], weights=[0.90, 0.10])[0]
    if phone_service == "Yes":
        multiple_lines = random.choices(["Yes", "No"], weights=[0.42, 0.58])[0]
    else:
        multiple_lines = "No phone service"

    internet = random.choices(internet_services, weights=internet_weights)[0]
    if internet != "No":
        online_security = random.choices(["Yes", "No"], weights=[0.38, 0.62])[0]
        online_backup = random.choices(["Yes", "No"], weights=[0.44, 0.56])[0]
        device_protection = random.choices(["Yes", "No"], weights=[0.44, 0.56])[0]
        tech_support = random.choices(["Yes", "No"], weights=[0.37, 0.63])[0]
        streaming_tv = random.choices(["Yes", "No"], weights=[0.50, 0.50])[0]
        streaming_movies = random.choices(["Yes", "No"], weights=[0.50, 0.50])[0]
    else:
        online_security = "No internet service"
        online_backup = "No internet service"
        device_protection = "No internet service"
        tech_support = "No internet service"
        streaming_tv = "No internet service"
        streaming_movies = "No internet service"

    contract = random.choices(contracts, weights=contract_weights)[0]
    paperless = random.choices(["Yes", "No"], weights=[0.59, 0.41])[0]

    # Electronic check correlated with month-to-month
    if contract == "Month-to-month":
        payment = random.choices(payment_methods, weights=[0.52, 0.18, 0.15, 0.15])[0]
    else:
        payment = random.choices(payment_methods, weights=[0.14, 0.20, 0.33, 0.33])[0]

    # Monthly Charges based on services
    base_charge = 20.0
    if phone_service == "Yes":
        base_charge += 5.0
    if multiple_lines == "Yes":
        base_charge += 10.0
    if internet == "DSL":
        base_charge += 25.0
    elif internet == "Fiber optic":
        base_charge += 45.0
    if online_security == "Yes":
        base_charge += 5.0
    if online_backup == "Yes":
        base_charge += 5.0
    if device_protection == "Yes":
        base_charge += 5.0
    if tech_support == "Yes":
        base_charge += 5.0
    if streaming_tv == "Yes":
        base_charge += 9.0
    if streaming_movies == "Yes":
        base_charge += 9.0

    monthly_charges = round(base_charge + random.uniform(-3.5, 3.5), 2)

    # Total Charges
    if tenure == 0:
        total_charges_str = " " # Blank whitespace (to test data cleaning pipeline!)
    else:
        total_charges = round(monthly_charges * tenure + random.uniform(-10.0, 10.0), 2)
        total_charges_str = f"{max(total_charges, monthly_charges):.2f}"

    # Churn probability modeling (Data Science / Behavioral drivers)
    churn_score = 0.05
    if contract == "Month-to-month":
        churn_score += 0.35
    elif contract == "One year":
        churn_score += 0.08
    else:
        churn_score -= 0.03

    if tenure <= 12:
        churn_score += 0.25
    elif tenure <= 24:
        churn_score += 0.10
    elif tenure > 48:
        churn_score -= 0.15

    if payment == "Electronic check":
        churn_score += 0.18

    if internet == "Fiber optic":
        churn_score += 0.12

    if tech_support == "No":
        churn_score += 0.10
    elif tech_support == "Yes":
        churn_score -= 0.10

    if online_security == "No":
        churn_score += 0.08

    if senior == 1:
        churn_score += 0.06

    if dependents == "Yes":
        churn_score -= 0.08

    churn_prob = max(min(churn_score, 0.88), 0.02)
    churn = "Yes" if random.random() < churn_prob else "No"

    records.append({
        "customerID": cust_id,
        "gender": gender,
        "SeniorCitizen": senior,
        "Partner": partner,
        "Dependents": dependents,
        "tenure": tenure,
        "PhoneService": phone_service,
        "MultipleLines": multiple_lines,
        "InternetService": internet,
        "OnlineSecurity": online_security,
        "OnlineBackup": online_backup,
        "DeviceProtection": device_protection,
        "TechSupport": tech_support,
        "StreamingTV": streaming_tv,
        "StreamingMovies": streaming_movies,
        "Contract": contract,
        "PaperlessBilling": paperless,
        "PaymentMethod": payment,
        "MonthlyCharges": monthly_charges,
        "TotalCharges": total_charges_str,
        "Churn": churn
    })

fieldnames = list(records[0].keys())

with open(csv_path, mode="w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(records)

print(f"Generated {len(records)} Telecom Customer records to: {csv_path}")
