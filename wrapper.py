def add(a,b):
    return a+b

print(add(10,23))


def logger(func):
    def wrapper(*args, **kwargs):
        print("Called:", func.__name__)   # EXTRA FEATURE
        return func(*args, **kwargs)      # ORIGINAL FUNCTION
    return wrapper