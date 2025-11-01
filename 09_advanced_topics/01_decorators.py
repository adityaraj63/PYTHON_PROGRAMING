# 🧠 Topic: Python Decorators
# Definition:
# - A decorator is a function that modifies the behavior of another function.
# - It allows adding extra functionality without changing the original code.

# -------------------------------------------------------
# Example 1️⃣ : Basic Decorator
# -------------------------------------------------------

def greet_decorator(func):
    # Wrapper function that adds extra behavior
    def wrapper():
        print("✨ Before the function runs...")
        func()  # Call the original function
        print("🎉 After the function runs...")
    return wrapper  # Return the wrapped function

@greet_decorator  # Applying the decorator
def say_hello():
    print("👋 Hello, Aditya!")

# Calling the decorated function
say_hello()


# -------------------------------------------------------
# Example 2️⃣ : Decorator with Arguments
# -------------------------------------------------------

def logger(func):
    # Inner wrapper to handle function with arguments
    def wrapper(*args, **kwargs):
        print(f"📜 Function '{func.__name__}' called with arguments {args} {kwargs}")
        result = func(*args, **kwargs)
        print(f"✅ Function '{func.__name__}' returned: {result}")
        return result
    return wrapper

@logger
def add(a, b):
    return a + b

@logger
def multiply(x, y):
    return x * y

add(5, 3)
multiply(4, 6)


# -------------------------------------------------------
# Example 3️⃣ : Using Multiple Decorators
# -------------------------------------------------------

def star_decorator(func):
    def wrapper():
        print("🌟" * 20)
        func()
        print("🌟" * 20)
    return wrapper

def exclaim_decorator(func):
    def wrapper():
        func()
        print("‼️ That's amazing!")
    return wrapper

@star_decorator
@exclaim_decorator
def show_message():
    print("Python decorators are powerful!")

show_message()



# 🧾 Explanation
# Concept	Description
# @decorator_name	Shortcut for function = decorator(function)
# wrapper()	Inner function that modifies behavior
# *args, **kwargs	Allow decorator to handle functions with any arguments
# Multiple decorators	Outer decorator runs first, then inner one