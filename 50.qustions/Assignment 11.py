# Original list
original = [1, 2, 3, 4, 5]

# Copy using assignment (both refer to the same list)
copy1 = original

# Copy using the copy() method (shallow copy)
copy2 = original.copy()

# Copy using slicing (creates a new list)
copy3 = original[:]

# Modify the first element of the original list
original[0] = 100

# Display all lists to see which ones changed
print("Original list:", original)
print("Copy1 (assignment):", copy1)
print("Copy2 (copy method):", copy2)
print("Copy3 (slicing):", copy3)
