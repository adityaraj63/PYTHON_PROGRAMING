# 🧠 Topic: Sets in Python
# Definition: A Set is an unordered collection of unique elements.
# Sets automatically remove duplicate values and do not support indexing or slicing.

# -------------------------------
# 1️⃣ Creating Sets
# -------------------------------

# Empty set
empty_set = set()  # use set(), not {} because {} creates a dictionary
print("Empty set:", empty_set)

# Set with elements
numbers = {1, 2, 3, 4, 5}
print("Numbers set:", numbers)

# Set with duplicate values (duplicates are removed automatically)
dup_set = {1, 2, 2, 3, 3, 4}
print("Duplicates removed:", dup_set)

# Set with mixed data types
mixed = {10, "Python", 3.14, True}
print("Mixed set:", mixed)

# -------------------------------
# 2️⃣ Accessing Elements
# -------------------------------
# ❌ Sets do not support indexing or slicing because they are unordered.
# ✅ You can loop through a set.

for item in numbers:
    print("Item:", item)

# -------------------------------
# 3️⃣ Adding and Removing Elements
# -------------------------------

fruits = {"apple", "banana", "cherry"}
print("Original set:", fruits)

# Add a single element
fruits.add("mango")
print("After add:", fruits)

# Add multiple elements using update()
fruits.update(["orange", "kiwi"])
print("After update:", fruits)

# Remove an element (error if not found)
fruits.remove("banana")
print("After remove:", fruits)

# Discard (no error if not found)
fruits.discard("banana")  # does nothing if "banana" not found
print("After discard:", fruits)

# Remove random element using pop()
removed = fruits.pop()
print("Removed element:", removed)
print("After pop:", fruits)

# Clear all elements
fruits.clear()
print("After clear:", fruits)

# -------------------------------
# 4️⃣ Set Operations (Mathematical)
# -------------------------------

set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

# Union → combines all unique elements
print("Union:", set_a | set_b)  # or set_a.union(set_b)

# Intersection → common elements
print("Intersection:", set_a & set_b)  # or set_a.intersection(set_b)

# Difference → elements in A but not in B
print("Difference (A-B):", set_a - set_b)  # or set_a.difference(set_b)

# Symmetric Difference → elements not common in both
print("Symmetric Difference:", set_a ^ set_b)  # or set_a.symmetric_difference(set_b)

# -------------------------------
# 5️⃣ Membership Testing
# -------------------------------
# Checking if an element exists in a set

cities = {"Delhi", "Mumbai", "Pune", "Goa"}
print("Is Delhi in cities?", "Delhi" in cities)
print("Is Jaipur in cities?", "Jaipur" in cities)

# -------------------------------
# 6️⃣ Set Methods
# -------------------------------

A = {1, 2, 3}
B = {3, 4, 5}

print("A is subset of B?", A.issubset(B))
print("A is superset of B?", A.issuperset(B))
print("A and B are disjoint?", A.isdisjoint(B))

# -------------------------------
# 7️⃣ Frozen Set (Immutable Set)
# -------------------------------
# A frozen set is an immutable version of a set (you can’t modify it).

frozen = frozenset({1, 2, 3, 4})
print("Frozen set:", frozen)

# ❌ The following will cause an error if uncommented
# frozen.add(5)

# -------------------------------
# 8️⃣ Practical Example: Removing Duplicates from a List
# -------------------------------

numbers = [1, 2, 2, 3, 3, 4, 5, 5]
unique_numbers = list(set(numbers))
print("Unique numbers from list:", unique_numbers)



# ✅ Explanation Summary:

# Set → unordered, unindexed, unique elements only.

# Created using {} or set().

# Cannot contain duplicates or mutable types like lists.

# Supports union, intersection, difference, and membership tests.

# Frozen set → immutable version of a set.

# Useful for duplicate removal and fast membership checks.