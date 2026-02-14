from functools import wraps
from time import time

def time_of_execution(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        t_s = time()
        result = func(*args, **kwargs)
        t_e = time()
        print(func.__name__, round(t_e - t_s, 3))
        return result
    return wrapper
