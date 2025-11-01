# 🧠 Mini Data Analysis using CSV (Beginner Friendly)
# Definition:
# CSV means "Comma-Separated Values". It is a simple file format used to store data in a table form.
# This program creates a CSV file and then reads it to calculate the average score.

import csv   # Import csv module to read and write CSV files

# Step 1️⃣: Create a CSV file
filename = "data.csv"  # The name of the CSV file

# 'w' means write mode (it will create or overwrite a file)
with open(filename, "w", newline="") as file:
    writer = csv.writer(file)   # Create a writer object to write data into the file

    # Write header (column names)
    writer.writerow(["Name", "Age", "Score"])

    # Write multiple rows of data
    writer.writerows([
        ["Aditya", 21, 90],
        ["Rahul", 22, 85],
        ["Priya", 20, 95],
    ])

print("✅ CSV file created successfully!")

# Step 2️⃣: Read the CSV file
# 'r' means read mode (we are reading the file now)
with open(filename, "r") as file:
    reader = csv.DictReader(file)  # Reads data as dictionaries with keys from the header

    # Extract all "Score" values from the file and store in a list
    scores = []
    for row in reader:
        scores.append(int(row["Score"]))  # Convert score from string to integer

# Step 3️⃣: Calculate the average score
total = sum(scores)           # Add all scores
count = len(scores)           # Find how many scores there are
average = total / count       # Calculate average

print("📊 Average Score:", average)
