
# 🌸 Assignment 1 — SOAP Public API Fetch

![Python](https://img.shields.io/badge/Python-C4B5FD?style=for-the-badge)
![Flask](https://img.shields.io/badge/Flask-F9A8D4?style=for-the-badge)
![SOAP](https://img.shields.io/badge/SOAP-A78BFA?style=for-the-badge)
![Zeep](https://img.shields.io/badge/Zeep-F472B6?style=for-the-badge)

## 💜 Project Overview

This project demonstrates interoperability between
a Flask REST API and an external SOAP Calculator
web service using the Python Zeep library.

The application serves as a bridge between RESTful
client requests and SOAP-based service operations.

## 🌷 Project Features

- SOAP Calculator service integration
- WSDL service discovery
- Flask REST API
- HTTP GET and POST requests
- Numeric input validation
- XML-based SOAP communication
- JSON response handling
- Custom error handling

## 📂 Project Files

| File | Description |
|---|---|
| [app.py](./app.py) | Flask application and SOAP client |
| [REFLECTION.md](./REFLECTION.md) | Assignment reflection |

## 🔗 System Architecture

```mermaid
flowchart TD
    A[Client] -->|REST Request| B[Flask API]
    B --> C[Input Validation]
    C --> D[Zeep SOAP Client]
    D -->|XML Request| E[SOAP Calculator Service]
    E -->|XML Response| D
    D --> B
    B -->|JSON Response| A
```

## 💻 Running the Application

Install the required dependencies:

```bash
pip install flask zeep
```

Launch the Flask application:

```bash
python3 app.py
```

Use the local server address displayed in Terminal
to test the available GET and POST endpoints.

## 🧪 Original Testing Results

| Test | Result |
|---|---|
| WSDL connection | Passed |
| SOAP operation discovery | Passed |
| SOAP calculation | Returned 35 |
| Flask GET request | Passed |
| POST and validation tests | All five passed |

These results were obtained during the original
assignment development and testing process.

## 🏥 Healthcare Informatics Application

SOAP and REST integration can support communication
between modern healthcare applications and legacy
enterprise systems.

Protocol integration allows organizations to
maintain existing infrastructure while introducing
new applications and services.

## 🎯 Technical Learning Outcomes

- SOAP service consumption
- WSDL interpretation
- REST and SOAP interoperability
- XML and JSON communication
- API validation
- Error handling
- Enterprise system integration

---

[Return to Module 5](../README.md)

[Return to Final Portfolio](../../README.md)
