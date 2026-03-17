# List of colors
colors = ['red', 'blue', 'green', 'yellow', 'blue', 'purple']

# Ask the user for a color
color = input("Enter a color name: ")

# Print index if found, else show not found
print(f"First occurrence of '{color}' is at index: {colors.index(color)}" if color in colors else "Color not found")
