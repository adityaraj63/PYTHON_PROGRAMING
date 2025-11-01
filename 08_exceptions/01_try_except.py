# 🧠 Topic: Basic Exception Handling in Python
# Definition:
# Exception handling helps us deal with runtime errors (like division by zero, file not found, etc.)
# using try, except, else, and finally blocks.

# --------------------------------------------
# Example 1️⃣ : Simple try-except
# --------------------------------------------
try:
    num1 = int(input("Enter numerator: "))
    num2 = int(input("Enter denominator: "))
    result = num1 / num2
    print(f"✅ Result = {result}")
except ZeroDivisionError:
    print("❌ Error: Cannot divide by zero!")
except ValueError:
    print("❌ Error: Please enter numbers only!")

# --------------------------------------------
# Example 2️⃣ : Using multiple exceptions
# --------------------------------------------
print("\n--- Multiple Exceptions Example ---")
try:
    x = int("hello")  # invalid conversion
except (ValueError, TypeError):
    print("⚠️ ValueError or TypeError occurred!")

# --------------------------------------------
# Example 3️⃣ : try-except-else-finally
# --------------------------------------------
print("\n--- try-except-else-finally Example ---")
try:
    number = int(input("Enter a positive number: "))
    if number < 0:
        raise ValueError("Number must be positive!")  # raising exception manually
except ValueError as e:
    print(f"❌ Error: {e}")
else:
    print("✅ Everything went fine! Number accepted.")
finally:
    print("🔚 Program ended — finally block always runs!")



# 🧾 Explanation
# Keyword	Description
# try	Block of code that may cause an error
# except	Handles the error if it occurs
# else	Runs if no error occurs
# finally	Always runs (for cleanup, closing files, etc.)
# raise	Used to trigger an exception manually