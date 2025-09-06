import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} function takes {round((end - start), 2)} seconds")
        return result
    return wrapper

@timer
def example(n):
    time.sleep(n)
    print("Timer is end")

example(5)