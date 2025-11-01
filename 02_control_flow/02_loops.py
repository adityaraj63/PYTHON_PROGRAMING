# 🧠 Topic: Loops in Python
# Definition: Loops are used to execute a block of code repeatedly as long as a condition is True.

# There are 2 main types of loops in Python:
# 1️⃣ for loop — Used to iterate over a sequence (like list, string, range).
# 2️⃣ while loop — Used when you want to loop until a condition becomes False.

# -------------------------------
# 1️⃣ for Loop
# -------------------------------

# Example 1: Print numbers from 1 to 5
for i in range(1, 6):  # range(start, stop) → stop is excluded
    print(i)

# Example 2: Loop through a string
for char in "Python":
    print(char)

# Example 3: Loop through a list
fruits = ["apple", "banana", "mango"]
for fruit in fruits:
    print(f"I like {fruit}")

# Example 4: Using range with step
for i in range(0, 11, 2):  # prints even numbers from 0 to 10
    print(i)

# -------------------------------
# 2️⃣ while Loop
# -------------------------------
# Executes a block as long as the condition is True

count = 1
while count <= 5:
    print("Count =", count)
    count += 1  # increment to avoid infinite loop

# -------------------------------
# 3️⃣ break and continue
# -------------------------------

# break → exit loop immediately
# continue → skip current iteration and continue next

for i in range(1, 10):
    if i == 5:
        break  # stops loop when i == 5
    print(i)
print("Loop stopped at 5")

for i in range(1, 10):
    if i == 5:
        continue  # skips 5
    print(i)

# -------------------------------
# 4️⃣ Nested Loops
# -------------------------------
# Loop inside another loop

for i in range(1, 4):
    for j in range(1, 4):
        print(f"({i}, {j})", end=" ")
    print()  # newline after inner loop

# -------------------------------
# 5️⃣ else with Loops
# -------------------------------
# else part runs only if loop completes normally (no break)

for i in range(1, 5):
    print(i)
else:
    print("Loop completed successfully ✅")

# -------------------------------
# 6️⃣ Infinite Loop Example (Be careful ⚠️)
# -------------------------------
# Uncomment below lines to see infinite loop (Press Ctrl+C to stop)
# while True:
#     print("This will run forever!")



# ✅ Explanation Summary:

# for loop → Best for iterating over a sequence (range, list, string).

# while loop → Runs until a condition becomes False.

# break → Exits the loop early.

# continue → Skips current iteration.

# else → Runs only if loop finishes without break.

# Be careful with infinite loops (while True).