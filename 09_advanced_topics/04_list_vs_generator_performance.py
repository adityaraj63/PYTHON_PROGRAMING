# 🧠 Topic: List vs Generator Performance
# Definition:
# - Lists store all values in memory at once.
# - Generators produce values one at a time, saving memory and improving performance.

import sys
import time

# -------------------------------------------------------
# Example 1️⃣ : Memory Usage Comparison
# -------------------------------------------------------

def create_list(n):
    """Returns a list with numbers 0 to n-1."""
    return [i for i in range(n)]

def create_generator(n):
    """Yields numbers 0 to n-1 one by one."""
    for i in range(n):
        yield i

# Create both
list_data = create_list(1000000)
gen_data = create_generator(1000000)

print("💾 Memory Usage:")
print("List:", sys.getsizeof(list_data), "bytes")
print("Generator:", sys.getsizeof(gen_data), "bytes")

# -------------------------------------------------------
# Example 2️⃣ : Execution Time Comparison
# -------------------------------------------------------

def sum_using_list():
    start = time.time()
    sum([i for i in range(1000000)])
    end = time.time()
    return end - start

def sum_using_generator():
    start = time.time()
    sum(i for i in range(1000000))
    end = time.time()
    return end - start

print("\n⏱️ Performance Test:")
print("List time:", sum_using_list(), "seconds")
print("Generator time:", sum_using_generator(), "seconds")

# -------------------------------------------------------
# Example 3️⃣ : Explanation Demo
# -------------------------------------------------------

print("\n💡 Explanation Demo:")
list_comp = [x * 2 for x in range(5)]
gen_comp = (x * 2 for x in range(5))

print("List comprehension result:", list_comp)
print("Generator comprehension result:", gen_comp)  # Shows generator object

print("Iterating generator values:")
for val in gen_comp:
    print(val)



# 🧾 Explanation
# Concept	Description
# List	Stores all data in memory at once (faster to access, uses more RAM)
# Generator	Produces data on demand using yield (saves memory)
# sys.getsizeof()	Shows memory used by an object
# sum()	Built-in function to sum values (can take both list and generator)