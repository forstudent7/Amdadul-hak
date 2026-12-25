# Write data to a file
file = open("student.txt", "w")
file.write("Name: Ratul\n")
file.write("Department: CST\n")
file.close()

# Append data to the file
file = open("student.txt", "a")
file.write("Semester: 3rd\n")
file.close()

# Read and display data
file = open("student.txt", "r")
print(file.read())
file.close()