# List containing duplicate values
data = [1, 2, 3, 2, 4, 1, 5, 6, 3, 7]

# List to store unique elements
unique_data = []

# Check and add only unique elements
for value in data:
    if value not in unique_data:
        unique_data.append(value)

# Display the results
print("Original list:", data)
print("Unique elements list:", unique_data)
