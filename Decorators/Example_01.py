import time

def chai_decorator(func):
    def wrapper():
        start = time.time()
        func()
        end = time.time()
        print(f"Time Taken : {round((end - start), 2)} seconds")
    return wrapper

@chai_decorator
def make_chai():
    time.sleep(5)
    print("Chai ban rahi hai")

make_chai()