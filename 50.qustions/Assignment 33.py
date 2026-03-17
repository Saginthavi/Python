# Sets of two groups
group1 = {1, 2, 3, 4, 5}
group2 = {4, 5, 6, 7, 8}

# Find elements in either group but not both using ^ operator
symmetric_diff_operator = group1 ^ group2

# Find elements in either group but not both using symmetric_difference() method
symmetric_diff_method = group1.symmetric_difference(group2)

# Display the results
print("Symmetric difference using ^ operator:", symmetric_diff_operator)
print("Symmetric difference using symmetric_difference() method:", symmetric_diff_method)
