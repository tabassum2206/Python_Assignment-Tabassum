# Write data to a file
file = open("student.txt", "w")
file.write("Name: Tabassum\n")
file.write("Department: CST\n")
file.close()

file = open("student.txt", "a")
file.write("Semester: 3rd\n")
file.close()

file = open("student.txt", "r")
print(file.read())
file.close()
