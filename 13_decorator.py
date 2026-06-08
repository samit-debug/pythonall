'''# 👉 decorator in python functions :
# In this topic we will learn decorator deeply, same notes structure as function call topic.
# Decorator ek function hota hai jo dusre function ko modify/extend karta hai
# bina original function ka code directly change kiye.
# Decorator function ko input me leta hai aur wrapper/modified function return karta hai.
# Python me decorator apply karne ke liye @decorator_name syntax use hota hai.
#
# 👉 syntax of decorator :
# def decorator(func):
#     def wrapper():
#         extra_code
#         func()
#     return wrapper
#
# @decorator
# def function_name():
#     statements
#
# 👉 example of decorator by code :
def simple_decorator(func):
    def wrapper():
        print("Before function")
        func()
        print("After function")

    return wrapper

@simple_decorator
def greet():
    print("Hello")

greet()
#
# 👉 type/use of decorator :
# Decorator ko alag-alag situations me use kiya ja sakta hai:
# logging, timing, validation, authentication, authorization, caching, retry,
# input/output modification, function metadata preserve karna, decorator with arguments,
# multiple decorators, class decorators, method decorators, built-in decorators,
# async decorators, generator decorators, aur common mistakes jaise wrapper return na karna,
# original result return na karna, *args/**kwargs miss karna, functools.wraps miss karna.


# 1.👉⭐ decorator :
# Decorator function ke behavior ko extend karta hai.
# Original function ka code change nahi hota.
# example :
def decorator(func):
    def wrapper():
        print("Extra behavior")
        func()

    return wrapper

@decorator
def say_hello():
    print("Hello")

say_hello()


# 2.👉⭐ decorator function :
# Decorator function ek function ko argument ke roop me receive karta hai.
# example :
def my_decorator(func):
    print("Decorator received:", func.__name__)
    return func

@my_decorator
def example_function():
    print("Example")

example_function()


# 3.👉⭐ wrapper function :
# Wrapper nested function hota hai jo original function ke around extra code chalata hai.
# example :
def wrapper_decorator(func):
    def wrapper():
        print("Before")
        func()
        print("After")

    return wrapper

@wrapper_decorator
def show_message():
    print("Message")

show_message()


# 4.👉⭐ @ syntax :
# @decorator syntax function definition ke upar likha jata hai.
# Ye function ko decorator se wrap karta hai.
# example :
def upper_decorator(func):
    def wrapper():
        result = func()
        return result.upper()

    return wrapper

@upper_decorator
def get_text():
    return "hello"

print(get_text())


# 5.👉⭐ manual decoration :
# @decorator syntax ka manual form hota hai: function = decorator(function)
# example :
def decorator_manual(func):
    def wrapper():
        print("Manual decorator")
        func()

    return wrapper

def normal_function():
    print("Normal function")

normal_function = decorator_manual(normal_function)
normal_function()


# 6.👉⭐ decorator with return value :
# Agar original function value return karta hai,
# wrapper ko wo value return karni chahiye.
# example :
def return_decorator(func):
    def wrapper():
        result = func()
        return result

    return wrapper

@return_decorator
def add_numbers():
    return 10 + 20

print(add_numbers())


# 7.👉⭐ missing return result mistake :
# Wrapper original function call karta hai lekin result return nahi karta,
# to decorated function None return kar sakta hai.
# wrong example commented :
# def wrong_decorator(func):
#     def wrapper():
#         func()
#     return wrapper


# 8.👉⭐ decorator with arguments using *args :
# Wrapper me *args use karne se positional arguments accept hote hain.
# example :
def args_decorator(func):
    def wrapper(*args):
        print("Arguments:", args)
        return func(*args)

    return wrapper

@args_decorator
def add(a, b):
    return a + b

print(add(10, 20))


# 9.👉⭐ decorator with keyword arguments using **kwargs :
# Wrapper me **kwargs use karne se keyword arguments accept hote hain.
# example :
def kwargs_decorator(func):
    def wrapper(**kwargs):
        print("Keyword arguments:", kwargs)
        return func(**kwargs)

    return wrapper

@kwargs_decorator
def greet_user(name):
    return "Hello " + name

print(greet_user(name="Alice"))


# 10.👉⭐ decorator with *args and **kwargs :
# Best practice: wrapper me *args and **kwargs dono use karo.
# Isse decorator any function arguments support kar sakta hai.
# example :
def flexible_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before call")
        result = func(*args, **kwargs)
        print("After call")
        return result

    return wrapper

@flexible_decorator
def multiply(a, b):
    return a * b

print(multiply(5, b=4))


# 11.👉⭐ decorator and closure :
# Decorator wrapper closure hota hai jo original func ko remember karta hai.
# example :
def closure_decorator(func):
    def wrapper():
        return func()

    return wrapper

@closure_decorator
def hello():
    return "Hello"

print(hello())


# 12.👉⭐ decorator execution time :
# Decorator function definition ke time apply hota hai.
# Wrapper function call time par run hota hai.
# example :
def show_apply_time(func):
    print("Decorator applied")

    def wrapper():
        print("Wrapper running")
        return func()

    return wrapper

@show_apply_time
def demo():
    print("Demo")

demo()


# 13.👉⭐ logging decorator :
# Logging decorator function call information print kar sakta hai.
# example :
def log_call(func):
    def wrapper(*args, **kwargs):
        print("Calling:", func.__name__)
        return func(*args, **kwargs)

    return wrapper

@log_call
def subtract(a, b):
    return a - b

print(subtract(10, 3))


# 14.👉⭐ timing decorator :
# Timing decorator function execution time measure kar sakta hai.
# example :
import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print("Time:", end - start)
        return result

    return wrapper

@timer
def slow_function():
    time.sleep(0.1)
    return "Done"

print(slow_function())


# 15.👉⭐ validation decorator :
# Decorator input validate kar sakta hai.
# example :
def positive_only(func):
    def wrapper(number):
        if number < 0:
            return "Negative number not allowed"
        return func(number)

    return wrapper

@positive_only
def square(number):
    return number * number

print(square(5))
print(square(-2))


# 16.👉⭐ authentication decorator :
# Decorator access check kar sakta hai.
# example :
def require_login(func):
    def wrapper(user):
        if not user.get("logged_in"):
            return "Login required"
        return func(user)

    return wrapper

@require_login
def dashboard(user):
    return "Welcome " + user["name"]

print(dashboard({"name": "Alice", "logged_in": True}))
print(dashboard({"name": "Bob", "logged_in": False}))


# 17.👉⭐ authorization decorator :
# Decorator role/permission check kar sakta hai.
# example :
def admin_only(func):
    def wrapper(user):
        if user.get("role") != "admin":
            return "Admin only"
        return func(user)

    return wrapper

@admin_only
def delete_user(user):
    return "User deleted"

print(delete_user({"role": "admin"}))


# 18.👉⭐ caching decorator :
# Decorator result cache kar sakta hai.
# example :
def cache(func):
    data = {}

    def wrapper(number):
        if number in data:
            return data[number]
        result = func(number)
        data[number] = result
        return result

    return wrapper

@cache
def double(number):
    return number * 2

print(double(5))
print(double(5))


# 19.👉⭐ retry decorator :
# Retry decorator failure par function dobara try kar sakta hai.
# example :
def retry_once(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception:
            return func(*args, **kwargs)

    return wrapper

@retry_once
def divide(a, b):
    return a / b

print(divide(10, 2))


# 20.👉⭐ decorator modifying input :
# Decorator function call se pehle input modify kar sakta hai.
# example :
def strip_input(func):
    def wrapper(text):
        return func(text.strip())

    return wrapper

@strip_input
def show_text(text):
    return text

print(show_text("  Python  "))


# 21.👉⭐ decorator modifying output :
# Decorator original function ke output ko modify kar sakta hai.
# example :
def uppercase_output(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result.upper()

    return wrapper

@uppercase_output
def get_message():
    return "hello python"

print(get_message())


# 22.👉⭐ decorator with arguments :
# Decorator with arguments ke liye ek extra outer function hota hai.
# example :
def repeat(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            result = None
            for _ in range(times):
                result = func(*args, **kwargs)
            return result

        return wrapper

    return decorator

@repeat(3)
def say_hi():
    print("Hi")

say_hi()


# 23.👉⭐ parameterized decorator :
# Parameterized decorator decorator arguments accept karta hai.
# Outer function decorator return karta hai.
# example :
def prefix_output(prefix):
    def decorator(func):
        def wrapper(*args, **kwargs):
            return prefix + str(func(*args, **kwargs))

        return wrapper

    return decorator

@prefix_output("Result: ")
def get_number():
    return 100

print(get_number())


# 24.👉⭐ multiple decorators :
# Ek function par multiple decorators apply kar sakte hain.
# example :
def bold(func):
    def wrapper():
        return "<b>" + func() + "</b>"

    return wrapper

def italic(func):
    def wrapper():
        return "<i>" + func() + "</i>"

    return wrapper

@bold
@italic
def text():
    return "Hello"

print(text())


# 25.👉⭐ decorator order :
# Multiple decorators bottom to top apply hote hain.
# @bold @italic ka matlab bold(italic(function)).
# example :
def first(func):
    def wrapper():
        return "first(" + func() + ")"

    return wrapper

def second(func):
    def wrapper():
        return "second(" + func() + ")"

    return wrapper

@first
@second
def base():
    return "base"

print(base())


# 26.👉⭐ functools.wraps :
# functools.wraps original function ka name, docstring, metadata preserve karta hai.
# example :
from functools import wraps

def good_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper

@good_decorator
def original():
    "Original docstring"
    return "Hello"

print(original.__name__)
print(original.__doc__)


# 27.👉⭐ without functools.wraps problem :
# wraps ke bina decorated function ka __name__ wrapper ho sakta hai.
# example :
def bad_decorator(func):
    def wrapper():
        return func()

    return wrapper

@bad_decorator
def my_function():
    return "Hello"

print(my_function.__name__)


# 28.👉⭐ decorator preserving metadata :
# wraps debugging, documentation aur introspection ke liye useful hai.
# example :
def metadata_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper

@metadata_decorator
def add_numbers(a, b):
    "Add two numbers"
    return a + b

print(add_numbers.__name__)


# 29.👉⭐ class decorator for function :
# Class bhi decorator ki tarah function ko wrap kar sakti hai.
# __call__ method object ko callable banata hai.
# example :
class CountCalls:
    def __init__(self, func):
        self.func = func
        self.count = 0

    def __call__(self, *args, **kwargs):
        self.count = self.count + 1
        print("Call count:", self.count)
        return self.func(*args, **kwargs)

@CountCalls
def greet_name(name):
    return "Hello " + name

print(greet_name("Alice"))
print(greet_name("Bob"))


# 30.👉⭐ decorator for class :
# Function decorator class ko bhi receive/modify kar sakta hai.
# example :
def add_class_attribute(cls):
    cls.category = "Demo"
    return cls

@add_class_attribute
class Student:
    pass

print(Student.category)


# 31.👉⭐ method decorator :
# Instance method par decorator apply kar sakte hain.
# wrapper me self bhi args me aata hai.
# example :
def method_logger(func):
    def wrapper(self, *args, **kwargs):
        print("Method called")
        return func(self, *args, **kwargs)

    return wrapper

class Calculator:
    @method_logger
    def add(self, a, b):
        return a + b

calc = Calculator()
print(calc.add(10, 20))


# 32.👉⭐ staticmethod decorator :
# @staticmethod built-in decorator hai.
# Static method class ke andar normal function ki tarah behave karta hai.
# example :
class MathTool:
    @staticmethod
    def square(number):
        return number * number

print(MathTool.square(5))


# 33.👉⭐ classmethod decorator :
# @classmethod built-in decorator hai.
# Class method me cls parameter class ko represent karta hai.
# example :
class Person:
    default_role = "Student"

    @classmethod
    def create_default(cls, name):
        return cls(name, cls.default_role)

    def __init__(self, name, role):
        self.name = name
        self.role = role

person = Person.create_default("Alice")
print(person.name, person.role)


# 34.👉⭐ property decorator :
# @property method ko attribute ki tarah access karne deta hai.
# example :
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    @property
    def area(self):
        return self.length * self.width

rectangle = Rectangle(5, 3)
print(rectangle.area)


# 35.👉⭐ property setter decorator :
# @property_name.setter attribute assignment control karta hai.
# example :
class User:
    def __init__(self):
        self._name = ""

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value.title()

user = User()
user.name = "alice"
print(user.name)


# 36.👉⭐ lru_cache decorator :
# functools.lru_cache function results cache karta hai.
# example :
from functools import lru_cache

@lru_cache(maxsize=None)
def fibonacci(number):
    if number <= 1:
        return number
    return fibonacci(number - 1) + fibonacci(number - 2)

print(fibonacci(10))


# 37.👉⭐ decorator on recursive function :
# Recursive function par decorator apply ho sakta hai.
# Caching decorator recursion ko optimize kar sakta hai.
# example :
@lru_cache(maxsize=None)
def factorial(number):
    if number == 0:
        return 1
    return number * factorial(number - 1)

print(factorial(5))


# 38.👉⭐ decorator on lambda note :
# @ syntax lambda ke upar directly use nahi hota.
# Lambda ko manually decorator se wrap kar sakte hain.
# example :
double = lambda number: number * 2
double = log_call(double)
print(double(5))


# 39.👉⭐ async decorator :
# Async function ke liye wrapper bhi async hona chahiye.
# example :
import asyncio

def async_logger(func):
    async def wrapper(*args, **kwargs):
        print("Async function called")
        return await func(*args, **kwargs)

    return wrapper

@async_logger
async def async_add(a, b):
    return a + b

async def main():
    print(await async_add(10, 20))

asyncio.run(main())


# 40.👉⭐ generator decorator :
# Generator function ko decorator wrap kar sakta hai.
# yield from original generator ki values forward karta hai.
# example :
def generator_logger(func):
    def wrapper(*args, **kwargs):
        print("Generator started")
        yield from func(*args, **kwargs)
        print("Generator ended")

    return wrapper

@generator_logger
def count_up_to(limit):
    for number in range(1, limit + 1):
        yield number

for value in count_up_to(3):
    print(value)


# 41.👉⭐ decorator with optional arguments pattern :
# Optional argument decorator advanced pattern hai.
# Simple learning ke liye separate normal and parameterized decorators samajhna better hai.
# example :
def tag(name):
    def decorator(func):
        def wrapper():
            return "<" + name + ">" + func() + "</" + name + ">"

        return wrapper

    return decorator

@tag("p")
def paragraph():
    return "Hello"

print(paragraph())


# 42.👉⭐ decorator stacking with wraps :
# Multiple decorators me wraps metadata preserve karne me help karta hai.
# example :
def deco_one(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper

def deco_two(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper

@deco_one
@deco_two
def stacked():
    return "Stacked"

print(stacked.__name__)


# 43.👉⭐ decorator for input type check :
# Decorator argument type check kar sakta hai.
# example :
def require_int(func):
    def wrapper(number):
        if not isinstance(number, int):
            return "Integer required"
        return func(number)

    return wrapper

@require_int
def double_number(number):
    return number * 2

print(double_number(5))
print(double_number("5"))


# 44.👉⭐ decorator for output type check :
# Decorator output validate kar sakta hai.
# example :
def ensure_string(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        if not isinstance(result, str):
            return str(result)
        return result

    return wrapper

@ensure_string
def get_count():
    return 10

print(get_count())


# 45.👉⭐ decorator for permission with argument :
# Parameterized decorator permission rule receive kar sakta hai.
# example :
def require_role(role):
    def decorator(func):
        def wrapper(user):
            if user.get("role") != role:
                return role + " role required"
            return func(user)

        return wrapper

    return decorator

@require_role("admin")
def admin_panel(user):
    return "Admin panel"

print(admin_panel({"role": "admin"}))


# 46.👉⭐ decorator for counting calls :
# Closure state use karke decorator call count maintain kar sakta hai.
# example :
def count_calls(func):
    count = 0

    def wrapper(*args, **kwargs):
        nonlocal count
        count = count + 1
        print("Called:", count)
        return func(*args, **kwargs)

    return wrapper

@count_calls
def hello_user(name):
    return "Hello " + name

print(hello_user("Alice"))
print(hello_user("Bob"))


# 47.👉⭐ decorator for before and after hooks :
# Decorator function ke pehle aur baad me hook code chala sakta hai.
# example :
def before_after(func):
    def wrapper(*args, **kwargs):
        print("Before hook")
        result = func(*args, **kwargs)
        print("After hook")
        return result

    return wrapper

@before_after
def task():
    print("Task running")

task()


# 48.👉⭐ common mistake: not returning wrapper :
# Decorator ko wrapper return karna chahiye.
# wrong example commented :
# def wrong_decorator(func):
#     def wrapper():
#         func()
#     # return wrapper missing


# 49.👉⭐ common mistake: calling wrapper while returning :
# return wrapper() function ko decoration time par call kar deta hai.
# Usually return wrapper chahiye.
# wrong example commented :
# def wrong_decorator(func):
#     def wrapper():
#         return func()
#     return wrapper()


# 50.👉⭐ common mistake: not forwarding args :
# Agar wrapper arguments accept nahi karta to decorated function arguments fail honge.
# wrong example commented :
# def wrong_args(func):
#     def wrapper():
#         return func()
#     return wrapper


# 51.👉⭐ common mistake: forgetting original return :
# func(*args, **kwargs) ka result return nahi karenge to output None ho sakta hai.
# correct example :
def correct_return(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper


# 52.👉⭐ common mistake: decorating too much :
# Har simple function par decorator lagana code ko hard to trace bana sakta hai.
# Decorator tab use karo jab cross-cutting behavior repeat ho raha ho.
# example :
def simple_function():
    return "Simple"

print(simple_function())


# 53.👉⭐ when to use decorator :
# Logging, timing, authentication, validation, caching, retry jaise repeated behaviors ke liye decorator useful hai.
# example :
@log_call
def divide_numbers(a, b):
    return a / b

print(divide_numbers(10, 2))


# 54.👉⭐ when not to use decorator :
# Agar behavior sirf ek jagah needed hai ya function flow hidden ho raha hai,
# direct code zyada readable ho sakta hai.
# example :
def direct_task():
    print("Before")
    print("Task")
    print("After")

direct_task()


# 55.👉⭐ decorator best practice :
# Decorator me *args/**kwargs forward karo, original result return karo,
# aur functools.wraps use karo.
# example :
def best_practice_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper


# 🔥 important notes :
# 1. Decorator function ke behavior ko extend/modify karta hai.
# 2. Decorator original function ko argument ke roop me receive karta hai.
# 3. Decorator usually wrapper function return karta hai.
# 4. @decorator syntax function = decorator(function) ka short form hai.
# 5. Wrapper original function ke before/after extra code chala sakta hai.
# 6. Wrapper ko original function ka result return karna chahiye.
# 7. Wrapper me *args and **kwargs use karna best practice hai.
# 8. Decorator closure use karta hai.
# 9. functools.wraps metadata preserve karta hai.
# 10. Decorator with arguments ke liye extra outer function hota hai.
# 11. Multiple decorators bottom to top apply hote hain.
# 12. Decorator logging, timing, validation, auth, caching, retry ke liye useful hai.
# 13. @staticmethod, @classmethod, @property built-in decorators hain.
# 14. Async function ke liye async wrapper chahiye.
# 15. Generator decorator me yield from useful hota hai.
# 16. Class bhi decorator ki tarah callable ho sakti hai.
# 17. return wrapper aur return wrapper() me difference samjho.
# 18. Decorator flow hidden kar sakta hai, overuse avoid karo.
# 19. Decorated function ke arguments forward karna zaroori hai.
# 20. Clean decorators small, focused, reusable hote hain.


# 👉 all topic names only :
# decorator
# decorator function
# wrapper function
# @ syntax
# manual decoration
# decorator with return value
# missing return result mistake
# decorator with arguments using *args
# decorator with keyword arguments using **kwargs
# decorator with *args and **kwargs
# decorator and closure
# decorator execution time
# logging decorator
# timing decorator
# validation decorator
# authentication decorator
# authorization decorator
# caching decorator
# retry decorator
# decorator modifying input
# decorator modifying output
# decorator with arguments
# parameterized decorator
# multiple decorators
# decorator order
# functools.wraps
# without functools.wraps problem
# decorator preserving metadata
# class decorator for function
# decorator for class
# method decorator
# staticmethod decorator
# classmethod decorator
# property decorator
# property setter decorator
# lru_cache decorator
# decorator on recursive function
# decorator on lambda note
# async decorator
# generator decorator
# decorator with optional arguments pattern
# decorator stacking with wraps
# decorator for input type check
# decorator for output type check
# decorator for permission with argument
# decorator for counting calls
# decorator for before and after hooks
# common mistake: not returning wrapper
# common mistake: calling wrapper while returning
# common mistake: not forwarding args
# common mistake: forgetting original return
# common mistake: decorating too much
# when to use decorator
# when not to use decorator
# decorator best practice
'''
