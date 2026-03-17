# List of items
items = [10, 20, 30, 40, 50]
print("Original list:", items)

# Delete the element at index 2
del items[2]
print("List after deleting element at index 2:", items)

# Delete a slice of elements from index 1 to 3
del items[1:3]
print("List after deleting elements from index 1 to 3:", items)

# Clear all remaining elements from the list
items.clear()
print("List after clearing all elements:", items)
