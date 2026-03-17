# Create the set
fruits = {'apple', 'banana', 'mango', 'orange'}
print("Original set:", fruits)

# Remove 'banana' using remove()
fruits.remove('banana')
print("Step 1 - After removing 'banana':", fruits)

# Try to remove 'grapes' using remove() and handle the error
print("Step 2 - Attempting to remove 'grapes':")
try:
    fruits.remove('grapes')
except KeyError:
    print("Error: 'grapes' not found in the set!")

# Remove 'mango' using discard() (safe even if element not found)
fruits.discard('mango')
print("Step 3 - After discarding 'mango':", fruits)

# Remove and print a random element using pop()
popped_fruit = fruits.pop()
print("Step 4 - Popped element:", popped_fruit)
print("Set after pop():", fruits)
