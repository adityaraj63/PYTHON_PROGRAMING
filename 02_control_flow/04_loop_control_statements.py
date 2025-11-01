# 🧠 Topic: Loop Control Statements
# Definition: Loop control statements change the normal flow of loops.
# They are used to skip iterations, stop loops, or create placeholders.

# There are 3 main control statements:
# 1️⃣ break → immediately exits the loop
# 2️⃣ continue → skips the current iteration
# 3️⃣ pass → does nothing (used as a placeholder)

# -------------------------------
# 1️⃣ break Statement
# -------------------------------
# Used to stop the loop completely when a condition is met.

for i in range(1, 11):
    if i == 6:
        print("Loop stopped at", i)
        break  # stops loop immediately
    print(i)

# Output:
# 1
# 2
# 3
# 4
# 5
# Loop stopped at 6

# -------------------------------
# 2️⃣ continue Statement
# -------------------------------
# Used to skip the current iteration and move to the next one.

for i in range(1, 11):
    if i == 5:
        continue  # skips printing 5
    print(i)

# Output:
# 1
# 2
# 3
# 4
# 6
# 7
# 8
# 9
# 10

# -------------------------------
# 3️⃣ pass Statement
# -------------------------------
# Used as a placeholder when a statement is syntactically required but no action is needed.

for i in range(1, 6):
    if i == 3:
        pass  # does nothing, just a placeholder
    print("Value is:", i)

# Output:
# Value is: 1
# Value is: 2
# Value is: 3
# Value is: 4
# Value is: 5

# -------------------------------
# 4️⃣ else with Loop
# -------------------------------
# The else block runs if the loop finishes normally (without break).

for i in range(1, 6):
    print(i)
else:
    print("Loop completed successfully ✅")

# -------------------------------
# 5️⃣ break with else Example
# -------------------------------
# If loop breaks early, else will NOT run.

for i in range(1, 6):
    if i == 3:
        break
    print(i)
else:
    print("This else will not execute because of break")

# -------------------------------
# 6️⃣ Using continue in while loop
# -------------------------------

count = 0
while count < 5:
    count += 1
    if count == 3:
        continue  # skip printing 3
    print("Count:", count)

# -------------------------------
# 7️⃣ Using break in while loop
# -------------------------------

num = 1
while num <= 10:
    if num == 7:
        print("Loop stopped at", num)
        break
    print(num)
    num += 1


# ✅ Explanation Summary:

# break → exits loop immediately.

# continue → skips current iteration.

# pass → placeholder (does nothing).

# else after loop runs only if loop finishes normally.