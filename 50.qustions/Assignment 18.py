# Tuple of coordinates
coordinates = (10, 20, 30)

# Attempt to change the first element
try:
    coordinates[0] = 100
except TypeError as e:
    print("Cannot modify tuple:", e)

# Show the tuple is unchanged
print("Tuple remains:", coordinates)
