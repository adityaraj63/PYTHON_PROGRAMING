# 🧠 Topic: Strings in Python
# Definition: String is a sequence of characters enclosed in quotes.

# Creating strings
name = "Aditya"
message = 'Hello Python!'
multi_line = """This is
a multi-line
string."""

print(name)
print(message)
print(multi_line)

# String concatenation
print("Hello " + name + "!")

# String repetition
print(name * 3)

# Accessing characters
print("First letter:", name[0])
print("Last letter:", name[-1])

# String slicing
print("First 3 letters:", name[:3])
print("Last 3 letters:", name[-3:])

# String methods
text = "  python programming  "
print("Uppercase:", text.upper())
print("Lowercase:", text.lower())
print("Title Case:", text.title())
print("Without spaces:", text.strip())
print("Replace word:", text.replace("python", "Java"))
print("Split into words:", text.split())
