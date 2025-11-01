# 🧠 Topic: Importing and Using Custom Modules
# Definition:
# You can import your own module (a Python file) using the 'import' statement.

# Importing our custom module
import my_module

# ✅ Using functions from our module
my_module.greet("Aditya")

sum_result = my_module.add(10, 5)
print("Addition:", sum_result)

sub_result = my_module.subtract(10, 5)
print("Subtraction:", sub_result)

mul_result = my_module.multiply(10, 5)
print("Multiplication:", mul_result)

div_result = my_module.divide(10, 0)
print("Division:", div_result)

# 🧩 Example of importing specific functions only
from my_module import greet, add

greet("Python Learner")
print("Add (using from-import):", add(7, 3))



# 🧾 Explanation:
# Concept	Meaning
# import my_module	Imports the entire file my_module.py
# my_module.function()	Calls a specific function from the module
# from my_module import add	Imports only a specific function
# __name__ == "__main__"	Used to check if the module is run directly or imported (we’ll use this later)