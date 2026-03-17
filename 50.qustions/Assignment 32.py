# Define the sets
all_students = {'A', 'B', 'C', 'D', 'E', 'F'}
present = {'A', 'C', 'E'}

# Find absent students using - operator
absent_using_operator = all_students - present

# Find absent students using difference() method
absent_using_method = all_students.difference(present)

# Print the results
print("Absent students using - operator:", absent_using_operator)
print("Absent students using difference() method:", absent_using_method)
