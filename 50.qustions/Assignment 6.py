# List of prices
prices = [250, 100, 450, 200, 350]

# Display the original list
print("Original prices:", prices)

# Sort the list in ascending order
prices.sort()
print("Prices sorted in ascending order:", prices)

# Reverse the sorted list to get descending order
prices.reverse()
print("Prices in descending order (after reverse):", prices)

# Reset the original list
prices = [250, 100, 450, 200, 350]

# Create a new list sorted in descending order without modifying the original
descending_prices = sorted(prices, reverse=True)
print("New list sorted in descending order (original unchanged):", descending_prices)
print("Original list remains:", prices)
