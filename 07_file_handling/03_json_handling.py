# 🧠 Topic: Working with JSON Files in Python
# Definition:
# JSON (JavaScript Object Notation) is a lightweight format for storing and transferring data.
# It is used in APIs and web applications for communication between client and server.

import json  # Importing the built-in JSON module

# -----------------------------------------------
# 📘 Step 1: Create a Python dictionary (sample data)
# -----------------------------------------------
student_data = {
    "name": "Aditya",
    "age": 21,
    "department": "Computer Science",
    "skills": ["Python", "Java", "Machine Learning"],
    "is_graduated": False
}

print("📘 Original Python Dictionary:")
print(student_data)
print()

# -----------------------------------------------
# 📘 Step 2: Writing dictionary to a JSON file
# -----------------------------------------------
with open("student.json", "w") as file:
    json.dump(student_data, file, indent=4)  
    # dump() converts Python data → JSON and writes it to a file
    # indent=4 makes JSON file pretty formatted

print("✅ JSON file 'student.json' created successfully!\n")

# -----------------------------------------------
# 📘 Step 3: Reading data from JSON file
# -----------------------------------------------
with open("student.json", "r") as file:
    loaded_data = json.load(file)  # Converts JSON → Python dictionary

print("📗 Data read from JSON file:")
print(loaded_data)
print()

# -----------------------------------------------
# 📘 Step 4: Converting Python dict to JSON string
# -----------------------------------------------
json_string = json.dumps(student_data, indent=4)
# dumps() converts Python object → JSON string (not file)

print("📙 JSON formatted string:")
print(json_string)
print()

# -----------------------------------------------
# 📘 Step 5: Updating data and writing again
# -----------------------------------------------
loaded_data["skills"].append("Data Science")
loaded_data["is_graduated"] = True

with open("student.json", "w") as file:
    json.dump(loaded_data, file, indent=4)

print("✅ JSON file updated successfully!\n")

# -----------------------------------------------
# 📘 Step 6: Verify updated JSON content
# -----------------------------------------------
with open("student.json", "r") as file:
    final_data = json.load(file)

print("📘 Final Updated Data:")
print(final_data)



# 🧾 Explanation:
# Function / Method	Description
# json.dump(obj, file)	Writes Python object to a JSON file
# json.load(file)	Reads JSON file and converts it to a Python object
# json.dumps(obj)	Converts Python object to a JSON string
# json.loads(str)	Converts JSON string to a Python object
# indent=4	Adds indentation for better readability