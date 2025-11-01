# 🧠 Topic: Custom Exceptions in Python
# Definition:
# - Custom exceptions are user-defined error classes.
# - They are created by inheriting from the built-in Exception class.

# -------------------------------------------------------
# Example 1️⃣ : Creating a Simple Custom Exception Class
# -------------------------------------------------------

class NegativeNumberError(Exception):
    """Raised when a negative number is provided."""
    pass

def check_positive(num):
    if num < 0:
        # Raise custom exception
        raise NegativeNumberError("❌ Number cannot be negative!")
    else:
        print("✅ Number is positive.")

try:
    number = int(input("Enter a number: "))
    check_positive(number)
except NegativeNumberError as e:
    print("⚠️ Custom Exception Caught:", e)
finally:
    print("🔚 Validation process completed.\n")

# -------------------------------------------------------
# Example 2️⃣ : Custom Exception with Constructor
# -------------------------------------------------------

class AgeTooSmallError(Exception):
    """Raised when the entered age is below minimum allowed."""
    def __init__(self, age, message="Age must be at least 18!"):
        self.age = age
        self.message = message
        super().__init__(self.message)

def verify_age(age):
    if age < 18:
        raise AgeTooSmallError(age)
    else:
        print("✅ You are eligible!")

try:
    age = int(input("Enter your age: "))
    verify_age(age)
except AgeTooSmallError as e:
    print(f"⚠️ Error: {e.message} (You entered {e.age})")
finally:
    print("🧾 Age verification finished.")



# 🧾 Explanation
# Concept	Meaning
# class MyError(Exception)	Create your own exception by extending Exception
# raise MyError("message")	Trigger your custom exception manually
# finally	Always runs, even if an exception occurs
# super().__init__(message)	Calls parent Exception class constructor to set the error message