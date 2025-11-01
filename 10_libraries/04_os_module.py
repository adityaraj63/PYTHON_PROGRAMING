# 🧠 Topic: os module
# Used to interact with the operating system (folders, files, paths)

import os

# Get current working directory
print("Current Directory:", os.getcwd())

# List files and folders
print("Files:", os.listdir())

# Create and remove directory
os.mkdir("test_folder")
print("✅ Folder created!")

os.rmdir("test_folder")
print("🗑️ Folder removed!")

# Get environment variable (like PATH)
print("PATH variable:", os.getenv("PATH")[:50], "...")
