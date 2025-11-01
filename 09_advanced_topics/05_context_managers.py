# 🧠 Topic: Context Managers in Python
# Definition:
# Context managers handle setup and cleanup actions automatically (like closing a file).
# Commonly used with the "with" statement.

# -------------------------------------------------------
# Example 1️⃣ : File Handling with 'with'
# -------------------------------------------------------

# Traditional way (manual closing)
file = open("example.txt", "w")
file.write("Hello, this file is managed manually!\n")
file.close()  # You must remember to close it

# Modern way (automatic closing)
with open("example_with.txt", "w") as f:
    f.write("Hello, this file is managed using context manager!\n")

print("✅ Files written successfully using both methods.")

# -------------------------------------------------------
# Example 2️⃣ : Custom Context Manager (Class-based)
# -------------------------------------------------------

class FileManager:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode

    def __enter__(self):
        print("🔓 Opening file...")
        self.file = open(self.filename, self.mode)
        return self.file  # Returned object will be used inside 'with' block

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("🔒 Closing file...")
        self.file.close()
        if exc_type:
            print(f"⚠️ Error occurred: {exc_type}")
        return True  # Prevents program from crashing due to exception

# Using our custom context manager
with FileManager("custom_file.txt", "w") as f:
    print("✍️ Writing to custom file...")
    f.write("This file uses our custom context manager!\n")

print("✅ Custom context manager completed.\n")

# -------------------------------------------------------
# Example 3️⃣ : Using contextlib (shortcut for simple use)
# -------------------------------------------------------

from contextlib import contextmanager

@contextmanager
def open_file(name, mode):
    print("🔓 Opening file...")
    f = open(name, mode)
    try:
        yield f
    finally:
        print("🔒 Closing file...")
        f.close()

# Use contextlib-based manager
with open_file("contextlib_file.txt", "w") as f:
    print("✍️ Writing using contextlib...")
    f.write("This file is handled using @contextmanager!\n")

print("✅ contextlib manager done.")



# 🧾 Explanation
# Concept	Description
# Context Manager	Manages resources automatically using __enter__() and __exit__() methods.
# with statement	Automatically calls __enter__() at start and __exit__() at the end.
# contextlib	A Python module that allows creating context managers easily using decorators.
# exc_type, exc_val, exc_tb	Exception details (used to handle errors inside with block).