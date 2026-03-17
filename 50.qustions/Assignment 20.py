# Create the tuple
numbers = (1, 2, 3, 2, 4, 2, 5, 6, 2)

# Count how many times 2 appears
count_twos = numbers.count(2)

# Find the index of first occurrence of 2
first_index_twos = numbers.index(2)

# Optional: Find all indices of 2
all_indices_twos = [i for i, num in enumerate(numbers) if num == 2]

# Print the results
print("Number of times 2 appears:", count_twos)
print("Index of first occurrence of 2:", first_index_twos)
print("All indices of 2:", all_indices_twos)
