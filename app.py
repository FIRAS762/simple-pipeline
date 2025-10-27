
def greet(name: str) -> str:
    """
    Return a greeting for the given name.
    This is the simple function we will test in test_app.py
    """
    return f"Hello, {name}!"

if __name__ == "__main__":
   
    print(greet("World"))
