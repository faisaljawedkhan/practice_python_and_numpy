def debug(func):
    def wrapper(*args, **kwargs):
        args_value = ', '.join(str(arg) for arg in args)
        kwargs_value = ', '.join(f"{k} : {v}" for k, v in kwargs.items())
        if (args_value and kwargs_value):
            print(f"Function Name: {func.__name__} for args {args_value} and kwargs {kwargs_value}")
        else:
            print(f"Function Name: {func.__name__} for args 0 and kwargs 0")
        return func(*args, **kwargs)
    return wrapper

@debug
def hello():
    print("Hello World!!!")

@debug
def greet(name, greeting="Hello"):
    print(f"{greeting}, {name}")

hello()
greet("Khan Sahab", greeting="Assalam o Alaikum")