# Original list with duplicates
numbers_list = [1, 2, 3, 2, 4, 1, 5, 3]
print("Original list:", numbers_list)

# Convert the list to a set to remove duplicates
numbers_set = set(numbers_list)
print("Set with duplicates removed:", numbers_set)

# Print the number of unique elements
print("Number of unique elements in the set:", len(numbers_set))
