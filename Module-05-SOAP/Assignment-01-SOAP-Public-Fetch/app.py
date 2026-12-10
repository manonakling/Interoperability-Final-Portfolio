#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Nov 11 17:39:49 2026

@author: manonkling
"""


from flask import Flask, request, jsonify
from zeep import Client
from zeep.transports import Transport
from requests import Session

app = Flask(__name__)

WSDL_URL = "http://www.dneonline.com/calculator.asmx?WSDL"

OPERATIONS = ["Add", "Subtract", "Multiply", "Divide"]


# Validate numbers and enforce value constraints
def validate_number(value, field_name):
    try:
        if isinstance(value, bool):
            raise ValueError("Boolean values are not allowed")

        number = int(value)

        if str(value).strip() != str(number):
            raise ValueError("A whole number is required")

        if not 1 <= number <= 120:
            raise ValueError(
                "Number must be between 1 and 120"
            )

        return number

    except (ValueError, TypeError) as exc:
        raise ValueError(
            f"Custom validation error for {field_name}: {exc}"
        ) from exc


# Validate the selected SOAP operation
def validate_operation(value):
    if not isinstance(value, str):
        raise ValueError(
            "Operation must be a string"
        )

    operation = value.strip().capitalize()

    if operation not in OPERATIONS:
        raise ValueError(
            "Operation must be Add, Subtract, "
            "Multiply, or Divide"
        )

    return operation


# Call the public SOAP calculator
def calculate(operation, number1, number2):
    try:
        session = Session()
        transport = Transport(
            session=session,
            timeout=15,
            operation_timeout=15
        )

        client = Client(
            wsdl=WSDL_URL,
            transport=transport
        )

        soap_method = getattr(
            client.service, operation
        )

        result = soap_method(
            intA=number1,
            intB=number2
        )

        # Zeep converts the XML result
        # into a native Python integer.
        return int(result)

    except Exception as exc:
        raise RuntimeError(
            f"Custom SOAP service error: {exc}"
        ) from exc


# GET homepage
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Public SOAP Calculator API",
        "operations": OPERATIONS,
        "valid_range": "1 to 120",
        "GET": "/calculate?number1=10&number2=5&operation=Add",
        "POST": "/calculate"
    })


# GET and POST calculation endpoint
@app.route("/calculate", methods=["GET", "POST"])
def calculate_route():
    try:
        if request.method == "POST":
            data = request.get_json(silent=True)

            if not isinstance(data, dict):
                raise ValueError(
                    "POST requires a JSON object"
                )
        else:
            data = request.args

        number1 = validate_number(
            data.get("number1"), "number1"
        )

        number2 = validate_number(
            data.get("number2"), "number2"
        )

        operation = validate_operation(
            data.get("operation")
        )

        result = calculate(
            operation, number1, number2
        )

        return jsonify({
            "success": True,
            "number1": number1,
            "number2": number2,
            "operation": operation,
            "result": result,
            "result_type": type(result).__name__
        }), 200

    except ValueError as exc:
        return jsonify({
            "success": False,
            "error": f"Custom input error: {exc}"
        }), 400

    except Exception as exc:
        return jsonify({
            "success": False,
            "error": f"Custom processing error: {exc}"
        }), 502


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True,
        use_reloader=False
    )
