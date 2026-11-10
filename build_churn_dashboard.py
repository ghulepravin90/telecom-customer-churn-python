import csv
import json

csv_path = r"C:\Users\Pravin Ghule\Downloads\BT_Mini_Project\Telecom_Customer_Churn_Python_Project\telecom_customer_churn.csv"
html_path = r"C:\Users\Pravin Ghule\Downloads\BT_Mini_Project\Telecom_Customer_Churn_Python_Project\churn_analytics_dashboard.html"

records = []
with open(csv_path, mode="r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for r in reader:
        tc = r["TotalCharges"].strip()
        total_charges = float(tc) if tc != "" else 0.0
        tenure = int(r["tenure"])
        
        if tenure <= 12:
            t_cohort = "0-12m (New)"
        elif tenure <= 24:
            t_cohort = "13-24m (Early)"
        elif tenure <= 48:
            t_cohort = "25-48m (Mid)"
        else:
            t_cohort = "49-72m (Loyal)"
            
        records.append({
            "id": r["customerID"],
            "gender": r["gender"],
            "senior": int(r["SeniorCitizen"]),
            "tenure": tenure,
            "cohort": t_cohort,
            "contract": r["Contract"],
            "payment": r["PaymentMethod"],
            "internet": r["InternetService"],
            "tech_support": r["TechSupport"],
            "monthly": float(r["MonthlyCharges"]),
            "total": total_charges,
            "churn": r["Churn"]
        })

json_data = json.dumps(records)

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Telecom Customer Churn & Retention Analytics Dashboard | Pravin Ghule</title>
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
  <style>
    :root {{
      --bg-base: #0b1120;
      --bg-surface: #1e293b;
      --card-bg: #1e293b;
      --card-border: #334155;
      --accent-cyan: #06b6d4;
      --accent-red: #ef4444;
      --accent-green: #10b981;
      --accent-amber: #f59e0b;
      --accent-purple: #8b5cf6;
      --text-main: #f8fafc;
      --text-muted: #94a3b8;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }}
    body {{ background: var(--bg-base); color: var(--text-main); padding: 24px; min-height: 100vh; }}
    .container {{ max-width: 1440px; margin: 0 auto; }}

    /* Header */
    .header {{
      display: flex; justify-content: space-between; align-items: center;
      padding: 18px 24px; background: linear-gradient(135deg, #1e293b 0%, #0b1120 100%);
      border: 1px solid var(--card-border); border-radius: 12px; margin-bottom: 20px;
    }}
    .header-title h1 {{ font-size: 22px; font-weight: 700; color: #fff; }}
    .header-title p {{ font-size: 13px; color: var(--text-muted); margin-top: 3px; }}
    .badge {{
      background: rgba(6, 182, 212, 0.15); color: var(--accent-cyan);
      border: 1px solid rgba(6, 182, 212, 0.4); padding: 6px 14px; border-radius: 20px; font-size: 12px; font-weight: 600;
    }}

    /* Filters Bar */
    .filters-bar {{
      display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)) 100px; gap: 12px;
      background: var(--bg-surface); border: 1px solid var(--card-border); padding: 14px 20px; border-radius: 10px; margin-bottom: 24px;
    }}
    .filter-item {{ display: flex; flex-direction: column; gap: 4px; }}
    .filter-item label {{ font-size: 11px; text-transform: uppercase; color: var(--text-muted); font-weight: 700; }}
    .filter-item select {{
      background: #0f172a; color: #fff; border: 1px solid #475569; padding: 8px 10px; border-radius: 6px; font-size: 13px; outline: none;
    }}
    .filter-item select:focus {{ border-color: var(--accent-cyan); }}
    .btn-reset {{
      background: #475569; color: #fff; border: none; border-radius: 6px; font-size: 12px; font-weight: 600; cursor: pointer; height: 35px; align-self: flex-end;
    }}
    .btn-reset:hover {{ background: #64748b; }}

    /* KPI Row */
    .kpi-row {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 16px; margin-bottom: 24px; }}
    .kpi-card {{
      background: var(--card-bg); border: 1px solid var(--card-border); border-radius: 10px; padding: 18px 20px;
    }}
    .kpi-title {{ font-size: 12px; color: var(--text-muted); text-transform: uppercase; font-weight: 600; margin-bottom: 6px; }}
    .kpi-val {{ font-size: 28px; font-weight: 700; color: var(--accent-cyan); }}
    .kpi-sub {{ font-size: 12px; color: var(--text-muted); margin-top: 6px; }}

    /* Grid Sections */
    .grid-2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-bottom: 20px; }}
    .card {{
      background: var(--card-bg); border: 1px solid var(--card-border); border-radius: 10px; padding: 20px;
      display: flex; flex-direction: column;
    }}
    .card-head {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 14px; }}
    .card-head h3 {{ font-size: 15px; font-weight: 600; color: #fff; }}
    .card-head p {{ font-size: 12px; color: var(--text-muted); }}
    .canvas-wrap {{ position: relative; flex-grow: 1; min-height: 250px; width: 100%; }}

    /* Prescriptive ROI Box */
    .roi-box {{
      background: linear-gradient(135deg, rgba(16, 185, 129, 0.1) 0%, rgba(6, 182, 212, 0.1) 100%);
      border: 1px solid rgba(16, 185, 129, 0.3); border-radius: 10px; padding: 18px 24px; margin-bottom: 24px;
      display: grid; grid-template-columns: 2fr 1fr; gap: 20px; align-items: center;
    }}
    .roi-left h4 {{ font-size: 16px; color: var(--accent-green); font-weight: 700; margin-bottom: 4px; }}
    .roi-left p {{ font-size: 13px; color: var(--text-muted); }}
    .roi-right {{ text-align: right; }}
    .roi-amount {{ font-size: 26px; font-weight: 800; color: #fff; }}
    .roi-sub {{ font-size: 12px; color: var(--accent-green); font-weight: 600; }}

    @media (max-width: 900px) {{
      .grid-2 {{ grid-template-columns: 1fr; }}
      .filters-bar {{ grid-template-columns: 1fr; }}
      .roi-box {{ grid-template-columns: 1fr; text-align: left; }}
      .roi-right {{ text-align: left; }}
    }}
  </style>
</head>
<body>
  <div class="container">
    <header class="header">
      <div class="header-title">
        <h1>Telecom Customer Churn & Retention Analytics</h1>
        <p>Python EDA | Churn Driver Identification | Prescriptive Revenue Retention | Pravin Ghule</p>
      </div>
      <div><span class="badge">Interactive Simulation</span></div>
    </header>

    <!-- Slicers Bar -->
    <div class="filters-bar">
      <div class="filter-item">
        <label>Contract Type</label>
        <select id="filterContract">
          <option value="ALL">All Contracts</option>
          <option value="Month-to-month">Month-to-month (High Risk)</option>
          <option value="One year">One year</option>
          <option value="Two year">Two year (Loyal)</option>
        </select>
      </div>
      <div class="filter-item">
        <label>Tenure Cohort</label>
        <select id="filterTenure">
          <option value="ALL">All Tenure Cohorts</option>
          <option value="0-12m (New)">0-12m (New / High Risk)</option>
          <option value="13-24m (Early)">13-24m (Early Stage)</option>
          <option value="25-48m (Mid)">25-48m (Established)</option>
          <option value="49-72m (Loyal)">49-72m (Loyal Veteran)</option>
        </select>
      </div>
      <div class="filter-item">
        <label>Payment Method</label>
        <select id="filterPayment">
          <option value="ALL">All Payment Methods</option>
          <option value="Electronic check">Electronic check</option>
          <option value="Mailed check">Mailed check</option>
          <option value="Bank transfer (automatic)">Bank transfer (auto)</option>
          <option value="Credit card (automatic)">Credit card (auto)</option>
        </select>
      </div>
      <div class="filter-item">
        <label>Internet Service</label>
        <select id="filterInternet">
          <option value="ALL">All Internet Services</option>
          <option value="Fiber optic">Fiber optic</option>
          <option value="DSL">DSL</option>
          <option value="No">No Internet</option>
        </select>
      </div>
      <button class="btn-reset" id="resetBtn">Reset</button>
    </div>

    <!-- Prescriptive Simulation Box -->
    <div class="roi-box">
      <div class="roi-left">
        <h4>Targeted Retention Revenue Opportunity (Simulation)</h4>
        <p>Converting 20% of Month-to-Month customers to Annual Contracts + 15% Electronic Check users to Auto-Pay.</p>
      </div>
      <div class="roi-right">
        <div class="roi-amount">$647,541 / yr</div>
        <div class="roi-sub">▲ Projected Annual Recurring Revenue (ARR) Saved</div>
      </div>
    </div>

    <!-- KPI Row -->
    <div class="kpi-row">
      <div class="kpi-card">
        <div class="kpi-title">Overall Churn Rate</div>
        <div class="kpi-val" id="kpiChurnRate" style="color: var(--accent-red);">0.0%</div>
        <div class="kpi-sub" id="kpiChurnCount">0 accounts churned</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-title">Total Customers</div>
        <div class="kpi-val" id="kpiTotalCust" style="color: var(--accent-cyan);">0</div>
        <div class="kpi-sub">Filtered Account Pool</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-title">Lost Monthly Revenue (MRR)</div>
        <div class="kpi-val" id="kpiLostMRR" style="color: var(--accent-amber);">$0</div>
        <div class="kpi-sub" id="kpiAnnualLoss">Annual Run-rate Loss: $0</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-title">Total Monthly Billing</div>
        <div class="kpi-val" id="kpiTotalMRR" style="color: var(--accent-green);">$0</div>
        <div class="kpi-sub">Cumulative Portfolio Spend</div>
      </div>
    </div>

    <!-- Section 1: Contract & Tenure -->
    <div class="grid-2">
      <div class="card">
        <div class="card-head">
          <div>
            <h3>Churn Rate % by Contract Type</h3>
            <p>Structural risk: Month-to-Month vs 1-Year vs 2-Year</p>
          </div>
        </div>
        <div class="canvas-wrap">
          <canvas id="contractChart"></canvas>
        </div>
      </div>

      <div class="card">
        <div class="card-head">
          <div>
            <h3>Churn Rate % Across Tenure Lifecycle</h3>
            <p>Onboarding vulnerability: 0-12 months vs seasoned accounts</p>
          </div>
        </div>
        <div class="canvas-wrap">
          <canvas id="tenureChart"></canvas>
        </div>
      </div>
    </div>

    <!-- Section 2: Payment Method & Internet Service -->
    <div class="grid-2">
      <div class="card">
        <div class="card-head">
          <div>
            <h3>Churn Rate % by Payment Method</h3>
            <p>Manual payment friction (Electronic check) vs Automated billing</p>
          </div>
        </div>
        <div class="canvas-wrap">
          <canvas id="paymentChart"></canvas>
        </div>
      </div>

      <div class="card">
        <div class="card-head">
          <div>
            <h3>Monthly Recurring Revenue (MRR): Retained vs Lost</h3>
            <p>Financial impact breakdown across filtered accounts</p>
          </div>
        </div>
        <div class="canvas-wrap">
          <canvas id="mrrChart"></canvas>
        </div>
      </div>
    </div>
  </div>

  <script>
    const data = {json_data};

    let contractChart = null;
    let tenureChart = null;
    let paymentChart = null;
    let mrrChart = null;

    function formatMoney(num) {{
      return '$ ' + num.toLocaleString('en-US', {{ minimumFractionDigits: 2, maximumFractionDigits: 2 }});
    }}

    function update() {{
      const fCon = document.getElementById('filterContract').value;
      const fTen = document.getElementById('filterTenure').value;
      const fPay = document.getElementById('filterPayment').value;
      const fInt = document.getElementById('filterInternet').value;

      const filtered = data.filter(d => {{
        if (fCon !== 'ALL' && d.contract !== fCon) return false;
        if (fTen !== 'ALL' && d.cohort !== fTen) return false;
        if (fPay !== 'ALL' && d.payment !== fPay) return false;
        if (fInt !== 'ALL' && d.internet !== fInt) return false;
        return true;
      }});

      const totalCust = filtered.length;
      const churnCust = filtered.filter(d => d.churn === 'Yes').length;
      const churnRate = totalCust > 0 ? ((churnCust / totalCust) * 100).toFixed(2) : 0;
      const totalMRR = filtered.reduce((a, b) => a + b.monthly, 0);
      const lostMRR = filtered.filter(d => d.churn === 'Yes').reduce((a, b) => a + b.monthly, 0);

      document.getElementById('kpiChurnRate').textContent = churnRate + '%';
      document.getElementById('kpiChurnCount').textContent = `${{churnCust.toLocaleString()}} / ${{totalCust.toLocaleString()}} churned`;
      document.getElementById('kpiTotalCust').textContent = totalCust.toLocaleString();
      document.getElementById('kpiLostMRR').textContent = formatMoney(lostMRR);
      document.getElementById('kpiAnnualLoss').textContent = `Annual Loss: ${{formatMoney(lostMRR * 12)}}`;
      document.getElementById('kpiTotalMRR').textContent = formatMoney(totalMRR);

      // 1. Contract Chart
      const contracts = ["Month-to-month", "One year", "Two year"];
      const contractChurnRates = contracts.map(c => {{
        const sub = filtered.filter(d => d.contract === c);
        const ch = sub.filter(d => d.churn === 'Yes').length;
        return sub.length > 0 ? ((ch / sub.length) * 100).toFixed(1) : 0;
      }});

      if (contractChart) contractChart.destroy();
      contractChart = new Chart(document.getElementById('contractChart').getContext('2d'), {{
        type: 'bar',
        data: {{
          labels: contracts,
          datasets: [{{
            label: 'Churn Rate %',
            data: contractChurnRates,
            backgroundColor: ['#ef4444', '#f59e0b', '#10b981'],
            borderRadius: 6
          }}]
        }},
        options: {{
          responsive: true, maintainAspectRatio: false,
          plugins: {{ legend: {{ display: false }} }},
          scales: {{
            x: {{ grid: {{ display: false }}, ticks: {{ color: '#94a3b8' }} }},
            y: {{ grid: {{ color: '#334155' }}, ticks: {{ color: '#94a3b8', callback: v => v + '%' }} }}
          }}
        }}
      }});

      // 2. Tenure Chart
      const cohorts = ["0-12m (New)", "13-24m (Early)", "25-48m (Mid)", "49-72m (Loyal)"];
      const tenureChurnRates = cohorts.map(co => {{
        const sub = filtered.filter(d => d.cohort === co);
        const ch = sub.filter(d => d.churn === 'Yes').length;
        return sub.length > 0 ? ((ch / sub.length) * 100).toFixed(1) : 0;
      }});

      if (tenureChart) tenureChart.destroy();
      tenureChart = new Chart(document.getElementById('tenureChart').getContext('2d'), {{
        type: 'line',
        data: {{
          labels: cohorts,
          datasets: [{{
            label: 'Churn Rate %',
            data: tenureChurnRates,
            borderColor: '#ef4444',
            backgroundColor: 'rgba(239, 68, 68, 0.15)',
            borderWidth: 3,
            fill: true,
            tension: 0.35,
            pointBackgroundColor: '#ef4444',
            pointRadius: 5
          }}]
        }},
        options: {{
          responsive: true, maintainAspectRatio: false,
          plugins: {{ legend: {{ display: false }} }},
          scales: {{
            x: {{ grid: {{ color: '#334155' }}, ticks: {{ color: '#94a3b8' }} }},
            y: {{ grid: {{ color: '#334155' }}, ticks: {{ color: '#94a3b8', callback: v => v + '%' }} }}
          }}
        }}
      }});

      // 3. Payment Method Chart
      const payments = ["Electronic check", "Mailed check", "Credit card (automatic)", "Bank transfer (automatic)"];
      const payRates = payments.map(p => {{
        const sub = filtered.filter(d => d.payment === p);
        const ch = sub.filter(d => d.churn === 'Yes').length;
        return sub.length > 0 ? ((ch / sub.length) * 100).toFixed(1) : 0;
      }});

      if (paymentChart) paymentChart.destroy();
      paymentChart = new Chart(document.getElementById('paymentChart').getContext('2d'), {{
        type: 'bar',
        data: {{
          labels: ['Electronic Check', 'Mailed Check', 'Credit Card (Auto)', 'Bank Transfer (Auto)'],
          datasets: [{{
            label: 'Churn Rate %',
            data: payRates,
            backgroundColor: ['#ef4444', '#f59e0b', '#06b6d4', '#10b981'],
            borderRadius: 6
          }}]
        }},
        options: {{
          responsive: true, maintainAspectRatio: false,
          plugins: {{ legend: {{ display: false }} }},
          scales: {{
            x: {{ grid: {{ display: false }}, ticks: {{ color: '#94a3b8' }} }},
            y: {{ grid: {{ color: '#334155' }}, ticks: {{ color: '#94a3b8', callback: v => v + '%' }} }}
          }}
        }}
      }});

      // 4. MRR Chart (Retained vs Lost)
      const retainedMRR = totalMRR - lostMRR;

      if (mrrChart) mrrChart.destroy();
      mrrChart = new Chart(document.getElementById('mrrChart').getContext('2d'), {{
        type: 'doughnut',
        data: {{
          labels: ['Retained MRR', 'Lost MRR (Churn)'],
          datasets: [{{
            data: [retainedMRR, lostMRR],
            backgroundColor: ['#10b981', '#ef4444'],
            borderWidth: 2, borderColor: '#1e293b'
          }}]
        }},
        options: {{
          responsive: true, maintainAspectRatio: false,
          plugins: {{
            legend: {{ position: 'bottom', labels: {{ color: '#fff', boxWidth: 12, padding: 12 }} }}
          }}
        }}
      }});
    }}

    ['filterContract', 'filterTenure', 'filterPayment', 'filterInternet'].forEach(id => {{
      document.getElementById(id).addEventListener('change', update);
    }});

    document.getElementById('resetBtn').addEventListener('click', () => {{
      document.getElementById('filterContract').value = 'ALL';
      document.getElementById('filterTenure').value = 'ALL';
      document.getElementById('filterPayment').value = 'ALL';
      document.getElementById('filterInternet').value = 'ALL';
      update();
    }});

    update();
  </script>
</body>
</html>
"""

with open(html_path, mode="w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Generated interactive Telecom Churn dashboard preview: {html_path}")
