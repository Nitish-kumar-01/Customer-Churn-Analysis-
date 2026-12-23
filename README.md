# Customer Churn Analysis — NexWave Telecommunications

**Live Dashboard:** [customer-churn-analy.streamlit.app](https://customer-churn-analy.streamlit.app/)

![Dashboard](Executive%20Summary.png)

## Project Overview

An end-to-end data analysis project investigating customer churn patterns for a fictional telecom company, NexWave Telecommunications. The project identifies key churn drivers, quantifies revenue at risk, and delivers three data-backed retention recommendations for business stakeholders.

**Tools Used:** Python, Streamlit, Plotly, SQL (PostgreSQL), Power BI  
**Dataset:** IBM Telco Customer Churn — 7,032 cleaned customers, 22 columns (21 original features + `tenure_group`)  
**Project Type:** Exploratory Data Analysis, Business Intelligence, Dashboard Reporting

---

## Business Problem

NexWave is losing 1 in 4 customers every year. With a churn rate of 26.58% and $139,130.85 in monthly revenue at risk, the business needed to understand:
- Who is churning and why?
- Which customer segments are highest risk?
- What actions can reduce churn?

---

## Key Findings

| Finding | Metric |
|---|---|
| Overall churn rate | 26.58% |
| Monthly revenue at risk | $139,130.85 |
| Month-to-month contract churn rate | 42.71% |
| Two year contract churn rate | 2.85% |
| New customer churn rate (0-12 months) | 47.68% |
| Electronic check user churn rate | 45.29% |
| Avg monthly charge — churned customers | $74.44 |
| Avg monthly charge — retained customers | $61.31 |

---

## Dashboard

### Page 1 — Executive Summary
![Executive Summary](Executive%20Summary.png)

### Page 2 — Customer Segments
![Customer Segments](Customer%20Segment.png)

### Page 3 — Recommendations
![Recommendations](Recommendation.png)

---

## Business Recommendations

**1. Convert Month-to-Month Users**  
Month-to-month customers churn at 15x the rate of two year contract customers. Offering a 10% discount to switch to annual contracts could significantly reduce overall churn.

**2. Intervene at Month 6**  
47.68% of customers churn within their first 12 months. A proactive retention outreach at the 6 month mark — loyalty reward, service check, or discount — targets the highest risk window.

**3. Auto-Pay Incentive Program**  
Electronic check users churn at 45.29% vs 15-16% for automatic payment users. Offering one free month to switch to auto-pay could convert 2,365 high-risk customers to a lower churn segment.

---

## Project Structure
```
customer-churn-analysis-main/
├── app.py                       # Interactive Streamlit dashboard
├── requirements.txt             # Python dependencies for deployment
├── .streamlit/
│   └── config.toml              # Dark NexWave theme config
├── telco_churn_cleaned.csv      # Cleaned dataset (7,032 rows, 22 columns)
├── churn_eda.ipynb              # Python EDA notebook
├── churn_queries.sql            # PostgreSQL analysis queries
├── customer_churn_report.pbix   # Power BI dashboard report
├── Executive Summary.png        # Dashboard export — Page 1
├── Customer Segment.png         # Dashboard export — Page 2
├── Recommendation.png           # Dashboard export — Page 3
├── churn_distribution.png       # Generated EDA chart
├── churn_by_contract.png        # Generated EDA chart
├── churn_by_tenure.png          # Generated EDA chart
├── churn_by_payment.png         # Generated EDA chart
├── churn_by_charges.png         # Generated EDA chart
└── correlation_heatmap.png      # Generated EDA chart
```

---

## Python EDA Highlights

- Cleaned and processed 7,032 customer records
- Converted TotalCharges from object to float, handled 11 null values
- Generated 6 visualizations using Matplotlib and Seaborn
- Identified tenure, contract type, and payment method as top churn predictors
- Automatically falls back to `telco_churn_cleaned.csv` if the raw Kaggle CSV is not present

---

## SQL Analysis Highlights

- Imported cleaned dataset into PostgreSQL
- Wrote 8 business queries using aggregations, `CASE` statements, filtering/sorting, and window functions
- Used `RANK() OVER (PARTITION BY ...)` to segment customers by spend within churn groups
- Quantified revenue lost by internet service type — fiber optic accounts for $114,300.05 of monthly loss

---

## How to Run

**Interactive Streamlit Dashboard (Local):**
```bash
pip install -r requirements.txt
streamlit run app.py
```

**Python EDA Notebook:**
```bash
pip install pandas numpy matplotlib seaborn jupyter
jupyter notebook churn_eda.ipynb
```

**SQL:**
```sql
-- Import telco_churn_cleaned.csv into PostgreSQL as table `telco_churn` (unquoted lowercase column names)
-- Run queries from churn_queries.sql
```

**Power BI:**
- Open `customer_churn_report.pbix` in Power BI Desktop
- Reconnect data source to your local `telco_churn_cleaned.csv` if prompted

---

## Deploy to Streamlit Community Cloud

1. Push this project folder to a GitHub repository.
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
3. Click **Create app** and select:
   - **Repository:** `<your-username>/<your-repo-name>`
   - **Branch:** `main`
   - **Main file path:** `app.py`
4. Click **Deploy!** — Streamlit Cloud will automatically install `requirements.txt` and apply `.streamlit/config.toml`.

---

## Dataset

IBM Telco Customer Churn dataset from Kaggle.  
Raw dataset: 7,043 rows, 21 columns covering customer demographics, services, contract details, and churn status.  
Included cleaned dataset (`telco_churn_cleaned.csv`): 7,032 rows, 22 columns (11 rows with null `TotalCharges` removed and `tenure_group` added).

---

## Author

**Nitish Kumar**

[GitHub](https://github.com/Nitish-kumar-01) · [Live App](https://customer-churn-analy.streamlit.app/)
