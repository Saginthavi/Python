# Create the nested tuple
student = ('Alice', 20, (85, 90, 78))

# Print the student's name
print("Student Name:", student[0])

# Access the nested tuple of marks
marks = student[2]

# Print each mark individually
print("Marks:")
print("Mark 1:", marks[0])
print("Mark 2:", marks[1])
print("Mark 3:", marks[2])

# Calculate and print the average
average = sum(marks) / len(marks)
print("Average Marks:", average)
