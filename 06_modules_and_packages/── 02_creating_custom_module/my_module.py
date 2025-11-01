# 🧠 Topic: Creating Your Own Module
# Definition:
# A module is simply a Python file (.py) containing functions, variables, or classes that can be imported and reused in other programs.

# 📘 Let's define some functions that can be used from another file

def greet(name):
    """This function greets the person passed as an argument."""
    print(f"Hello, {name}! 👋 Welcome to Python Modules.")

def add(a, b):
    """This function returns the sum of two numbers."""
    return a + b

def subtract(a, b):
    """This function returns the difference of two numbers."""
    return a - b

def multiply(a, b):
    """This function returns the product of two numbers."""
    return a * b

def divide(a, b):
    """This function returns the division of two numbers."""
    if b != 0:
        return a / b
    else:
        return "Cannot divide by zero!"
