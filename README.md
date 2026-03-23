# Paediatric Clinical Trial Data Quality Dashboard

**Proof-of-concept** clinical trial data management dashboard built to demonstrate core data integrity, GCP compliance, and research data management skills relevant to a Research Data Manager role at Sheffield Children's NHS Foundation Trust.

## What It Demonstrates

| Module | Clinical Trial Data Management Context |
|--------|----------------------------------------|
| **eCRF Entry Tracker** | Form completion monitoring across paediatric oncology/haematology studies — data entry quality and completeness reporting |
| **Query Management** | GCP data query tracking and resolution monitoring — discrepancy management aligned with ICH-GCP guidelines |
| **Audit Trail** | Full audit trail of data entry, modification, and access events — traceability and change management for regulatory compliance |
| **Data Quality Summary** | Monthly study-level quality reporting — completeness rates, query volumes, and resolution performance |

## Skills Demonstrated

- **GCP Compliance**: ICH-GCP data management, query handling, audit trail maintenance
- **Data Integrity**: Validation checks, completeness monitoring, discrepancy resolution
- **Clinical Trial Databases**: eCRF tracking, CIMS-style data entry and retrieval
- **Paediatric Research Context**: Oncology, haematology, neurology, cardiac studies
- **Data Quality Reporting**: Monthly KPI reporting for clinical research management

## Running Locally

```bash
pip install -r requirements.txt
cd POC_Project
streamlit run app.py
```

## Running Tests

```bash
cd POC_Project
pytest tests/ -v
```

## Tech Stack

- **Python** — data generation and analytics
- **Streamlit** — interactive dashboard framework
- **Plotly** — clinical data charts and visualisations
- **Pandas** — data manipulation and aggregation
- **pytest** — test suite

---

*Built as a portfolio demonstration for Clinical Research Data Manager roles. All data is synthetically generated.*
