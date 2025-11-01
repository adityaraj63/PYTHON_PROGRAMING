# 🧠 Topic: Nested Loops and Pattern Printing
# Definition: A nested loop means having one loop inside another.
# It is mainly used for working with 2D data or printing patterns.

# -------------------------------
# 1️⃣ Basic Nested Loop Example
# -------------------------------

for i in range(1, 4):  # Outer loop
    for j in range(1, 4):  # Inner loop
        print(f"i = {i}, j = {j}")  # Inner loop executes completely for each outer iteration

# -------------------------------
# 2️⃣ Printing Square Pattern
# -------------------------------
# Example: print 4x4 stars
# Output:
# ****
# ****
# ****
# ****

for i in range(4):  # Outer loop → rows
    for j in range(4):  # Inner loop → columns
        print("*", end="")  # Print stars in same line
    print()  # Moves to next line after each row

# -------------------------------
# 3️⃣ Right-Angled Triangle Pattern
# -------------------------------
# Output:
# *
# **
# ***
# ****

for i in range(1, 5):  # Number of rows
    for j in range(i):  # Number of columns increases with each row
        print("*", end="")
    print()

# -------------------------------
# 4️⃣ Inverted Right-Angled Triangle
# -------------------------------
# Output:
# ****
# ***
# **
# *

for i in range(4, 0, -1):  # Start from 4 down to 1
    for j in range(i):
        print("*", end="")
    print()

# -------------------------------
# 5️⃣ Pyramid Pattern
# -------------------------------
# Output:
#    *
#   ***
#  *****
# *******

rows = 4
for i in range(1, rows + 1):
    print(" " * (rows - i), end="")  # Print spaces
    print("*" * (2 * i - 1))  # Print stars

# -------------------------------
# 6️⃣ Number Pyramid Pattern
# -------------------------------
# Output:
# 1
# 12
# 123
# 1234

for i in range(1, 5):
    for j in range(1, i + 1):
        print(j, end="")
    print()

# -------------------------------
# 7️⃣ Multiplication Table (Nested Loop)
# -------------------------------
# Prints 1 to 5 multiplication tables

for i in range(1, 6):  # Outer loop for numbers
    print(f"Table of {i}")
    for j in range(1, 11):  # Inner loop for multiplication
        print(f"{i} x {j} = {i * j}")
    print()  # Blank line after each table

# -------------------------------
# 8️⃣ Using nested loops for 2D Lists
# -------------------------------

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for row in matrix:
    for item in row:
        print(item, end=" ")
    print()  # New line after each row



# ✅ Explanation Summary:

# Nested Loop → One loop inside another.

# Used for patterns, tables, and 2D data structures.

# The outer loop controls rows; the inner loop controls columns.

# Common usage: pattern printing, matrices, and logic building.