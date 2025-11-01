# 🧠 Topic: Python Generators
# Definition:
# - A generator is a special function that returns an iterator using the 'yield' keyword.
# - It allows you to iterate over data without storing the entire data in memory.

# -------------------------------------------------------
# Example 1️⃣ : Basic Generator
# -------------------------------------------------------

def count_up_to(n):
    """Generator that yields numbers from 1 to n."""
    count = 1
    while count <= n:
        yield count  # 'yield' returns value and pauses the function
        count += 1

# Using the generator
for number in count_up_to(5):
    print(number)

# Output: 1 2 3 4 5


# -------------------------------------------------------
# Example 2️⃣ : Generator vs Normal Function
# -------------------------------------------------------

# Normal function returns a complete list (uses more memory)
def create_list(n):
    return [i for i in range(n)]

# Generator yields one value at a time (memory efficient)
def create_generator(n):
    for i in range(n):
        yield i

print("\n💡 Memory efficient demonstration:")
nums_list = create_list(5)
nums_gen = create_generator(5)

print("List output:", nums_list)
print("Generator output:", list(nums_gen))  # Convert generator to list


# -------------------------------------------------------
# Example 3️⃣ : Using next() with Generator
# -------------------------------------------------------

def simple_gen():
    yield "A"
    yield "B"
    yield "C"

g = simple_gen()
print("\nUsing next() manually:")
print(next(g))  # A
print(next(g))  # B
print(next(g))  # C
# print(next(g))  # Uncommenting this will raise StopIteration


# -------------------------------------------------------
# Example 4️⃣ : Infinite Generator
# -------------------------------------------------------

def infinite_counter(start=1):
    while True:
        yield start
        start += 1

# To prevent infinite loop, we use break
print("\n🚀 Infinite Generator Example (first 5 numbers):")
for num in infinite_counter():
    if num > 5:
        break
    print(num)



# 🧾 Explanation
# Concept	Meaning
# yield	Returns a value temporarily and pauses function state
# Generator Function	Function with at least one yield statement
# next()	Fetches next value from a generator
# StopIteration	Raised when no more items are left in the generator