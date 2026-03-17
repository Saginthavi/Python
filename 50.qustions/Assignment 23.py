# Take 5 numbers as input and store in a list
numbers_list = [int(input(f"Enter number {i+1}: ")) for i in range(5)]

# Convert the list to a tuple
numbers_tuple = tuple(numbers_list)

# Print both list and tuple
print("\nList:", numbers_list)
print("Tuple:", numbers_tuple)

# Show that tuple cannot be modified
print("\nAttempting to modify the tuple...")
try:
    numbers_tuple[0] = 100  # This will raise an error
except TypeError:
    print("Error: Tuples are immutable and cannot be modified!")
