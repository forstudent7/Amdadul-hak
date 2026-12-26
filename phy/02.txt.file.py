# File Creation
file = open("student.txt", "w")
file.write("Welcome to Python Programming")
file.close()

# File Opening and Reading
file = open("student.txt", "r")
data = file.read()
print("File content:")
print(data)
file.close()