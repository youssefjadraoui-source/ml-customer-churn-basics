# 📊 End-to-End Customer Churn Data Pipeline

An industrial, containerized data ingestion and processing pipeline designed to handle telecom customer churn data. This project implements modern Data Engineering practices, focusing on storage optimization, database abstraction, containerized orchestration, and secure credential isolation.

---

## 🚀 Key Features

* **Optimized Storage Layout:** Implements an automated conversion layer from row-based raw formats (`.csv`) to highly compressed columnar formats (`.parquet`) using PyArrow, reducing storage footprint by over **200x**.
* **Robust DB Ingestion:** Automated bulk ingestion engine into a relational database using **SQLAlchemy** object-relational mapping (ORM) for dialect abstraction and mitigation of SQL Injection vulnerabilities.
* **Advanced Analytics Layer:** Built-in analytics queries using SQL **Window Functions** (`LAG() OVER()`) to compute chronological customer satisfaction drift directly on the database engine.
* **Complete Containerization:** Fully containerized multi-service infrastructure driven by **Docker** and orchestrated via **Docker Compose**, guaranteeing environment parity between development and production.
* **Enterprise Security Standars:** Strict configuration isolation following the *12-Factor App* methodology using decoupled environment variables (`.env`).

---

## 🏗️ Project Architecture

```text
ml-customer-churn-basics/
├── data/                      # Data layer (Ignored by Git except directory placeholders)
│   ├── churn_data.csv         # Raw transactional mock data
│   └── churn_data.parquet     # Compressed analytical binary layout
├── src/                       # Production source code
│   ├── __init__.py
│   ├── database.py            # SQLAlchemy engine setup & advanced analytical views
│   ├── features.py            # Business logic and robust string normalization
│   └── main.py                # Pipeline orchestrator entrypoint
├── .env.example               # Template for environment configuration secrets
├── Dockerfile                 # Multi-layered optimized python container spec
├── docker-compose.yml         # Multi-service infrastructure orchestration manifest
├── requirements.txt           # Explicitly pinned project dependencies
└── README.md                  # System documentation
