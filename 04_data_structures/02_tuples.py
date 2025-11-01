# 🧠 Topic: Tuples in Python
# Definition: A Tuple is an ordered, immutable collection of items. 
# Once a tuple is created, its elements cannot be changed, added, or removed.

# -------------------------------
# 1️⃣ Creating Tuples
# -------------------------------

# Empty tuple
empty_tuple = ()
print("Empty tuple:", empty_tuple)

# Tuple with elements
numbers = (10, 20, 30, 40)
print("Numbers:", numbers)

# Tuple with mixed data types
mixed = (1, "Python", 3.14, True)
print("Mixed tuple:", mixed)

# Tuple with one element (IMPORTANT → add a comma!)
single_element = (5,)
print("Single element tuple:", single_element)

# Without parentheses (tuple packing)
packed_tuple = 10, 20, 30
print("Packed tuple:", packed_tuple)

# -------------------------------
# 2️⃣ Accessing Tuple Elements
# -------------------------------
# Indexing and slicing work same as lists

fruits = ("apple", "banana", "cherry", "date")
print("First fruit:", fruits[0])
print("Last fruit:", fruits[-1])
print("Sliced fruits:", fruits[1:3])

# -------------------------------
# 3️⃣ Tuple is Immutable
# -------------------------------
# You cannot modify a tuple’s elements once created

# ❌ This will cause an error if you uncomment
# fruits[0] = "mango"

# But you can create a new tuple using concatenation
new_fruits = fruits + ("mango",)
print("New tuple:", new_fruits)

# -------------------------------
# 4️⃣ Tuple Operations
# -------------------------------

numbers = (1, 2, 3, 4, 5)
print("Length:", len(numbers))
print("Max:", max(numbers))
print("Min:", min(numbers))
print("Sum:", sum(numbers))

# Count occurrences of an element
print("Count of 2:", numbers.count(2))

# Find index of an element
print("Index of 4:", numbers.index(4))

# -------------------------------
# 5️⃣ Tuple Packing and Unpacking
# -------------------------------

# Packing: grouping values into a tuple
person = ("Aditya", 21, "India")
print("Person Tuple:", person)

# Unpacking: assigning tuple values to variables
name, age, country = person
print("Name:", name)
print("Age:", age)
print("Country:", country)

# -------------------------------
# 6️⃣ Nested Tuples
# -------------------------------

nested_tuple = ((1, 2), (3, 4), (5, 6))
print("Nested Tuple:", nested_tuple)
print("Access element:", nested_tuple[1][0])  # 3

# -------------------------------
# 7️⃣ Iterating Through Tuples
# -------------------------------

colors = ("red", "green", "blue")
for color in colors:
    print("Color:", color)

# Using enumerate() for index and value
for index, color in enumerate(colors):
    print(f"Index {index} → {color}")

# -------------------------------
# 8️⃣ Tuple vs List
# -------------------------------
# ✅ Tuple is immutable (cannot be changed)
# ✅ Tuple is faster and memory efficient
# ✅ Tuple can be used as keys in dictionaries (lists cannot)
# ❌ Tuple cannot be modified once created

# Example of list vs tuple
my_list = [1, 2, 3]
my_tuple = (1, 2, 3)

print("Type of my_list:", type(my_list))
print("Type of my_tuple:", type(my_tuple))

# -------------------------------
# 9️⃣ Converting Between Lists and Tuples
# -------------------------------

# Convert tuple to list
tuple_data = (10, 20, 30)
list_data = list(tuple_data)
list_data.append(40)
print("Converted list:", list_data)

# Convert list to tuple
tuple_again = tuple(list_data)
print("Converted back to tuple:", tuple_again)

# -------------------------------
# 🔟 Tuple Inside a List Example
# -------------------------------

students = [("Aditya", 21), ("Rahul", 22), ("Simran", 20)]
for name, age in students:
    print(f"Name: {name}, Age: {age}")



# ✅ Explanation Summary:

# Tuple → Ordered, Immutable, allows duplicates.

# Created using ( ) or without parentheses.

# Immutable — cannot modify after creation.

# Supports indexing, slicing, iteration, packing/unpacking.

# Faster than lists and can be used as dictionary keys.

# Can convert between list ↔ tuple when needed.