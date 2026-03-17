# 3x3 Matrix (nested list)
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Display the original matrix
print("Original Matrix:")
for row in matrix:
    print(row)

# Access and print the element at row 2, column 3
element = matrix[1][2]  # row index 1, column index 2
print("Element at row 2, column 3:", element)

# Print the entire second row
second_row = matrix[1]
print("Second row:", second_row)

# Modify the element at position [0][0] to 10
matrix[0][0] = 10
print("Matrix after updating [0][0] to 10:")
for row in matrix:
    print(row)
