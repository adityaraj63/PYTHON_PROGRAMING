# 🧠 Topic: if-else Statements in Python
# Definition: Control flow statements decide which block of code executes based on conditions.
# The `if`, `elif`, and `else` statements let your program make decisions dynamically.

# 💬 Example Explanation:
# Below examples show how to use if, elif, and else for conditional logic.

# -------------------------------
# 1️⃣ Simple if Statement
# -------------------------------
# Used when you want to execute code only if a condition is True.

age = 20

if age >= 18:
    print("You are an adult.")  # Executes if condition is True

# -------------------------------
# 2️⃣ if-else Statement
# -------------------------------
# if condition is True → executes if-block, else → executes else-block.

number = int(input("Enter a number: "))

if number % 2 == 0:
    print(f"{number} is Even.")
else:
    print(f"{number} is Odd.")

# -------------------------------
# 3️⃣ if-elif-else Ladder
# -------------------------------
# Used to check multiple conditions in sequence.

marks = int(input("Enter your marks: "))

if marks >= 90:
    print("Grade: A+")
elif marks >= 75:
    print("Grade: A")
elif marks >= 60:
    print("Grade: B")
elif marks >= 40:
    print("Grade: C")
else:
    print("Grade: Fail")

# -------------------------------
# 4️⃣ Nested if Statements
# -------------------------------
# if inside another if → useful for checking multiple related conditions.

username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin":
    if password == "1234":
        print("Login Successful ✅")
    else:
        print("Incorrect Password ❌")
else:
    print("User not found ❌")

# -------------------------------
# 5️⃣ Short-Hand if and if-else
# -------------------------------
# Used when you want to write simple conditions in one line.

a = 10
b = 20

# Short-hand if
if a < b: print("a is smaller than b")

# Short-hand if-else (Ternary Operator)
print("a is greater") if a > b else print("b is greater")



# ✅ Explanation Summary:

# if → Executes block only if condition is True.

# elif → Used for multiple condition checks.

# else → Executes when all conditions are False.

# You can nest if statements or write short-hand versions for simplicity.

# Use ==, >, <, >=, <=, and logical operators (and, or, not) in conditions.