# 🛒 E-commerce Sales Analysis (Python, pandas, SQL, Excel, Tableau)

End-to-end data analysis of 3,000 e-commerce orders: data cleaning, SQL analysis, Excel reporting and an interactive Tableau dashboard.

> \*\*Note:\*\* Dataset is synthetically generated (`generate\_data.py`) for practice. The pipeline works on any sales dataset with similar columns.

## 

## 🎯 Business Questions Answered

* Which product categories and products drive the most revenue?
* How does revenue trend month over month?
* Which regions perform best?
* Which payment methods do customers prefer?
* Who are the top customers?
* Do higher discounts lead to more units sold?

## 

## 🛠️ Tools

Python · pandas · SQL (SQLite) · Excel · Tableau

## 🔄 Workflow

1. **Data cleaning (pandas):** removed 25 duplicate rows, handled missing values in `region` and `payment\_method`
2. **Feature engineering:** created `revenue`, `month`, `weekday`
3. **SQL analysis:** GROUP BY, subqueries and aggregations for 7 business questions
4. **Excel report:** `sales\_report.xlsx` with one sheet per analysis
5. **Tableau dashboard:** built from `clean\_sales\_data.csv`

## 

## 📊 Key Insights

* Electronics contributes \~45% of total revenue (Rs 5.7M of Rs 12.8M)
* Smartwatch is the top-selling product by revenue
* North region leads in revenue
* UPI is the most used payment method (\~45% of orders)

## 📸 Dashboard

!\[Dashboard](dashboard.png)


🔗 \[View the live interactive dashboard on Tableau Public](https://public.tableau.com/app/profile/sneha.rani5088/viz/E-commercesalesanalysis\_17961359111820/Dashboard1)

## 

## 🚀 How to Run

```bash
pip install pandas openpyxl
python generate\_data.py
python analysis.py
```

## 📁 Files

|File|Purpose|
|-|-|
|`generate\_data.py`|Creates the dataset|
|`analysis.py`|Cleaning + SQL analysis + exports|
|`clean\_sales\_data.csv`|Cleaned data for Tableau|
|`sales\_report.xlsx`|Excel report|



