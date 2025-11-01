# 🧠 Simple Calculator using functions

# Step 1: Define functions for basic operations
def add(a, b): return a + b   #ADDITION
def subtract(a, b): return a - b   # SUBSTRACTION
def multiply(a, b): return a * b   # MULTIPLICATION
def divide(a, b): 

    if b != 0: 
       return a / b   # DIVISION
    else:
        return "Cannot divide by zero"   # handle zero division error

# Step 2: Display title
print("===Simple Calculator===")

# Step 3: Take user input
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

# Step 4: Show menu options
print("Choose an operation: ")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

# Step 5: Take user’s choice
choice = input("Enter your choice (1/2/3/4): ")

# Step 6: Perform the selected operation
if choice == '1':
    print("Resul:", add(a, b))
elif choice == '2':
    print("Result:", subtract(a, b))
elif choice == '3':
    print("Result:", multiply(a, b))
elif choice == '4':
    print("Result:", divide(a, b))
else:
    print("Invalid choice! please select from 1 to 4.")



# 🧩 Explanation for Beginners:

# Functions like add(), subtract(), etc. make the code reusable and clean.

# float() is used so you can enter decimal numbers.

# if-elif-else is used for checking user’s choice.

# Error handling is added for division by zero.