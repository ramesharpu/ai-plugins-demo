#!/usr/bin/env python3

def add(a=0, b=0, c=0):
    """Add two numbers"""
    return a + b + c

def subtract(a, b):
    """Subtract two numbers"""
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    """Divide two numbers"""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b



