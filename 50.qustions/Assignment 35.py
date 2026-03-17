# Input two lists of numbers from the user
numbers1 = input("Enter numbers for the first list (separated by spaces): ").split()
numbers2 = input("Enter numbers for the second list (separated by spaces): ").split()

# Convert input strings to integers
numbers1 = [int(num) for num in numbers1]
numbers2 = [int(num) for num in numbers2]

# Convert lists to sets
set1 = set(numbers1)
set2 = set(numbers2)

# Perform set operations
union_set = set1 | set2
intersection_set = set1 & set2
difference_set = set1 - set2
symmetric_diff_set = set1 ^ set2

# Display the results
print("\nUnion of sets:", union_set)
print("Intersection of sets:", intersection_set)
print("Difference (set1 - set2):", difference_set)
print("Symmetric Difference:", symmetric_diff_set)

# Compare set sizes
if len(set1) > len(set2):
    print("The first set is larger.")
elif len(set2) > len(set1):
    print("The second set is larger.")
else:
    print("Both sets are of equal size.")
