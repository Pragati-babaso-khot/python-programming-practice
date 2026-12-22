
# Day 4 - File Paths and Folder Basics

import os

# Step 1: Get current working directory
current_path = os.getcwd()
print("Current Working Directory:")
print(current_path)

# Step 2: Create a folder
folder_name = "Day4_Practice"

os.makedirs(folder_name, exist_ok=True)
print("Folder created successfully!")

# Step 3: Create a file path
file_path = os.path.join(folder_name, "notes.txt")

print("File Path:")
print(file_path)

# Step 4: Create and write a file
with open(file_path, "w") as file:
    file.write("I am learning Python.")
    file.write("\nToday I learned about file paths.")

# Step 5: Check whether file exists
if os.path.exists(file_path):
    print("File exists!")
else:
    print("File does not exist!")
