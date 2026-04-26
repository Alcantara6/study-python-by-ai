"""
Python function usage demo.
Run this file to learn common function patterns.

目录（Function 用法）:
1. 基本函数定义与调用
2. 默认参数
3. 关键字参数
4. 可变参数（*args / **kwargs）
5. 多返回值
6. 全局变量与局部变量（global）
7. lambda 匿名函数
8. 闭包（closure）
9. 递归函数
10. 装饰器（decorator）
"""

from functools import wraps


def show(title: str) -> None:
    print(f"\n=== {title} ===")


# 1) Basic function
def greet(name: str) -> str:
    return f"Hello, {name}!"


show("1) Basic Function")
print(greet("Alice"))


# 2) Default parameters
def power(base: int, exponent: int = 2) -> int:
    return base ** exponent


show("2) Default Parameters")
print(f"power(5) = {power(5)}")
print(f"power(5, 3) = {power(5, 3)}")


# 3) Keyword arguments
def introduce(name: str, age: int, city: str) -> str:
    return f"{name}, {age} years old, from {city}"


show("3) Keyword Arguments")
print(introduce(name="Bob", city="Shanghai", age=20))


# 4) Variable-length arguments: *args and **kwargs
def calculate_sum(*args: float) -> float:
    return sum(args)


def print_profile(**kwargs) -> None:
    for key, value in kwargs.items():
        print(f"{key} = {value}")


show("4) *args and **kwargs")
print(f"calculate_sum(1, 2, 3, 4.5) = {calculate_sum(1, 2, 3, 4.5)}")
print_profile(name="Cathy", role="Engineer", level=2)


# 5) Multiple return values
def calc_rectangle(width: float, height: float) -> tuple[float, float]:
    area = width * height
    perimeter = 2 * (width + height)
    return area, perimeter


show("5) Multiple Return Values")
area, perimeter = calc_rectangle(3, 4)
print(f"area={area}, perimeter={perimeter}")


# 6) Scope: global vs local
counter = 0
message = "I am a global variable"


def increase_counter() -> None:
    global counter
    counter += 1


def show_scope_demo() -> None:
    message = "I am a local variable"  # same name, local scope shadows global
    print(f"inside function, local message = {message}")


def modify_global_message() -> None:
    global message
    message = "Global variable changed by function"


show("6) Scope (global/local)")
print(f"counter(before) = {counter}")
increase_counter()
increase_counter()
print(f"counter(after) = {counter}")
print(f"outside function, global message(before) = {message}")
show_scope_demo()
print(f"outside function, global message(after local demo) = {message}")
modify_global_message()
print(f"outside function, global message(after global modify) = {message}")


# 7) Lambda function
double = lambda x: x * 2  # noqa: E731


show("7) Lambda")
print(f"double(9) = {double(9)}")


# 8) Nested function / closure
def make_multiplier(factor: int):
    def multiplier(value: int) -> int:
        return value * factor

    return multiplier


show("8) Closure")
times3 = make_multiplier(3)
print(f"times3(7) = {times3(7)}")


# 9) Recursive function
def factorial(n: int) -> int:
    if n < 0:
        raise ValueError("n must be >= 0")
    if n in (0, 1):
        return 1
    return n * factorial(n - 1)


show("9) Recursion")
print(f"factorial(5) = {factorial(5)}")


# 10) Decorator
def log_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[LOG] calling {func.__name__} args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"[LOG] {func.__name__} returned {result}")
        return result

    return wrapper


@log_call
def add(a: int, b: int) -> int:
    return a + b


show("10) Decorator")
add(10, 20)
