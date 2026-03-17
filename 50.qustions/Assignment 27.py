# Create an empty set
numbers_set = set()
print("Initial empty set:", numbers_set)

# Add elements one by one
for num in [10, 20, 30]:
    numbers_set.add(num)
    print(f"After adding {num}:", numbers_set)

# Update the set with multiple elements at once
numbers_set.update([40, 50, 60])
print("After updating with [40, 50, 60]:", numbers_set)
