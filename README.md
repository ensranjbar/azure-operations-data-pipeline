
# Azure Operations Data Pipeline

Enterprise-style data engineering project focused on operational ETL workflows, SQL-based reporting datasets, Power BI dashboards, and cloud-oriented data workflows.

## Project Goal

The goal of this project is to build a realistic operational data pipeline that collects raw business data, transforms it with Python, loads it into a SQL database, and prepares it for reporting and analytics.

## Business Scenario

Many companies still rely on CSV/Excel files and manual reporting processes.  
This project simulates a company that receives operational data about customers, products, and orders, then needs a structured pipeline to clean, store, and analyze that data.

## Planned Architecture

```text
CSV / Excel / API Data
        ↓
Python ETL
        ↓
PostgreSQL
        ↓
SQL KPI Queries
        ↓
Power BI Dashboard
        ↓
Azure Extension
