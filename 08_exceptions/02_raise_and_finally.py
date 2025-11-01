# 🧠 Topic: Raising Exceptions and Using finally Block
# Definition:
# - "raise" is used to manually trigger (raise) an exception.
# - "finally" block always executes (used for cleanup, closing files, etc.)

# --------------------------------------------
# Example 1️⃣ : Raising an Exception Manually
# --------------------------------------------
def check_age(age):
    if age < 0:
        # Manually raise an error
        raise ValueError("Age cannot be negative!")
    elif age < 18:
        raise Exception("You must be at least 18 years old.")
    else:
        print("✅ Access granted!")

try:
    user_age = int(input("Enter your age: "))
    check_age(user_age)
except ValueError as ve:
    print("❌ ValueError:", ve)
except Exception as e:
    print("⚠️ Exception:", e)
finally:
    print("🔚 Age check completed.\n")

# --------------------------------------------
# Example 2️⃣ : Using finally for cleanup
# --------------------------------------------
print("--- File Handling Example with finally ---")
try:
    file = open("sample.txt", "w")
    file.write("This is a test file.\n")
    # Force an error to simulate runtime issue
    x = 10 / 0
except ZeroDivisionError:
    print("❌ Error: Division by zero occurred.")
finally:
    # Even if error occurs, this block executes
    file.close()
    print("📁 File closed successfully.")



# 🧾 Explanation
# Keyword	Meaning
# raise	Used to manually throw (trigger) an exception
# finally	Executes no matter what — used for cleanup actions
# try-except-finally	Ensures safe program execution and resource release