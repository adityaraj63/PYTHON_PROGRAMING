# 🧠 Topic: Working with CSV Files in Python
# Definition:
# CSV (Comma Separated Values) files store tabular data in plain text.
# Python provides the 'csv' module to read and write CSV files easily.

import csv  # Importing the built-in csv module

# -----------------------------------------------
# 📘 Step 1: Writing data to a CSV file
# -----------------------------------------------
with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)  # Create a writer object

    # Writing the header (column names)
    writer.writerow(["Name", "Age", "Department"])

    # Writing multiple rows of student data
    writer.writerow(["Aditya", 21, "Computer Science"])
    writer.writerow(["Neha", 22, "Information Tech"])
    writer.writerow(["Rahul", 20, "Electronics"])
    writer.writerow(["Priya", 23, "Mechanical"])

print("✅ CSV file created and data written successfully!\n")

# -----------------------------------------------
# 📘 Step 2: Reading data from the CSV file
# -----------------------------------------------
with open("students.csv", "r") as file:
    reader = csv.reader(file)  # Create a reader object

    print("📗 Reading CSV file content:")
    for row in reader:
        print(row)  # Each row is a list of strings

# -----------------------------------------------
# 📘 Step 3: Reading CSV with headers using DictReader
# -----------------------------------------------
with open("students.csv", "r") as file:
    reader = csv.DictReader(file)  # Reads rows as dictionaries

    print("\n📘 Reading CSV using DictReader (key-value pairs):")
    for row in reader:
        print(f"Name: {row['Name']}, Age: {row['Age']}, Department: {row['Department']}")

# -----------------------------------------------
# 📘 Step 4: Appending data to CSV file
# -----------------------------------------------
with open("students.csv", "a", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Karan", 24, "Civil"])
    writer.writerow(["Sneha", 22, "AI & DS"])

print("\n✅ Data appended successfully!\n")

# -----------------------------------------------
# 📘 Step 5: Reading again to verify appended data
# -----------------------------------------------
with open("students.csv", "r") as file:
    reader = csv.reader(file)
    print("📘 Final CSV content after appending:")
    for row in reader:
        print(row)



# 🧾 Explanation:
# Function / Method	Description
# csv.writer(file)	Creates a writer object to write rows
# writer.writerow(list)	Writes a single row to the file
# csv.reader(file)	Reads CSV rows as lists
# csv.DictReader(file)	Reads each row as a dictionary with column names as keys
# newline=""	Prevents extra blank lines in CSV (especially on Windows)
# 'a' mode	Appends new data to an existing CSV file