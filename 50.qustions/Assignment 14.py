# Ask the user for the number of elements
n = int(input("How many numbers do you want to enter? "))

# Take n numbers as input and store them in a list
numbers = [int(input(f"Enter number {i+1}: ")) for i in range(n)]

# Print the list and its length
print("Your list:", numbers)
print("Length of the list:", len(numbers))
