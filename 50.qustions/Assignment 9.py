# Two lists
list1 = [1, 2, 3]
list2 = [4, 5, 6]

# Demonstrate append() on a copy of list1
list1_copy = list1.copy()  # copy to keep original unchanged
list1_copy.append(list2)
print("Result using append():", list1_copy)

# Demonstrate extend() on the original list1
list1.extend(list2)
print("Result using extend():", list1)

# Explain the difference
print("\nExplanation:")
print("- append() adds the entire list as a single element.")
print("- extend() adds each element of the second list individually to the first list.")
