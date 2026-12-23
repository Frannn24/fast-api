my_tuple = (1, 2, 3, 4, 5, True, "Hello", [1,2,3])
print(my_tuple)  # Output: (1, 2, 3, 4, 5, True, 'Hello', [1, 2, 3])

print(my_tuple[0])  # Output: 1

print(my_tuple[-1])  # Output: [1, 2, 3]
print(my_tuple[1:4])  # Output: (2, 3, 4)

print(len(my_tuple))  # Output: 8

print(my_tuple.count(1))  # Output: 1

print(my_tuple.index("Hello"))  # Output: 6

# I can't modify the tuple, but I can modify the list inside it
my_tuple[7][0] = 10

print(my_tuple)  # Output: (1, 2, 3, 4, 5, True, 'Hello', [10, 2, 3])