# 🧠 Topic: Dictionaries in Python
# Definition: A Dictionary is an unordered, mutable collection of key-value pairs.
# Keys must be unique and immutable (like strings, numbers, or tuples).

# -------------------------------
# 1️⃣ Creating Dictionaries
# -------------------------------

# Empty dictionary
empty_dict = {}
print("Empty dictionary:", empty_dict)

# Dictionary with data
student = {
    "name": "Aditya",
    "age": 21,
    "course": "B.Tech CSE",
    "skills": ["Python", "Java"]
}
print("Student dictionary:", student)

# Using dict() constructor
person = dict(name="Rahul", age=22, country="India")
print("Person dictionary:", person)

# -------------------------------
# 2️⃣ Accessing Values
# -------------------------------

# Access value using key
print("Name:", student["name"])

# Using get() method (avoids KeyError if key not found)
print("Course:", student.get("course"))
print("Address (not found):", student.get("address", "Not available"))

# -------------------------------
# 3️⃣ Modifying Dictionary
# -------------------------------

# Update value
student["age"] = 22
print("Updated age:", student)

# Add new key-value pair
student["college"] = "Parul University"
print("After adding college:", student)

# Update multiple values at once
student.update({"age": 23, "city": "Vadodara"})
print("After update:", student)

# -------------------------------
# 4️⃣ Removing Elements
# -------------------------------

# Remove a specific key using pop()
removed = student.pop("city")
print("Removed city:", removed)
print("After pop:", student)

# Remove last inserted key-value pair using popitem()
student.popitem()
print("After popitem:", student)

# Delete key using del keyword
del student["age"]
print("After del:", student)

# Clear all items
student.clear()
print("After clear:", student)

# -------------------------------
# 5️⃣ Looping Through Dictionaries
# -------------------------------

person = {
    "name": "Simran",
    "age": 20,
    "country": "India"
}

# Loop through keys
for key in person:
    print("Key:", key)

# Loop through values
for value in person.values():
    print("Value:", value)

# Loop through key-value pairs
for key, value in person.items():
    print(f"{key} → {value}")

# -------------------------------
# 6️⃣ Dictionary Methods
# -------------------------------

employee = {"id": 101, "name": "Rohit", "dept": "IT"}

print("Keys:", employee.keys())
print("Values:", employee.values())
print("Items:", employee.items())

# Copy dictionary
copy_emp = employee.copy()
print("Copied dictionary:", copy_emp)

# -------------------------------
# 7️⃣ Nested Dictionaries
# -------------------------------
# Dictionary inside a dictionary (like JSON format)

company = {
    "emp1": {"name": "Aditya", "age": 21, "role": "Developer"},
    "emp2": {"name": "Rahul", "age": 22, "role": "Designer"},
    "emp3": {"name": "Simran", "age": 20, "role": "Tester"}
}

print("Company dictionary:", company)
print("Access emp1 name:", company["emp1"]["name"])

# Loop through nested dictionary
for emp_id, emp_info in company.items():
    print(f"\nEmployee ID: {emp_id}")
    for key, value in emp_info.items():
        print(f"{key}: {value}")

# -------------------------------
# 8️⃣ Dictionary Comprehension
# -------------------------------
# Like list comprehension but for key-value pairs

# Example 1: Create dictionary of squares
squares = {x: x**2 for x in range(1, 6)}
print("Squares dictionary:", squares)

# Example 2: Convert two lists into dictionary
keys = ["name", "age", "city"]
values = ["Aditya", 21, "Vadodara"]
my_dict = {keys[i]: values[i] for i in range(len(keys))}
print("Created from two lists:", my_dict)

# -------------------------------
# 9️⃣ Check Existence of Key
# -------------------------------

if "name" in my_dict:
    print("Key 'name' exists in my_dict")

if "salary" not in my_dict:
    print("Key 'salary' does not exist")

# -------------------------------
# 🔟 Merging Two Dictionaries
# -------------------------------

dict1 = {"a": 1, "b": 2}
dict2 = {"b": 3, "c": 4}

# Using update()
merged1 = dict1.copy()
merged1.update(dict2)
print("Merged using update:", merged1)

# Using | (Python 3.9+)
merged2 = dict1 | dict2
print("Merged using | operator:", merged2)



# ✅ Explanation Summary:

# Dictionary → Key-Value pairs, mutable, unordered.

# Keys must be unique & immutable, values can be any type.

# Supports CRUD operations: Create, Read, Update, Delete.

# Powerful methods like .get(), .update(), .pop(), .items().

# Nested dictionaries → store structured data like JSON.

# Supports dictionary comprehension for fast creation.

# Next in your structure 👇