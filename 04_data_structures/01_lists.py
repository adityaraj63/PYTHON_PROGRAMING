# 🧠 Topic: Lists in Python
# Definition: A List is an ordered, mutable (changeable) collection of items in Python.
# Lists can store elements of different data types such as int, float, string, etc.

# 💬 You create a list using square brackets [ ].

# -------------------------------
# 1️⃣ Creating Lists
# -------------------------------

# Empty list
empty_list = []
print("Empty list:", empty_list)

# List of integers
numbers = [10, 20, 30, 40, 50]
print("Numbers:", numbers)

# List of strings
names = ["Aditya", "Rahul", "Simran"]
print("Names:", names)

# Mixed data types
mixed = [10, "Python", 3.14, True]
print("Mixed list:", mixed)

# Nested list (list inside list)
nested = [[1, 2], [3, 4]]
print("Nested list:", nested)


# -------------------------------
# 2️⃣ Accessing List Elements (Indexing)
# -------------------------------
# Indexing starts from 0 (left to right) and -1 (right to left).

fruits = ["apple", "banana", "cherry", "date"]
print("First fruit:", fruits[0])     # apple
print("Last fruit:", fruits[-1])     # date
print("Second last fruit:", fruits[-2])  # cherry


# -------------------------------
# 3️⃣ List Slicing
# -------------------------------
# Syntax: list[start:end:step]

print("First two fruits:", fruits[0:2])    # ['apple', 'banana']
print("Fruits from 2nd to end:", fruits[1:])  # ['banana', 'cherry', 'date']
print("All fruits with step 2:", fruits[::2])  # ['apple', 'cherry']


# -------------------------------
# 4️⃣ Modifying Lists
# -------------------------------

fruits[1] = "blueberry"  # change element at index 1
print("Modified fruits:", fruits)

# Add new element at end using append()
fruits.append("mango")
print("After append:", fruits)

# Insert element at specific index
fruits.insert(2, "kiwi")
print("After insert:", fruits)

# Extend list with another list
fruits.extend(["pear", "grape"])
print("After extend:", fruits)


# -------------------------------
# 5️⃣ Removing Elements
# -------------------------------

# Remove by value
fruits.remove("apple")
print("After remove:", fruits)

# Remove last element using pop()
fruits.pop()
print("After pop:", fruits)

# Remove element at index
fruits.pop(1)
print("After pop(1):", fruits)

# Delete using del keyword
del fruits[0]
print("After del:", fruits)

# Clear entire list
fruits.clear()
print("After clear:", fruits)


# -------------------------------
# 6️⃣ List Functions and Methods
# -------------------------------

numbers = [5, 2, 8, 1, 9]
print("Length:", len(numbers))       # 5
print("Max:", max(numbers))          # 9
print("Min:", min(numbers))          # 1
print("Sum:", sum(numbers))          # 25
print("Sorted:", sorted(numbers))    # [1, 2, 5, 8, 9]
print("Original list:", numbers)     # [5, 2, 8, 1, 9]


# -------------------------------
# 7️⃣ Looping Through a List
# -------------------------------

names = ["Aditya", "Rahul", "Simran"]
for name in names:
    print("Hello,", name)

# Using enumerate() for index + value
for index, name in enumerate(names):
    print(f"Index {index} → {name}")


# -------------------------------
# 8️⃣ List Comprehension
# -------------------------------
# Short way to create lists using loops.

# Example: create a list of squares
squares = [x**2 for x in range(1, 6)]
print("Squares:", squares)

# Filter even numbers
evens = [x for x in range(10) if x % 2 == 0]
print("Even numbers:", evens)


# -------------------------------
# 9️⃣ Copying Lists
# -------------------------------

list1 = [1, 2, 3]
list2 = list1  # both refer to same memory
list3 = list1.copy()  # creates a new copy

list1.append(4)
print("list1:", list1)
print("list2 (same memory):", list2)
print("list3 (separate copy):", list3)


# -------------------------------
# 🔟 Nested Lists Access
# -------------------------------

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Matrix:", matrix)
print("Element at row 2, col 3:", matrix[1][2])  # 6

# Using nested loops
for row in matrix:
    for val in row:
        print(val, end=" ")
    print()



# ✅ Explanation Summary:

# List → ordered, changeable, allows duplicates.

# Created with [ ].

# Supports indexing, slicing, loops, functions, and comprehensions.

# Common methods: .append(), .insert(), .extend(), .remove(), .pop(), .clear(), .copy()

# Lists can be nested (used for matrices or 2D data).