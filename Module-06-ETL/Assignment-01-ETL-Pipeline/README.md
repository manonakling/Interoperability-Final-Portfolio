
# 🌸 Assignment 1 — ETL Pipeline and Unified API

![Python](https://img.shields.io/badge/Python-C4B5FD?style=for-the-badge)
![ETL](https://img.shields.io/badge/ETL-F9A8D4?style=for-the-badge)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-A78BFA?style=for-the-badge)
![REST](https://img.shields.io/badge/REST_API-F472B6?style=for-the-badge)

## 💜 Project Overview

This project demonstrates the development of an
Extract, Transform, and Load (ETL) pipeline that
integrates information from two independent data
sources into a unified database and REST API.

The application standardizes inconsistent data
structures while preserving the original source data.

## 🌷 Project Features

- Extraction from multiple data sources
- Data ingestion
- Schema transformation
- String-based SKU identifiers
- SPTBG identifier prefix
- SQLAlchemy database integration
- Unified REST API
- Data validation
- Source data preservation
- Integration testing

## 📂 Core Project Files

| File | Description |
|---|---|
| [config.py](./config.py) | Application configuration |
| [ingestion.py](./ingestion.py) | Source data extraction |
| [models.py](./models.py) | Database models and schema |
| [etl_core.py](./etl_core.py) | ETL transformation logic |
| [app.py](./app.py) | Unified Flask REST API |
| [REFLECTION.md](./REFLECTION.md) | Assignment reflection |

## 🔗 ETL Process

### Extract

Retrieve information from independent source systems.

### Transform

Standardize data structures, convert SKU identifiers
to strings, and apply the SPTBG prefix.

### Load

Store transformed records within a unified database
for standardized retrieval through a REST API.

## System Architecture

```mermaid
flowchart TD
    A[Source Items - 100 Records] --> C[Data Ingestion]
    B[Source Orders - 100 Records] --> C
    C --> D[ETL Transformation]
    D --> E[SKU Standardization]
    E --> F[Unified Database]
    F --> G[Flask REST API]
    G --> H[Client Application]
```

## 🧪 Original Testing Results

| Validation | Result |
|---|---|
| Source item records | 100 |
| Source order records | 100 |
| Total transformed records | 200 |
| SKU database column | VARCHAR |
| SKU transformation validation | Passed |
| Source integer SKU preservation | Passed |
| Unified API record count | 200 |
| Final integration tests | 6 of 6 passed |

These results were obtained during the original
assignment development and testing process.

## 📊 Strategic Value

ETL pipelines support organizational reliability
by standardizing inconsistent information before
it enters a unified system.

This reduces manual reconciliation, improves
data consistency, and supports scalable
information management.

## 🏥 Healthcare Informatics Application

ETL processes are valuable for integrating information
from electronic health records, insurance systems,
clinical applications, and administrative databases.

Potential applications include:

- Healthcare quality reporting
- Clinical data standardization
- Revenue cycle analytics
- Population health management
- Operational dashboards
- Healthcare data warehousing

## 🎯 Technical Learning Outcomes

- Extract, Transform, and Load processes
- Semantic interoperability
- Database schema transformation
- Data normalization
- Multi-system integration
- REST API development
- Data quality validation
- Integration testing

---

[Return to Module 6](../README.md)

[Return to Final Portfolio](../../README.md)
