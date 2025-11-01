# 🧠 Topic: Python Iterators
# Definition:
# - An iterator is an object that can be iterated (looped) upon using next().
# - It implements two special methods: __iter__() and __next__().

# -------------------------------------------------------
# Example 1️⃣ : Basic Iterator from Iterable
# -------------------------------------------------------

numbers = [10, 20, 30]
iterator = iter(numbers)  # Convert list into an iterator

print(next(iterator))  # 10
print(next(iterator))  # 20
print(next(iterator))  # 30
# print(next(iterator))  # Uncomment -> StopIteration (no more items)


# -------------------------------------------------------
# Example 2️⃣ : Custom Iterator Class
# -------------------------------------------------------

class Countdown:
    """Iterator that counts down from a given number."""
    
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self  # Iterator object returns itself

    def __next__(self):
        if self.current <= 0:
            raise StopIteration  # Stop when we reach 0
        num = self.current
        self.current -= 1
        return num

# Using the custom iterator
print("\n🚀 Countdown using custom iterator:")
for num in Countdown(5):
    print(num)


# -------------------------------------------------------
# Example 3️⃣ : Understanding Iterables vs Iterators
# -------------------------------------------------------

# A list is an iterable (can be looped over)
my_list = [1, 2, 3]

# Convert it into an iterator
my_iter = iter(my_list)

print("\n✅ Iterable vs Iterator Example:")
print("Iterable:", my_list)
print("Iterator next() values:", next(my_iter), next(my_iter), next(my_iter))



# 🧾 Explanation
# Concept	Description
# Iterable	Any object that can return an iterator using iter() (e.g., list, tuple, string)
# Iterator	Object with __iter__() and __next__() methods
# StopIteration	Signals that an iterator has no more items
# next()	Returns next item from iterator
# for loop	Internally calls iter() and next() on objects