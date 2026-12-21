name = "John"
full_name = "John Doe"

print(name)
print(id(name))
print(full_name)
print(id(full_name))

_private_variable = "This is a private variable"
# It's a convention to use an underscore at the beginning of a variable name to indicate that it is 
# intended for internal use within a module or class. 
# However, it does not prevent access to the variable from outside the module or class.

print(_private_variable)
print((hex(id(_private_variable))))  # Print the memory address of the private variable in hexadecimal format

PI = 3.14159  # Constant variable (by convention, constants are written in uppercase letters)
print(PI)

GREET = "Hello" # Constant variable (by convention, constants are written in uppercase letters)
print(GREET)

