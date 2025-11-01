# 🧠 Topic: random module
# Used for generating random numbers

import random

# Random integer between 1 and 10
print("Random Integer:", random.randint(1, 10))

# Random float between 0 and 1
print("Random Float:", random.random())

# Random choice from a list
fruits = ["apple", "banana", "cherry", "mango"]
print("Random Fruit:", random.choice(fruits))

# Shuffle a list
random.shuffle(fruits)
print("Shuffled List:", fruits)

# Sample without replacement
print("Random Sample (2 fruits):", random.sample(fruits, 2))
