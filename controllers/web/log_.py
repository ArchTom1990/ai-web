
def log(func):
    def wrapper(*args, **kwargs):
        print("before =============================>")
        return func(*args, **kwargs)
    return wrapper
