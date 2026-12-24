def big_function(*args, **kwargs):
    print("Arguments:", args)
    print("Keyword Arguments:", kwargs)
    
big_function(1, 2, 3, name="Alice", age=30)

# arguments with *args and **kwargs
def hello_args_kwargs(greet: str, *args: str, **kwargs: str) -> str:
    """Returns a greeting message with variable arguments."""
    message = f"{greet}, " + ", ".join(args)
    if kwargs:
        message += " | " + ", ".join(f"{key}={value}" for key, value in kwargs.items())
    return print(message)

hello_args_kwargs("Hello", "Alice", "Bob", age=25, city="New York")

