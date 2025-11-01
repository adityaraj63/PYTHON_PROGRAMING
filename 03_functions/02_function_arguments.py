# 🧠 Topic: Function Arguments in Python
# Definition: Function arguments allow us to pass data into functions.
# Different types of arguments control how values are passed and handled inside a function.

# -------------------------------
# 1️⃣ Positional Arguments
# -------------------------------
# Values are passed in order; position matters.

def display_info(name, age):
    print(f"Name: {name}, Age: {age}")

display_info("Aditya", 21)   # ✅ Correct order
# display_info(21, "Aditya")  ❌ Wrong order → changes meaning


# -------------------------------
# 2️⃣ Keyword Arguments
# -------------------------------
# Values are passed using parameter names, so order doesn’t matter.

def show_details(name, course):
    print(f"Name: {name}, Course: {course}")

show_details(course="B.Tech CSE", name="Aditya")  # ✅ Order doesn’t matter


# -------------------------------
# 3️⃣ Default Arguments
# -------------------------------
# Parameters can have default values.

def greet(name="Guest"):
    print(f"Hello, {name}!")

greet()          # Uses default value → Output: Hello, Guest!
greet("Aditya")  # Uses given argument → Output: Hello, Aditya!


# -------------------------------
# 4️⃣ Variable Length Arguments (*args)
# -------------------------------
# Used when we don’t know how many arguments will be passed.
# *args collects all extra positional arguments into a tuple.

def add_numbers(*args):
    print("Arguments received:", args)
    print("Sum =", sum(args))

add_numbers(10, 20)
add_numbers(1, 2, 3, 4, 5)


# -------------------------------
# 5️⃣ Variable Length Keyword Arguments (**kwargs)
# -------------------------------
# Used when we want to handle named arguments that we don’t know beforehand.
# **kwargs collects them into a dictionary.

def student_data(**kwargs):
    print("Student Information:")
    for key, value in kwargs.items():
        print(f"{key} → {value}")

student_data(name="Aditya", age=21, course="B.Tech", city="Vadodara")


# -------------------------------
# 6️⃣ Combining Different Argument Types
# -------------------------------
# Order of parameters should be:
# normal → *args → default → **kwargs

def demo_function(a, b, *args, name="Unknown", **kwargs):
    print("a:", a)
    print("b:", b)
    print("args:", args)
    print("name:", name)
    print("kwargs:", kwargs)

demo_function(1, 2, 3, 4, 5, name="Aditya", city="Vadodara", country="India")


# -------------------------------
# 7️⃣ Passing List or Dictionary as Argument
# -------------------------------

def print_fruits(f1, f2, f3):
    print(f"Fruits are: {f1}, {f2}, {f3}")

fruits_list = ["Apple", "Banana", "Mango"]
print_fruits(*fruits_list)  # Unpacking list using *

fruits_dict = {"f1": "Kiwi", "f2": "Orange", "f3": "Grapes"}
print_fruits(**fruits_dict)  # Unpacking dictionary using **


# -------------------------------
# 8️⃣ Keyword-Only Arguments
# -------------------------------
# You can force an argument to be keyword-only using * in function definition.

def order_item(item, *, quantity):
    print(f"Item: {item}, Quantity: {quantity}")

order_item("Burger", quantity=2)  # ✅ Works
# order_item("Burger", 2)  ❌ Error — must specify 'quantity='


# -------------------------------
# 9️⃣ Argument Packing & Unpacking Example
# -------------------------------

def total_sum(*numbers):
    return sum(numbers)

nums = [10, 20, 30, 40]
print("Total:", total_sum(*nums))  # Unpack list and pass all numbers


# ✅ Explanation Summary:

# Positional arguments → follow order.

# Keyword arguments → use names; order doesn’t matter.

# Default arguments → pre-set values.

# *args → multiple positional arguments (tuple).

# **kwargs → multiple keyword arguments (dictionary).

# Unpacking (*, **) → pass list/dict easily.

# Keyword-only arguments → must be passed by name.