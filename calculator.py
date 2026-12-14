"""Core arithmetic operations for the calculator."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


def modulus(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot calculate modulus by zero.")
    return a % b


def power(a, b):
    return a ** b


def calculate(a, operator, b):
    operations = {"+": add, "-": subtract, "*": multiply, "/": divide, "%": modulus, "**": power}
    if operator not in operations:
        raise ValueError(f"Unsupported operator: {operator}")
    return operations[operator](a, b)
