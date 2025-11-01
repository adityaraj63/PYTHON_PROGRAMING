# 🧠 Topic: Imports and Modules in Python
# Definition:
# A module is a Python file containing code (functions, variables, classes) that can be reused.
# Importing modules allows us to use code written in other files or libraries.

# 🧱 Example 1: Importing an entire module
import math  # math is a built-in Python module

print("Square root of 25 is:", math.sqrt(25))
print("Value of pi:", math.pi)
print("5 raised to the power 3 is:", math.pow(5, 3))

# 🧱 Example 2: Importing specific functions from a module
from math import sqrt, factorial

print("Square root of 16:", sqrt(16))
print("Factorial of 5:", factorial(5))

# 🧱 Example 3: Giving alias (nickname) to a module
import math as m

print("Cosine of 0:", m.cos(0))

# 🧱 Example 4: Importing your own custom module
# (We’ll create our own module in the next file inside '02_creating_custom_module/')
# For example:
# from my_module import greet
# greet("Aditya")



# 🧾 Explanation
# Concept	Meaning
# import math	Imports the full math module
# from math import sqrt	Imports only a specific function
# import math as m	Gives the module a short alias
# from my_module import greet	Imports a user-defined function from another Python file