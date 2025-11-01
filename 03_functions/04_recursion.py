# 🧠 Topic: Recursion in Python
# Definition: Recursion is a process where a function calls itself directly or indirectly.
# It’s commonly used to solve problems that can be broken down into smaller subproblems.

# 💡 Every recursive function must have:
# 1️⃣ Base Case → condition to stop recursion
# 2️⃣ Recursive Case → function calls itself to solve smaller part of problem

# -------------------------------
# 1️⃣ Simple Recursive Function Example
# -------------------------------

def greet(n):
    if n == 0:  # Base case → stop recursion
        return
    print("Hello Aditya!")
    greet(n - 1)  # Recursive call

greet(3)
# Output:
# Hello Aditya!
# Hello Aditya!
# Hello Aditya!


# -------------------------------
# 2️⃣ Factorial Using Recursion
# -------------------------------
# Formula: n! = n * (n-1) * (n-2) ... * 1

def factorial(n):
    if n == 0 or n == 1:  # Base case
        return 1
    return n * factorial(n - 1)  # Recursive case

print("Factorial of 5 =", factorial(5))
# Output: 120


# -------------------------------
# 3️⃣ Sum of Natural Numbers Using Recursion
# -------------------------------
# Example: sum(5) = 5 + 4 + 3 + 2 + 1 = 15

def sum_natural(n):
    if n == 0:
        return 0
    return n + sum_natural(n - 1)

print("Sum of first 5 numbers =", sum_natural(5))
# Output: 15


# -------------------------------
# 4️⃣ Fibonacci Series Using Recursion
# -------------------------------
# Formula: F(n) = F(n-1) + F(n-2)
# Sequence: 0, 1, 1, 2, 3, 5, 8, ...

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print("Fibonacci sequence (first 6 terms):")
for i in range(6):
    print(fibonacci(i), end=" ")
# Output: 0 1 1 2 3 5


# -------------------------------
# 5️⃣ Reverse a String Using Recursion
# -------------------------------

def reverse_string(s):
    if len(s) == 0:
        return s
    return s[-1] + reverse_string(s[:-1])

print("Reversed string:", reverse_string("aditya"))
# Output: aytida


# -------------------------------
# 6️⃣ Check Palindrome Using Recursion
# -------------------------------
# Palindrome → same when read forwards and backwards (e.g. madam, racecar)

def is_palindrome(s):
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return is_palindrome(s[1:-1])  # Recursive check inside string

print("Is 'madam' palindrome?", is_palindrome("madam"))  # True
print("Is 'python' palindrome?", is_palindrome("python"))  # False


# -------------------------------
# 7️⃣ Power of a Number Using Recursion
# -------------------------------
# Example: power(2, 3) = 2 × 2 × 2 = 8

def power(base, exp):
    if exp == 0:
        return 1
    return base * power(base, exp - 1)

print("2^5 =", power(2, 5))
# Output: 32


# -------------------------------
# 8️⃣ Recursion Depth Limit
# -------------------------------
# Python has a default recursion limit (usually 1000 calls).
# You can check or set it using sys module.

import sys
print("Default recursion limit:", sys.getrecursionlimit())

# You can change it (⚠️ risky if too high)
# sys.setrecursionlimit(2000)



# ✅ Explanation Summary:

# Recursion = function calling itself.

# Must have a base case to stop infinite recursion.

# Common recursive examples:

# Factorial

# Fibonacci

# Sum of numbers

# Palindrome

# Power of a number

# Avoid deep recursion → can cause stack overflow.