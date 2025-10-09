# E-commerce Sales ETL

ETL pipeline for e-commerce orders, storing data in a SQLite database and visualizing results in Power BI.
---

## Dataset

- **Customers**: 500  
- **Orders**: 5,000  
- **Date range**: 2024-01-01 - 2025-09-30  
- **Database**: SQLite (`db/sales.db`)  

The dataset is synthetic, generated through a Python script.
---

## ETL Pipeline

The pipeline performs:
1. **Extract**: Generate synthetic data (customers, orders).
2. **Transform**: Clean and enrich the data (e.g., date formatting, currency normalization).
3. **Load**: Store the processed data into a SQLite database (db/sales.db).

### Run
```bash
python etl/sales_pipeline.py

```

---

## Dashboard (Power BI)

![E-commerce Dashboard](dashboard/dashboard_screenshot.png)
