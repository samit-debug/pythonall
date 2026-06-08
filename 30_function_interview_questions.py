'''# 👉 function interview questions in python :
# In this topic we will learn important function interview/practice questions,
# same notes structure as function call topic.
# Is file ka purpose function chapter ke important questions ko revise karna hai.
# Har question ke sath short answer/example diya gaya hai.
#
# 👉 syntax/example idea :
# Question -> Answer -> Example
#
# 👉 example by code :
def add(a, b):
    return a + b

print(add(2, 3))
#
# 👉 type/use of interview questions :
# Isme definition, call, parameters, return, scope, args/kwargs, lambda, recursion,
# decorator, generator, async, methods, docstring, type hints, testing, imports,
# and common mistakes ke questions cover honge.


# 1.👉⭐ What is a function?
# Function named block of reusable code hota hai.
def greet():
    print("Hello")
greet()


# 2.👉⭐ What is function call?
# Function name ke sath parentheses use karna function call hota hai.
greet()


# 3.👉⭐ parameter vs argument :
# Parameter definition me hota hai, argument call ke time value hoti hai.
def show(name):                             # name parameter
    print(name)
show("Alice")                              # Alice argument


# 4.👉⭐ return vs print :
# print output screen par dikhata hai, return value caller ko deta hai.
def add(a, b):
    return a + b
print(add(10, 20))


# 5.👉⭐ default argument question :
# Default argument missing value ke liye fallback value deta hai.
def greet_user(name, message="Hello"):
    return message + " " + name
print(greet_user("Alice"))


# 6.👉⭐ keyword argument question :
# Keyword argument parameter_name=value form me pass hota hai.
print(greet_user(name="Bob", message="Hi"))


# 7.👉⭐ *args question :
# *args multiple positional arguments ko tuple me store karta hai.
def total(*numbers):
    return sum(numbers)
print(total(1, 2, 3))


# 8.👉⭐ **kwargs question :
# **kwargs multiple keyword arguments ko dictionary me store karta hai.
def profile(**details):
    return details
print(profile(name="Alice", age=20))


# 9.👉⭐ scope question :
# Local variable function ke andar, global variable function ke bahar hota hai.
x = 10
def show_scope():
    y = 20
    print(x, y)
show_scope()


# 10.👉⭐ global keyword question :
# global function ke andar global variable modify karne ke liye use hota hai.
count = 0
def update():
    global count
    count = count + 1
update()
print(count)


# 11.👉⭐ nonlocal keyword question :
# nonlocal enclosing function variable modify karne ke liye use hota hai.
def outer():
    value = 0
    def inner():
        nonlocal value
        value = value + 1
        return value
    return inner
counter = outer()
print(counter())


# 12.👉⭐ lambda question :
# Lambda small anonymous one-expression function hota hai.
square = lambda n: n * n
print(square(5))


# 13.👉⭐ recursion question :
# Recursion function ka apne aap ko call karna hota hai.
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)
print(factorial(5))


# 14.👉⭐ decorator question :
# Decorator function behavior extend karta hai.
def logger(func):
    def wrapper(*args, **kwargs):
        print("called")
        return func(*args, **kwargs)
    return wrapper
@logger
def hello():
    return "hello"
print(hello())


# 15.👉⭐ generator question :
# Generator yield se values one by one produce karta hai.
def count_up_to(n):
    for i in range(1, n + 1):
        yield i
print(list(count_up_to(3)))


# 16.👉⭐ closure question :
# Closure inner function hota hai jo outer variable remember karta hai.
def make_multiplier(factor):
    def multiply(number):
        return number * factor
    return multiply
double = make_multiplier(2)
print(double(5))


# 17.👉⭐ higher-order function question :
# Higher-order function function ko argument me leta hai ya function return karta hai.
def apply(func, value):
    return func(value)
print(apply(lambda x: x + 1, 5))


# 18.👉⭐ mutable default question :
# Mutable default list/dict avoid karo; None pattern use karo.
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items
print(add_item("A"))


# 19.👉⭐ function overloading question :
# Python traditional overloading support nahi karta; same name replace hota hai.
def show_value(value):
    return value
print(show_value(10))


# 20.👉⭐ docstring question :
# Docstring function documentation hoti hai.
def documented():
    """This is docstring."""
    return None
print(documented.__doc__)


# 21.👉⭐ type hints question :
# Type hints expected types show karte hain; runtime enforce nahi karte.
def typed_add(a: int, b: int) -> int:
    return a + b
print(typed_add(1, 2))


# 22.👉⭐ method types question :
# Instance method self, classmethod cls, staticmethod no self/cls.
class Demo:
    def instance(self):
        return "instance"
    @classmethod
    def class_method(cls):
        return "class"
    @staticmethod
    def static_method():
        return "static"
print(Demo().instance(), Demo.class_method(), Demo.static_method())


# 23.👉⭐ async function question :
# Async function coroutine return karta hai; await se result milta hai.
# example commented for interview:
# async def fetch(): return "data"


# 24.👉⭐ context manager question :
# Context manager with statement ke sath setup/cleanup manage karta hai.
class SimpleContext:
    def __enter__(self):
        print("enter")
    def __exit__(self, exc_type, exc_value, traceback):
        print("exit")
with SimpleContext():
    print("inside")


# 25.👉⭐ callable object question :
# __call__ method object ko function ki tarah callable banata hai.
class Doubler:
    def __call__(self, number):
        return number * 2
print(Doubler()(5))


# 26.👉⭐ partial function question :
# partial kuch arguments fix karke new function banata hai.
from functools import partial
def power(base, exponent):
    return base ** exponent
square_func = partial(power, exponent=2)
print(square_func(5))


# 27.👉⭐ testing question :
# assert expected output verify karta hai.
assert add(2, 3) == 5


# 28.👉⭐ import question :
# Dusri file/module se function import kar sakte hain.
from math import sqrt
print(sqrt(25))


# 29.👉⭐ error handling question :
# try/except errors handle karta hai.
def safe_int(value):
    try:
        return int(value)
    except ValueError:
        return None
print(safe_int("abc"))


# 30.👉⭐ best practice question :
# Good function clear name, focused task, predictable return, validation, docstring/type hints rakhta hai.
def calculate_area(length: float, width: float) -> float:
    """Return rectangle area."""
    return length * width
print(calculate_area(5, 3))


# 🔥 important notes :
# 1. Function reusable named block hota hai.
# 2. Parameters definition me, arguments call me hote hain.
# 3. return value deta hai, print output dikhata hai.
# 4. *args tuple, **kwargs dictionary banata hai.
# 5. Scope local/global/enclosing/built-in hota hai.
# 6. Lambda anonymous one-expression function hota hai.
# 7. Recursion me base case zaroori hai.
# 8. Decorator function behavior extend karta hai.
# 9. Generator yield se lazy values deta hai.
# 10. Closure outer variable remember karta hai.
# 11. Mutable defaults avoid karo.
# 12. Type hints runtime enforce nahi hote.
# 13. Docstring documentation hoti hai.
# 14. Testing ke liye assert useful hai.
# 15. Best function clear, focused, and testable hota hai.


# 👉 all topic names only :
# What is a function?
# What is function call?
# parameter vs argument
# return vs print
# default argument question
# keyword argument question
# *args question
# **kwargs question
# scope question
# global keyword question
# nonlocal keyword question
# lambda question
# recursion question
# decorator question
# generator question
# closure question
# higher-order function question
# mutable default question
# function overloading question
# docstring question
# type hints question
# method types question
# async function question
# context manager question
# callable object question
# partial function question
# testing question
# import question
# error handling question
# best practice question
'''
