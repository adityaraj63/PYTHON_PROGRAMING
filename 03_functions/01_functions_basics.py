# 🧠 Topic: Functions in Python
# Definition: A function is a block of code that performs a specific task.
# It helps to avoid code repetition and makes programs easier to manage.

# 🧩 Basic Syntax:
# def function_name():
#     # code block
#     return value  (optional)

# -------------------------------
# 1️⃣ Defining and Calling a Function
# -------------------------------

def greet():
    # Function to print a greeting message
    print("Hello! Welcome to Python learning, Aditya!")

# Calling the function
greet()  # Output: Hello! Welcome to Python learning, Aditya!


# -------------------------------
# 2️⃣ Function with Parameters
# -------------------------------
# Parameters allow passing information into a function.

def greet_person(name):
    # Function that takes one argument and prints a personalized greeting
    print(f"Hello {name}, how are you today?")

# Calling the function with argument
greet_person("Aditya")  # Output: Hello Aditya, how are you today?


# -------------------------------
# 3️⃣ Function Returning a Value
# -------------------------------
# The return statement sends a value back to the caller.

def add(a, b):
    # Function returns the sum of two numbers
    return a + b

result = add(10, 20)
print("Sum is:", result)  # Output: Sum is: 30


# -------------------------------
# 4️⃣ Function with Default Parameter
# -------------------------------
# You can assign default values to parameters.

def greet_country(country="India"):
    print(f"Hello from {country}!")

greet_country()           # Uses default value → Output: Hello from India!
greet_country("Japan")    # Overrides default value → Output: Hello from Japan!


# -------------------------------
# 5️⃣ Function with Multiple Parameters
# -------------------------------

def student_info(name, age, course):
    print(f"Name: {name}, Age: {age}, Course: {course}")

student_info("Aditya", 21, "B.Tech CSE")


# -------------------------------
# 6️⃣ Return Multiple Values
# -------------------------------
# You can return multiple values as a tuple.

def calculate(a, b):
    sum_val = a + b
    diff_val = a - b
    return sum_val, diff_val

s, d = calculate(10, 5)
print("Sum =", s, ", Difference =", d)  # Output: Sum = 15 , Difference = 5


# -------------------------------
# 7️⃣ Docstring in Functions
# -------------------------------
# Docstrings are used to describe what a function does.

def square(num):
    """This function returns the square of a number."""
    return num * num

print(square(6))  # Output: 36
print(square.__doc__)  # Output: This function returns the square of a number.


# -------------------------------
# 8️⃣ Nested Function
# -------------------------------
# You can define a function inside another function.

def outer_function():
    print("This is the outer function.")

    def inner_function():
        print("This is the inner function.")

    inner_function()

outer_function()


# -------------------------------
# 9️⃣ Function without return (None)
# -------------------------------

def say_hello():
    print("Hello!")

value = say_hello()
print("Returned value:", value)  # Output: None, because function didn’t return anything



# ✅ Explanation Summary:

# def → used to define a function.

# return → sends value back.

# Default parameters provide fallback values.

# Functions can return multiple values.

# Docstrings (""" """) describe what the function does.