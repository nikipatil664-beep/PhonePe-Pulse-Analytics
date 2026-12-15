# PhonePe Pulse Data Visualization & Analytics Dashboard

An end-to-end data analytics and business intelligence project exploring digital payment adoption, transaction growth, district-level hubs, and smartphone brand trends across India using **Python** and **Microsoft Power BI**.

---

## Project Overview
The goal of this project is to transform raw **PhonePe Pulse** datasets into an interactive, multi-page executive dashboard. The pipeline cleans and standardizes state and temporal records in Python before modeling them into a Star Schema in Power BI with dynamic DAX KPIs, a custom India TopoJSON Shape Map, and 10 unique interactive dropdown filters.

---

## Tech Stack
* **Data Cleaning & ETL:** Python (`csv`, `os`), Visual Studio Code
* **Data Modeling & BI:** Microsoft Power BI Desktop, DAX, Field Parameters
* **Geospatial Mapping:** Custom India State-Level TopoJSON (`india-states.json`)

---

## Repository Structure
```text
Phonepe_pulse_project/
├── clean_data.py                        # Python script for data standardization & dimension generation
├── cleaned_data/                        # Processed CSV files & dimension lookup tables
│   ├── aggregated_transaction.csv
│   ├── aggregated_user.csv
│   ├── map_transaction.csv
│   ├── map_user.csv
│   ├── top_transaction.csv
│   ├── top_user.csv
│   ├── dim_state.csv
│   └── dim_period.csv
├── india-states.json                    # State-level TopoJSON boundary file for Power BI Shape Map
├── PhonePe_Pulse_Final.pbix             # Interactive Power BI Desktop dashboard
├── PhonePe_Pulse_Report.pdf             # Detailed project report & exported visuals
└── README.md                            # Project documentation
```

---

## Data Pipeline & Star Schema Architecture
1. **Python Preprocessing (`clean_data.py`):**
   * Standardized column headers across all six datasets.
   * Normalized inconsistent and hyphenated Indian state/UT names (e.g., *Odisha*, *Jammu & Kashmir*, *NCT of Delhi*, *Andaman & Nicobar Island*).
   * Created a composite `period` key (`YYYY-Q#`) and removed duplicate entries.
   * Exported clean dimension tables (`dim_state` and `dim_period`).
2. **Power BI Star Schema Model:**
   * Connected **`dim_state`** (36 states/UTs) and **`dim_period`** (year/quarter hierarchy) via active **1-to-Many (`1:*`)** relationships to all six fact tables, ensuring synchronized cross-filtering without circular dependencies.

---

## Key DAX Measures
```dax
Total Amount = SUM(aggregated_transaction[amount])

Total Transactions = SUM(aggregated_transaction[trans_counts])

Avg Transaction Value = DIVIDE([Total Amount], [Total Transactions], 0)

Total Registered Users = SUM(map_user[registered_user_counts])

YoY Amount Growth % = 
VAR CurrentYr = MAX(dim_period[year])
VAR CurrAmt = CALCULATE([Total Amount], dim_period[year] = CurrentYr)
VAR PrevAmt = CALCULATE([Total Amount], dim_period[year] = CurrentYr - 1)
RETURN DIVIDE(CurrAmt - PrevAmt, PrevAmt, 0)
```

---

## Dashboard Pages & Features
* **Page 1 — Executive Overview:**
  * **5 Headline KPI Cards:** Total Amount (`₹121.41T`), Total Transactions (`72bn`), Average Transaction Value (`₹1.69K`), Registered Users (`5bn`), and YoY Growth (`85.75%`).
  * **Interactive India Shape Map:** State-level choropleth map dynamically controlled by a `Select Metric` field parameter.
  * **Core Visuals:** Top 10 States Clustered Bar Chart, Payment Category Donut Chart, and Quarterly Growth Trend Line Chart.
  * **6 Unique Dropdowns:** `year`, `quarter`, `state`, `trans_type`, `brand`, and `Select Metric`.
* **Page 2 — Districts, Pin Codes & Brands:**
  * **Core Visuals:** Top 10 Districts by Transaction Amount, Top 10 Districts by Registered Users, and Top Smartphone Brands Treemap.
  * **4 Additional Unique Dropdowns:** `district`, `period`, `percentage`, and `Select District Metric` (10 unique dropdowns total across the report).

---

## Key Business Insights
* **Top Performing States:** **Telangana, Maharashtra, and Karnataka** lead India in total UPI transaction value.
* **Dominant Payment Categories:** **Peer-to-Peer (P2P) transfers** and **Merchant payments** generate over 90% of total transaction volume.
* **Leading Urban Districts:** **Bengaluru Urban, Hyderabad, Pune, and Jaipur** rank highest in transaction amounts, while **Bengaluru Urban, Pune, Jaipur, Thane, and Mumbai Suburban** lead in registered users.
* **Device Ecosystem:** Budget and mid-range Android devices—led by **Xiaomi, Samsung, Vivo, and Oppo**—account for the vast majority of registered users.

---

## How to Run This Project
1. Clone this repository:
   ```bash
   git clone https://github.com<nikipatil664-beep>/Phonepe_pulse_project.git
   ```
2. Run `python clean_data.py` to generate the cleaned CSVs inside `cleaned_data/`.
3. Open `PhonePe_Pulse_Final.pbix` in **Microsoft Power BI Desktop** to explore the interactive visuals.
