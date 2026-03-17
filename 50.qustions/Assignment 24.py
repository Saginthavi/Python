# Create a dictionary with tuple keys
points = {
    (1, 2): 'Point A',
    (3, 4): 'Point B'
}

# Add a new tuple key
points[(5, 6)] = 'Point C'

# Print all keys and values
print("Dictionary contents:")
for key, value in points.items():
    print("Key:", key, "| Value:", value)

# Demonstrate why lists cannot be used as keys
print("\nAttempting to use a list as a dictionary key...")
try:
    invalid_dict = {
        [7, 8]: 'Point D'  # Lists are unhashable
    }
except TypeError:
    print("Error: Lists cannot be used as dictionary keys because they are mutable!")
