# 🧠 File Organizer - Organizes files by their type (extension)

import os       # Helps to work with folders and files
import shutil   # Helps to move files from one place to another

def organize_files(folder_path):
    # Go through each file/folder inside the given folder
    for file_name in os.listdir(folder_path):

        # Make full path of the file
        full_path = os.path.join(folder_path, file_name)

        # Check if it is a file (not a folder)
        if os.path.isfile(full_path):
            # Get the file extension (part after the dot)
            extension = file_name.split('.')[-1]

            # Create a new folder name based on the extension
            new_folder = os.path.join(folder_path, extension.upper())

            # Make the folder if it doesn’t already exist
            os.makedirs(new_folder, exist_ok=True)

            # Move the file to the new folder
            shutil.move(full_path, os.path.join(new_folder, file_name))

            print(f"Moved: {file_name} → {new_folder}")

# 👇 Ask the user for the folder path
path = input("Enter the folder path you want to organize: ")

# Call the function
organize_files(path)

print("✅ All files organized successfully!")
