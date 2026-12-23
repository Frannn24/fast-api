# Sets are unordered collections of unique elements.
# They are useful for storing data where duplicates are not allowed 
# and for performing mathematical set operations like union, intersection, and difference.

my_set = {1, 2, 3, 4, 5, 5, 4, 3}  # Duplicates will be removed automatically
print(my_set)  # Output: {1, 2, 3, 4, 5}

# Adding elements to a set
my_set.add(6)

print(my_set)  # Output: {1, 2, 3, 4, 5, 6}

# Removing elements from a set

my_set.remove(3)  # Raises KeyError if the element is not found

print(my_set)  # Output: {1, 2, 4, 5, 6}

my_set.discard(10)  # Does not raise an error if the element is not found

print(my_set)  # Output: {1, 2, 4, 5, 6}

