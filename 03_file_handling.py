Step 1: Create a file and write data

file = open("my_notes.txt", "w")
file.write("My name is Pragati.\n")
file.write("I am learning Python.\n")
file.write("My goal is to become an AI/ML Engineer.")
file.close()

Step 2: Read the file

file = open("my_notes.txt", "r")
content = file.read()
print("File Content:")
print(content)
file.close()
