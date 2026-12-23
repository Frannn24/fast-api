user = {
    "username": "John",
    "password": "1234",
    "email": "john@example.com",
    (1, 2): "tuple_key",
    "active": True,
}

print(user)

user["username"] = "Jane"
print(user)


print(user[(1, 2)])  # Accessing value using a tuple key

# Tuples can be used as keys in dictionaries becausethey are 
# immutable, while lists cannot be used as keys because
# they are mutable.

# Values, items, keys

print(user.values())  # Get all values in the dictionary
print(user.items())   # Get all key-value pairs in the dictionary
print(user.keys())    # Get all keys in the dictionary

user["country"] = "USA"  # Adding a new key-value pair to the dictionary
print(user)
