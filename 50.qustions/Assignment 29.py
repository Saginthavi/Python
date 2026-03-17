# Create the set of colors
colors = {'red', 'blue', 'green', 'yellow'}
print("Available colors:", ", ".join(colors))

# Ask user to input a color
user_color = input("Enter a color to check: ").strip().lower()

# Check if the color exists in the set
if user_color in colors:
    print(f"✅ '{user_color}' is present in the set.")
else:
    print(f"❌ '{user_color}' is not present in the set.")
