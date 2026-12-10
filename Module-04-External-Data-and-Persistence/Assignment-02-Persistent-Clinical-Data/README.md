
# 🪻 Assignment 2 — Persistent Clinical Data API

![Flask](https://img.shields.io/badge/Flask-C4B5FD?style=for-the-badge)
![SQLite](https://img.shields.io/badge/SQLite-F9A8D4?style=for-the-badge)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-A78BFA?style=for-the-badge)
![Pydantic](https://img.shields.io/badge/Pydantic-F472B6?style=for-the-badge)

## Project Overview

This project demonstrates a persistent clinical data
REST API using Flask, SQLAlchemy, Pydantic, SQLite,
and JSON Lines.

The application validates clinical information and
stores records using two complementary storage methods.

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /clinical/ | Retrieve clinical records |
| POST | /clinical/ | Create a clinical record |

## System Architecture

```mermaid
flowchart TD
    A[Client Request] --> B[Flask REST API]
    B --> C[Pydantic Validation]
    C --> D[SQLite Database]
    C --> E[JSON Lines Storage]
```

## Technical Features

- Clinical data validation
- Persistent database storage
- JSON Lines record storage
- RESTful communication
- Dual-storage auditability
- Data retrieval after application restart

## Running the Application

```bash
pip install -r requirements.txt
python3 app.py
```

## Testing Results

During the original assignment testing, a fictional
clinical record was successfully stored in SQLite
and JSON Lines.

The record remained accessible after restarting
the Flask application.

## Healthcare Informatics Application

Persistent clinical data storage supports information
availability, operational continuity, data integrity,
and organizational accountability.

This project uses fictional clinical information
for educational purposes and is not intended for
production clinical use.

---

[Return to Module 4](../README.md)
