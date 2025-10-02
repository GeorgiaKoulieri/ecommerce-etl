# E-commerce Sales ETL (Large Dataset)

Demo project για Data Engineering & Analytics:  
ETL pipeline για e-commerce orders, αποθήκευση σε SQLite DB και visualization σε Power BI.

---

## Dataset

- **Customers**: 500  
- **Orders**: 5,000  
- **Date range**: 2024-01-01 έως 2025-09-30  
- **Database**: SQLite (`db/sales.db`)  

Τα δεδομένα δημιουργούνται synthetic μέσω Python script.

---

## ETL Pipeline

Το pipeline κάνει:
1. **Extract**: Δημιουργία synthetic δεδομένων (customers, orders).  
2. **Transform**: Καθαρισμός & enrichment (π.χ. format ημερομηνιών, currency).  
3. **Load**: Αποθήκευση σε SQLite database (`db/sales.db`).  

### Run
```bash
python etl/sales_pipeline.py


---

## Dashboard (Power BI)

![E-commerce Dashboard](dashboard/dashboard_screenshot.png)
