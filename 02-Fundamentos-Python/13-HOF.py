# Higher Order Functions are functions that can take other functions as arguments or return functions as 
# their result. In Python, functions are first-class citizens, which means they can be passed around and
# used as arguments just like any other object (string, int, float, list, and so on).

def require_auth(func):
    """Decorator function that requires authentication before executing the given function."""
    def wrapper(user):
        if user == "admin":
            return func(user)
        else:
            return "Access denied. You must be an admin to perform this action."
    return wrapper

def view_dashboard(user):
    """Function that simulates viewing a dashboard."""
    return f"Welcome to the dashboard, {user}!"

# Apply the decorator to the view_dashboard function
view_dashboard_auth = require_auth(view_dashboard)

# Test the decorated function
print(view_dashboard_auth("admin"))  # Output: Welcome to the dashboard, admin!
print(view_dashboard_auth("guest"))  # Output: Access denied. You must be an admin to perform this action.