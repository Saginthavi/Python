# Sets for subset and superset check
small_set = {1, 2, 3}
large_set = {1, 2, 3, 4, 5, 6}

# Check if small_set is a subset of large_set
is_subset = small_set.issubset(large_set)

# Check if large_set is a superset of small_set
is_superset = large_set.issuperset(small_set)

# Display the results
print("Is the small set a subset of the large set?", is_subset)
print("Is the large set a superset of the small set?", is_superset)
