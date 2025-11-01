# 🧠 Topic: Lambda Functions in Python
# Definition: A lambda function is a small anonymous (nameless) function.
# It can have any number of arguments but only one expression.

# 🧩 Syntax:
# lambda arguments : expression

# -------------------------------
# 1️⃣ Basic Lambda Function
# -------------------------------

# Normal function
def add(x, y):
    return x + y

# Lambda function (same as above, but shorter)
add_lambda = lambda x, y: x + y

print("Normal Function Output:", add(10, 5))
print("Lambda Function Output:", add_lambda(10, 5))
# Output: 15, 15

# -------------------------------
# 2️⃣ Lambda Function with One Argument
# -------------------------------
square = lambda x: x * x
print("Square of 4 =", square(4))  # Output: 16

# -------------------------------
# 3️⃣ Lambda Function with No Arguments
# -------------------------------
greet = lambda: "Hello Aditya!"
print(greet())  # Output: Hello Aditya!

# -------------------------------
# 4️⃣ Using Lambda with Built-in Functions
# -------------------------------

# ➤ Using with map() → applies function to each item in list
numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x * x, numbers))
print("Squares:", squares)  # Output: [1, 4, 9, 16, 25]

# ➤ Using with filter() → filters list based on condition
even_nums = list(filter(lambda x: x % 2 == 0, numbers))
print("Even Numbers:", even_nums)  # Output: [2, 4]

# ➤ Using with reduce() → reduces list to a single value
from functools import reduce
sum_all = reduce(lambda a, b: a + b, numbers)
print("Sum of all numbers:", sum_all)  # Output: 15

# -------------------------------
# 5️⃣ Lambda with Conditional Expression
# -------------------------------
# Syntax: lambda arguments : expression_if_true if condition else expression_if_false

max_num = lambda a, b: a if a > b else b
print("Maximum =", max_num(10, 20))  # Output: 20

# -------------------------------
# 6️⃣ Lambda inside another Function
# -------------------------------

def multiplier(n):
    # Returns a lambda function that multiplies input by n
    return lambda x: x * n

double = multiplier(2)
triple = multiplier(3)

print("Double of 5 =", double(5))  # Output: 10
print("Triple of 5 =", triple(5))  # Output: 15

# -------------------------------
# 7️⃣ Sorting with Lambda
# -------------------------------

students = [("Aditya", 21), ("Rahul", 20), ("Sneha", 22)]
# Sort by age using lambda
students.sort(key=lambda student: student[1])
print("Sorted by age:", students)
# Output: [('Rahul', 20), ('Aditya', 21), ('Sneha', 22)]

# -------------------------------
# 8️⃣ Lambda vs Normal Function Example
# -------------------------------

# Normal function
def cube(x):
    return x ** 3

# Lambda equivalent
cube_lambda = lambda x: x ** 3

print("Cube (normal):", cube(3))
print("Cube (lambda):", cube_lambda(3))



# ✅ Explanation Summary:

# Lambda functions → small, single-line anonymous functions.

# Syntax: lambda args : expression

# Used with map(), filter(), and reduce() for functional-style programming.

# Conditional lambdas and sorting with lambdas are very common in interviews.

# Next, we’ll move to 👉