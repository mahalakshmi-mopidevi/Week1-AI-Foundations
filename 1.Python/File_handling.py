# Writing to and Reading from a File

file = open("student.txt", "w")
file.write("Welcome to AI Engineer Foundation Program!\n")
file.write("Python File Handling Example")
file.close()

file = open("student.txt", "r")
content = file.read()
file.close()

print("File Content:")
print(content)