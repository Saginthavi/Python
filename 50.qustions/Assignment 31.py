# Sets of students in different subjects
students_math = {'Alice', 'Bob', 'Charlie', 'David'}
students_science = {'Bob', 'David', 'Eve', 'Frank'}

# Find students in both subjects using & operator
common_students_operator = students_math & students_science

# Find students in both subjects using intersection() method
common_students_method = students_math.intersection(students_science)

# Display the common students
print("Common students using & operator:", common_students_operator)
print("Common students using intersection() method:", common_students_method)
