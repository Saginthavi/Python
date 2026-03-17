# List of numbers
numbers = [5, 12, 8, 5, 50, 5, 17, 5, 23]

# Ask the user to enter a number to search in the list
num = int(input("Enter a number to search: "))

# Count how many times the number appears
count_num = numbers.count(num)

# Check if the number exists in the list
if count_num > 0:
    # Find the first index of the number
    first_index = numbers.index(num)
    print(f"The number {num} appears {count_num} times in the list.")
    print(f"The first occurrence of {num} is at index {first_index}.")
else:
    print(f"The number {num} is not found in the list.")
