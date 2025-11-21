from functools import wraps
from typing import Any, Callable


def f_decorator(func) -> Callable:
    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        print("This is a f decorator")
        result = func(*args, **kwargs)
        print("This is a f decorator")
        return result
    return wrapper

class c_decorator:
    def __init__(self, func) -> None:
        self.func = func
    
    def __call__(self, *args, **kwargs) -> Any:
        print("This is a c decorator")
        result = self.func(*args, **kwargs)
        print("This is a c decorator")
        return result

@f_decorator
@c_decorator
def my_function() -> str:
    return "Hello, World!"

print(my_function())
