# List of fruits
fruits = ['apple', 'banana', 'mango', 'orange', 'grapes']

# Remove and display the last element
removed_last = fruits.pop()
print("Removed last element:", removed_last)

# Remove and display the element at index 1
removed_index1 = fruits.pop(1)
print("Removed element at index 1:", removed_index1)

# Remove the fruit 'mango' by value
fruits.remove('mango')
print("Removed 'mango' from the list")

# Display the final list
print("Final list of fruits:", fruits)
