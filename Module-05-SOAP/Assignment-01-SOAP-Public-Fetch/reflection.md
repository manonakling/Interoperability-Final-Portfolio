#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Nov 12 16:57:59 2026

@author: manonkling
"""

For this assignment, I developed a Python application that consumes data from a public SOAP web service using Zeep and Flask. I began by installing the required libraries, selecting a public WSDL, and creating a Python application that converts SOAP XML responses into native Python objects. After encountering connection errors with my original web service, I explored an alternative Calculator SOAP service that successfully processed mathematical operations.

As my code evolved, I incorporated GET and POST endpoints, input validation, and custom exception handling. I restricted numerical inputs to values between 1 and 120 and validated the selected mathematical operations. I then tested the application using curl commands to confirm that valid requests returned accurate results and invalid requests generated meaningful error messages.

What surprised me most was how external service connectivity could affect an otherwise functional application. This experience improved my understanding of SOAP interoperability, WSDL documentation, data validation, Flask routing, and error handling. I want to explore SOAP security and reliability further in enterprise healthcare systems.