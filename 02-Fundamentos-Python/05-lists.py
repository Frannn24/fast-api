# Lists are ordered collections of items that can be of different
# types. They are mutable, eaning you can change their
# content without changing their identity.

list_numbers = [1, 2, 3, 4, 5]

list_letters = ["a", "b", "c", "d", "e"]

list_mixed = [1, "a", 2, "b", 3, "c"]

shopping_cart = ["apple", "banana", "orange"]

print(list_mixed)

print(type(list_numbers))

# Append an item to the end of the list
shopping_cart.append("grape")
print(shopping_cart)

# Insert an item at a specific index
shopping_cart.insert(1, "kiwi")
print(shopping_cart)

# Remove an item from the list
shopping_cart.remove("banana")
print(shopping_cart)

# Remove an item by index
print(shopping_cart)

del shopping_cart[0]
print(shopping_cart)

# Accessing items in a list
print(shopping_cart[0])  # First item

# Count the number of occurrences of an item in the list
print(shopping_cart)
shopping_cart.append("kiwi")
print(shopping_cart.count("kiwi"))

# Count all items in the list
print(len(shopping_cart))

# Copy a list
new_cart = shopping_cart.copy()
print(new_cart)


# Sort a list
numbers = [5, 2, 9, 1, 5, 6]
print(numbers)  # Output: [5, 2, 9, 1, 5, 6]
numbers.sort()  
print(numbers)  # Output: [1, 2, 5, 5, 6, 9]