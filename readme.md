# Cloud-Based Sales Analytics & Data Engineering Platform

An end-to-end data engineering and business intelligence project built using Python, Pandas, Google BigQuery, SQL, and Power BI.

The project demonstrates how raw sales data can be transformed into a structured analytical warehouse and used to generate business insights through interactive dashboards.

## Project Overview

This project implements a data pipeline that processes the Global Superstore dataset, performs data validation and transformation, builds a dimensional data warehouse, and enables analytical reporting through Google BigQuery and Power BI.

**Key highlights:**
- Processed 51,290 sales records.
- Built a Python-based ETL pipeline.
- Designed a dimensional star-schema warehouse.
- Created five analytical views in Google BigQuery.
- Developed an interactive Power BI dashboard.
- Analyzed sales, profitability, customers, regions, and shipping performance.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | ETL pipeline |
| Pandas | Data processing |
| SQL | Analytical queries |
| Google BigQuery | Cloud data warehouse |
| Power BI | Interactive visualization |
| Git & GitHub | Version control |

## Project Architecture

```text
Global Superstore Dataset
          |
          v
    Data Validation
       (Python)
          |
          v
  Data Transformation
       (Pandas)
          |
          v
   Data Warehouse
     (Star Schema)
          |
          v
    Google BigQuery
          |
          v
   Analytical SQL Views
          |
          v
       Power BI
          |
          v
 Interactive Dashboard
```

## Project Structure

```text
sales-analytics-platform/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── warehouse/
│
├── notebooks/
│   └── 01_data_exploration.ipynb
│
├── src/
│   ├── validate.py
│   ├── transform.py
│   ├── build_warehouse.py
│   └── verify_warehouse.py
│
├── sql/
│   └── analytics_views.sql
│
├── powerBI/
│   └── Global_Sales_Analytics_Dashboard.pbix
│
├── reports/
├── tests/
├── requirements.txt
├── .gitignore
└── README.md
```

## Dataset

**Dataset:** Global Superstore

The project uses a sample retail sales dataset containing customer orders, products, geographical information, shipping details, sales, discounts, and profits.

- Total records: 51,290
- Duplicate rows: 0
- Invalid date records: 0
- Missing postal codes: 41,296

The dataset is used for educational and analytical purposes.

## ETL Pipeline

### 1. Data Validation

Implemented Python validation to examine:
- Duplicate records
- Missing values
- Date validity
- Business exceptions
- Negative-profit transactions

**Validation results:**
- Valid records: 51,290
- Rejected records: 0
- Negative-profit records: 12,544

Negative-profit records were identified as business exceptions rather than automatically discarded.

### 2. Data Transformation

Used Pandas to:
- Process raw sales records.
- Standardize data types.
- Create date-related attributes.
- Calculate shipping duration.
- Derive profit margin.
- Prepare analytical datasets.

Processed dataset: 51,290 rows and 29 columns.

### 3. Data Warehouse Design

Designed a dimensional star schema.

| Table | Records |
|---|---:|
| fact_sales | 51,290 |
| dim_customer | 1,590 |
| dim_product | 10,768 |
| dim_geography | 3,847 |
| dim_ship_mode | 4 |
| dim_date | 1,468 |

Warehouse validation confirmed unique dimension keys and no missing or orphaned foreign-key references.

## Google BigQuery

Created the `sales_analytics` dataset in Google BigQuery.

Loaded the warehouse tables and developed five analytical views:

1. `vw_category_performance`
2. `vw_monthly_sales`
3. `vw_customer_performance`
4. `vw_regional_performance`
5. `vw_shipping_performance`

### Warehouse Summary

| Metric | Value |
|---|---:|
| Total sales | 12,642,501.91 |
| Total profit | 1,467,457.29 |
| Sales records | 51,290 |

## Business Analysis & Insights

### Category Performance

| Category | Sales | Profit |
|---|---:|---:|
| Technology | 4,744,557 | 663,778.73 |
| Furniture | 4,110,874 | 285,204.72 |
| Office Supplies | 3,787,070 | 518,473.83 |

Technology generated the highest sales and profit among the three categories. Furniture had the lowest profit margin.

### Discount and Profitability

The analysis identified a strong association between higher discounts and negative-profit transactions.

For example, 50% discount records had a loss rate of approximately 98.96%.

This is an observed association in the sample dataset, not proof that discounts alone caused the losses.

### Customer Analysis

Identified high-performing customers based on sales, profit, order volume, and profitability.

### Regional Analysis

Compared sales and profitability across countries, markets, and geographical regions.

### Shipping Analysis

Evaluated shipping methods using sales, profit, shipping costs, and average shipping duration.

## Power BI Dashboard

![Sales Analytics Dashboard](Screenshots/Sales%20Analytics%20Dashboard.png)

Developed an interactive Power BI dashboard featuring:

- Total Sales
- Total Profit
- Total Orders
- Profit Margin
- Monthly Sales Trend
- Sales by Product Category
- Sales by Region
- Top 10 Customers by Sales
- Sales by Shipping Mode

Interactive slicers:
- Category
- Region
- Year

The dashboard uses the dimensional model to support interactive filtering across its analytical visuals.

## How to Run the Project

### Prerequisites

- Python 3.x
- Visual Studio Code
- Google Cloud account (for BigQuery deployment)
- Power BI Desktop

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd sales-analytics-platform
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Prepare the dataset

Place the Global Superstore CSV file in:

```text
data/raw/
```

### 5. Run the ETL scripts

```bash
python src/validate.py
python src/transform.py
python src/build_warehouse.py
python src/verify_warehouse.py
```

### 6. Cloud analytics

Run the SQL statements in `sql/analytics_views.sql` in your Google BigQuery environment after loading the warehouse tables.

### 7. Open the dashboard

Open the Power BI `.pbix` file inside the `powerBI/` folder using Power BI Desktop.

Configure your own BigQuery connection and credentials where required.

## Future Improvements

- Automate ETL execution.
- Implement scheduled cloud data ingestion.
- Add automated data quality testing.
- Improve pipeline monitoring and error logging.
- Expand dashboard analytics.

## Author

Developed as a hands-on data engineering and business intelligence portfolio project.

**Technologies:** Python | Pandas | SQL | Google BigQuery | Power BI | GitHub

