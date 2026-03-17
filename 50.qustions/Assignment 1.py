# Empty list to store marks
marks = []

# Get 5 subject marks from the user
for subject in range(1, 6):
    mark = int(input("Enter mark for subject " + str(subject) + ": "))
    marks.append(mark)

# Display all marks
print("Marks List:", marks)

# Display highest and lowest marks
highest = max(marks)
lowest = min(marks)

print("Highest Mark:", highest)
print("Lowest Mark:", lowest)
