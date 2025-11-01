# 🧠 Topic: Built-in Modules in Python
# Definition:
# Built-in modules are pre-installed libraries that come with Python and provide ready-to-use functions for math, random numbers, system tasks, etc.

# 📘 Example 1: math module
import math

print("📐 Math Module Examples:")
print("Square root of 16:", math.sqrt(16))
print("Factorial of 5:", math.factorial(5))
print("Power (2^5):", math.pow(2, 5))
print("Value of pi:", math.pi)
print("Floor of 3.9:", math.floor(3.9))
print("Ceil of 3.1:", math.ceil(3.1))
print()

# 📘 Example 2: random module
import random

print("🎲 Random Module Examples:")
print("Random number between 1 and 10:", random.randint(1, 10))
print("Random floating number:", random.random())
print("Random choice from list:", random.choice(['apple', 'banana', 'cherry']))
print()

# 📘 Example 3: datetime module
import datetime

print("🕒 Datetime Module Examples:")
current_time = datetime.datetime.now()
print("Current Date and Time:", current_time)
print("Year:", current_time.year)
print("Month:", current_time.month)
print("Day:", current_time.day)
print()

# 📘 Example 4: os module
import os

print("💻 OS Module Examples:")
print("Current Working Directory:", os.getcwd())
print("List of files in current directory:", os.listdir())
# os.mkdir("new_folder")  # Uncomment to create a folder named 'new_folder'
# os.rmdir("new_folder")  # Uncomment to remove a folder named 'new_folder'
print()

# 📘 Example 5: sys module
import sys

print("🧩 Sys Module Examples:")
print("Python Version:", sys.version)
print("Platform:", sys.platform)
print("Path where Python looks for modules:", sys.path)
print()

# 📘 Example 6: statistics module
import statistics

data = [5, 10, 15, 20, 25]
print("📊 Statistics Module Examples:")
print("Mean:", statistics.mean(data))
print("Median:", statistics.median(data))
print("Standard Deviation:", statistics.stdev(data))



# 🧾 Explanation:
# Module	Purpose
# math	Mathematical operations (sqrt, factorial, pi, etc.)
# random	Generate random numbers or choices
# datetime	Work with date and time
# os	Interact with the operating system (folders, paths)
# sys	Access system info and Python interpreter details
# statistics	Perform statistical calculations