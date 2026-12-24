def hello(greet: str, name: str) -> str:
    """Returns a greeting message for the given name."""
    return print(f"{greet}, {name}!")

hello("Hello", "Alice")

# Default parameters
def hello_default(greet: str = "Hello", name: str = "World") -> str:
    """Returns a greeting message with default parameters."""
    return print(f"{greet}, {name}!")   

hello_default()

hello_default("Hi", "Bob")


# arguments 

def hello_args(greet = "Hello", name = "Guest") -> str:
    message = f"{greet}, " +  f"{name}!"
    return print(message)

hello_args(name = "John", greet = "Hi")



