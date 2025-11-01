# 🧠 Topic: Reading and Writing Text Files in Python
# Definition:
# File handling allows us to read, write, and modify data stored in files.
# Python uses the built-in 'open()' function for file operations.
# Syntax: open("filename", mode)
# Common modes: 
# 'r' - read, 'w' - write, 'a' - append, 'x' - create new file, 't' - text mode, 'b' - binary mode

# ---------------------------------------------
# ✨ Step 1: Writing to a file
# ---------------------------------------------
file = open("sample.txt", "w")  # 'w' creates a new file or overwrites an existing one
file.write("Hello Aditya!\n")
file.write("Welcome to Python File Handling.\n")
file.write("This is the first line written using write().\n")
file.close()  # Always close the file to save changes

print("✅ File 'sample.txt' created and data written successfully!\n")

# ---------------------------------------------
# ✨ Step 2: Reading the entire file content
# ---------------------------------------------
file = open("sample.txt", "r")  # 'r' = read mode
content = file.read()  # Reads the entire file
print("📘 File Content:\n", content)
file.close()

# ---------------------------------------------
# ✨ Step 3: Reading line by line
# ---------------------------------------------
file = open("sample.txt", "r")
print("📗 Reading line by line:")
for line in file:
    print(line.strip())  # strip() removes newline characters
file.close()

# ---------------------------------------------
# ✨ Step 4: Appending data to a file
# ---------------------------------------------
file = open("sample.txt", "a")  # 'a' = append mode (adds to the end)
file.write("This new line was appended at the end.\n")
file.close()

# ---------------------------------------------
# ✨ Step 5: Verify appended data
# ---------------------------------------------
file = open("sample.txt", "r")
print("\n📙 Updated File Content After Appending:\n", file.read())
file.close()



# 🧾 Explanation:
# Function	Description
# open("filename", mode)	Opens file in a specific mode (r, w, a)
# file.write()	Writes string data into file
# file.read()	Reads full file content
# file.readline()	Reads one line at a time
# for line in file:	Loops through file line by line
# file.close()	Closes the file after use