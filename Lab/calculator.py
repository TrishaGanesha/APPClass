import pytest
def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def division(a,b):
    if b==0:
         raise ZeroDivisionError("Denominator cannot be zero")
    return a/b