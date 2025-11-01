# 🧠 Topic: List Comprehensions in Python
# Definition: A list comprehension is a concise way to create a new list by applying an expression to each item in an iterable (like list, string, range, etc).

# Syntax:
# new_list = [expression for item in iterable if condition]

# -------------------------------
# 1️⃣ Basic Example
# -------------------------------

# Create a list of numbers from 1 to 5
numbers = [x for x in range(1, 6)]
print("Numbers:", numbers)

# Equivalent normal loop:
# numbers = []
# for x in range(1, 6):
#     numbers.append(x)

# -------------------------------
# 2️⃣ Apply Expression
# -------------------------------
# Example: Create list of squares

squares = [x**2 for x in range(1, 6)]
print("Squares:", squares)

# Example: Double each number
doubles = [x * 2 for x in range(1, 6)]
print("Doubles:", doubles)

# -------------------------------
# 3️⃣ Using Condition (if)
# -------------------------------
# Example: Keep only even numbers

evens = [x for x in range(10) if x % 2 == 0]
print("Even numbers:", evens)

# Example: Convert to uppercase if word starts with 'p'
words = ["python", "java", "perl", "php", "ruby"]
p_words = [word.upper() for word in words if word.startswith('p')]
print("Words starting with 'p':", p_words)

# -------------------------------
# 4️⃣ Nested List Comprehension
# -------------------------------
# Example: Create a 2D list (matrix)
matrix = [[j for j in range(3)] for i in range(3)]
print("Matrix:", matrix)

# Example: Flatten a 2D list
flat = [num for row in matrix for num in row]
print("Flattened list:", flat)

# -------------------------------
# 5️⃣ Using if-else in Expression
# -------------------------------
# Example: Label numbers as Even or Odd

labels = ["Even" if x % 2 == 0 else "Odd" for x in range(1, 6)]
print("Even/Odd labels:", labels)

# -------------------------------
# 6️⃣ Working with Strings
# -------------------------------
# Example: Extract vowels from a string

text = "python programming"
vowels = [ch for ch in text if ch in "aeiou"]
print("Vowels in text:", vowels)

# -------------------------------
# 7️⃣ List Comprehension with Functions
# -------------------------------

def square(n):
    return n * n

nums = [1, 2, 3, 4]
squares_func = [square(x) for x in nums]
print("Squares using function:", squares_func)

# -------------------------------
# 8️⃣ Combining Two Lists
# -------------------------------
# Example: Create pairs (x, y) for two lists

list1 = [1, 2, 3]
list2 = ['a', 'b', 'c']
pairs = [(x, y) for x in list1 for y in list2]
print("Pairs:", pairs)

# -------------------------------
# 9️⃣ Filtering with Multiple Conditions
# -------------------------------

nums = [1, 2, 3, 4, 5, 6, 7, 8, 9]
filtered = [x for x in nums if x % 2 == 0 and x > 4]
print("Filtered (even & >4):", filtered)

# -------------------------------
# 🔟 Dictionary and Set Comprehensions (Bonus)
# -------------------------------

# Dictionary Comprehension
square_dict = {x: x**2 for x in range(1, 6)}
print("Dictionary Comprehension:", square_dict)

# Set Comprehension
unique_squares = {x**2 for x in [1, 2, 2, 3, 3, 4]}
print("Set Comprehension:", unique_squares)



# ✅ Explanation Summary:

# List Comprehension = [expression for item in iterable if condition]

# Short, readable way to:

# Transform items

# Filter elements

# Apply logic (if-else)

# Handle nested loops

# Also works for dictionary and set creation.

# 🧩 Advantages:

# Faster and cleaner than normal loops

# Reduces code size

# Great for data processing and transformations