
# 🌸 Assignment 2 — REST GUI API

![Python](https://img.shields.io/badge/Python-C4B5FD?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-F9A8D4?style=for-the-badge)
![Tkinter](https://img.shields.io/badge/Tkinter-A78BFA?style=for-the-badge)
![REST](https://img.shields.io/badge/REST_API-F472B6?style=for-the-badge)

## 💜 Project Overview

This project demonstrates interoperability between a
Python graphical user interface and a Flask REST API
through a purchase information form.

The application uses a pink graphical interface to
collect, validate, and transmit purchase information
between the client and server.

## 🌷 Application Features

- Product ID
- Product description
- Customer name
- Email address
- Online or in-store purchase selection
- Purchase price validation
- Email validation
- HTTP POST requests
- JSON data exchange
- Error handling

## 📂 Project Files

| File | Description |
|---|---|
| [app.py](./app.py) | Tkinter graphical user interface |
| [api.py](./api.py) | Flask REST API |
| [Reflection.md](./Reflection.md) | Assignment reflection |

## 💻 Running the Application

Install the required dependencies:

```bash
pip install flask requests
```

Start the Flask API in Terminal:

```bash
python3 api.py
```

Open a second Terminal window in the same project
directory and launch the graphical interface:

```bash
python3 app.py
```

## 🔗 Interoperability Architecture

```mermaid
flowchart LR
    A[User] --> B[Tkinter GUI]
    B -->|HTTP POST / JSON| C[Flask REST API]
    C --> D[Data Validation]
    D -->|JSON Response| B
```

## 🏥 Healthcare Informatics Application

The integration of graphical interfaces and REST APIs
demonstrates concepts applicable to electronic health
records, patient registration, clinical documentation,
and healthcare information exchange.

Reliable input validation and standardized communication
support data integrity and operational efficiency.

## 🎯 Technical Learning Outcomes

- Client-server architecture
- Graphical user interface development
- RESTful communication
- Data validation
- JSON serialization
- API integration
- Exception handling

---

[Return to Module 3](../README.md)

[Return to Final Portfolio](../../README.md)
