'''# 👉 higher-order function in python :
# In this topic we will learn higher-order function deeply, same notes structure as function call topic.
# Higher-order function wo function hota hai jo:
# 1. kisi function ko argument ke roop me receive kare
# 2. ya function ko return kare
# 3. ya dono kaam kare
# Python me functions first-class objects hote hain, isliye unhe variable me store,
# argument me pass, return, list/dictionary me store kiya ja sakta hai.
#
# 👉 syntax of higher-order function :
# def higher_order(func, value):
#     return func(value)
#
# 👉 example of higher-order function by code :
def apply_function(func, value):
    return func(value)

def square(number):
    return number * number

print(apply_function(square, 5))            # this will print 25
#
# 👉 type/use of higher-order function :
# Higher-order functions ko alag-alag situations me use kiya ja sakta hai:
# function as argument, function as return value, callback, map, filter, reduce,
# sorted key, custom operations, decorators, closures, composition, partial,
# strategy pattern, validation, event handling, pipeline, aur common mistakes
# jaise function call karke pass kar dena, return function vs return result confusion.


# 1.👉⭐ higher-order function :
# Higher-order function kisi function ko argument me leta hai ya function return karta hai.
# example :
def call_function(func):
    return func()

def say_hello():
    return "Hello"

print(call_function(say_hello))


# 2.👉⭐ first-class function :
# Python me function first-class object hota hai.
# Function ko variable me store, pass, return kar sakte hain.
# example :
def greet(name):
    return "Hello " + name

my_function = greet
print(my_function("Alice"))


# 3.👉⭐ function stored in variable :
# Function name ko variable me assign kar sakte hain.
# example :
def add(a, b):
    return a + b

operation = add
print(operation(10, 20))


# 4.👉⭐ function as argument :
# Function ko dusre function me argument ke roop me pass kar sakte hain.
# example :
def apply(func, value):
    return func(value)

def double(number):
    return number * 2

print(apply(double, 10))


# 5.👉⭐ function as return value :
# Function dusra function return kar sakta hai.
# example :
def get_greet():
    def greet(name):
        return "Hello " + name

    return greet

greet_function = get_greet()
print(greet_function("Alice"))


# 6.👉⭐ passing lambda as argument :
# Lambda short function ko directly argument ke roop me pass kar sakte hain.
# example :
def apply_operation(func, a, b):
    return func(a, b)

print(apply_operation(lambda x, y: x + y, 10, 20))


# 7.👉⭐ returning lambda :
# Function lambda return kar sakta hai.
# example :
def make_multiplier(factor):
    return lambda number: number * factor

triple = make_multiplier(3)
print(triple(5))


# 8.👉⭐ callback function :
# Callback wo function hota hai jo dusre function ko pass hota hai
# aur baad me call hota hai.
# example :
def download_file(callback):
    print("File downloaded")
    callback()

def show_done():
    print("Done")

download_file(show_done)


# 9.👉⭐ callback with arguments :
# Callback arguments receive kar sakta hai.
# example :
def process(value, callback):
    return callback(value)

print(process(10, lambda number: number * 2))


# 10.👉⭐ map function :
# map() function ek function ko iterable ke har item par apply karta hai.
# example :
numbers = [1, 2, 3, 4]
squares = list(map(lambda number: number * number, numbers))
print(squares)


# 11.👉⭐ filter function :
# filter() condition ke according iterable ke items filter karta hai.
# example :
numbers = [1, 2, 3, 4, 5, 6]
even_numbers = list(filter(lambda number: number % 2 == 0, numbers))
print(even_numbers)


# 12.👉⭐ reduce function :
# reduce() iterable ko combine karke single value banata hai.
# Ye functools module me hota hai.
# example :
from functools import reduce

numbers = [1, 2, 3, 4]
total = reduce(lambda a, b: a + b, numbers)
print(total)


# 13.👉⭐ sorted with key function :
# sorted() me key parameter higher-order behavior ka example hai.
# key function har item par apply hota hai.
# example :
students = [("Alice", 20), ("Bob", 18), ("Charlie", 22)]
print(sorted(students, key=lambda student: student[1]))


# 14.👉⭐ max with key function :
# max() custom key function accept karta hai.
# example :
students = [("Alice", 20), ("Bob", 18), ("Charlie", 22)]
print(max(students, key=lambda student: student[1]))


# 15.👉⭐ min with key function :
# min() custom key function accept karta hai.
# example :
students = [("Alice", 20), ("Bob", 18), ("Charlie", 22)]
print(min(students, key=lambda student: student[1]))


# 16.👉⭐ function list :
# Functions ko list me store karke loop me call kar sakte hain.
# example :
functions = [
    lambda number: number + 1,
    lambda number: number * 2,
    lambda number: number ** 2,
]
for func in functions:
    print(func(5))


# 17.👉⭐ function dictionary :
# Functions ko dictionary me store karke operation choose kar sakte hain.
# example :
operations = {
    "add": lambda a, b: a + b,
    "subtract": lambda a, b: a - b,
    "multiply": lambda a, b: a * b,
}
print(operations["add"](10, 5))


# 18.👉⭐ strategy pattern with functions :
# Different strategy functions pass karke behavior change kar sakte hain.
# example :
def calculate(a, b, strategy):
    return strategy(a, b)

def add_strategy(a, b):
    return a + b

def multiply_strategy(a, b):
    return a * b

print(calculate(10, 20, add_strategy))
print(calculate(10, 20, multiply_strategy))


# 19.👉⭐ function composition :
# Function composition me ek function ka output dusre function ka input banta hai.
# example :
def compose(func1, func2):
    def composed(value):
        return func1(func2(value))

    return composed

double = lambda number: number * 2
square = lambda number: number * number
double_then_square = compose(square, double)
print(double_then_square(5))


# 20.👉⭐ pipeline functions :
# Pipeline me value multiple functions se pass hoti hai.
# example :
def pipeline(value, *functions):
    for func in functions:
        value = func(value)
    return value

print(pipeline(5, lambda x: x + 1, lambda x: x * 2, lambda x: x ** 2))


# 21.👉⭐ decorator as higher-order function :
# Decorator higher-order function hota hai kyunki wo function receive karta hai aur function return karta hai.
# example :
def logger(func):
    def wrapper(*args, **kwargs):
        print("Calling function")
        return func(*args, **kwargs)

    return wrapper

@logger
def greet(name):
    return "Hello " + name

print(greet("Alice"))


# 22.👉⭐ closure as higher-order function :
# Closure factory function higher-order function ka example ho sakta hai.
# example :
def make_power(exponent):
    def power(base):
        return base ** exponent

    return power

square = make_power(2)
print(square(5))


# 23.👉⭐ partial function :
# functools.partial kuch arguments fix karke new function banata hai.
# example :
from functools import partial

def power(base, exponent):
    return base ** exponent

square = partial(power, exponent=2)
print(square(5))


# 24.👉⭐ operator module alternative :
# operator module me predefined function objects milte hain.
# example :
from operator import add

print(add(10, 20))


# 25.👉⭐ itemgetter as key function :
# operator.itemgetter sorted key me lambda ka alternative hai.
# example :
from operator import itemgetter

students = [("Alice", 20), ("Bob", 18)]
print(sorted(students, key=itemgetter(1)))


# 26.👉⭐ attrgetter as key function :
# operator.attrgetter object attribute ke basis par key function banata hai.
# example :
from operator import attrgetter

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

students = [Student("Alice", 20), Student("Bob", 18)]
for student in sorted(students, key=attrgetter("age")):
    print(student.name, student.age)


# 27.👉⭐ all with predicate function :
# Predicate function True/False return karta hai.
# all() sab values true hone par True return karta hai.
# example :
is_positive = lambda number: number > 0
numbers = [1, 2, 3]
print(all(is_positive(number) for number in numbers))


# 28.👉⭐ any with predicate function :
# any() kisi bhi value true hone par True return karta hai.
# example :
is_even = lambda number: number % 2 == 0
numbers = [1, 3, 5, 8]
print(any(is_even(number) for number in numbers))


# 29.👉⭐ custom filter function :
# Apna filter higher-order function bana sakte hain.
# example :
def my_filter(predicate, items):
    result = []
    for item in items:
        if predicate(item):
            result.append(item)
    return result

print(my_filter(lambda number: number > 2, [1, 2, 3, 4]))


# 30.👉⭐ custom map function :
# Apna map higher-order function bana sakte hain.
# example :
def my_map(func, items):
    result = []
    for item in items:
        result.append(func(item))
    return result

print(my_map(lambda number: number * 2, [1, 2, 3]))


# 31.👉⭐ custom reduce function :
# Apna reduce higher-order function bana sakte hain.
# example :
def my_reduce(func, items, initial):
    result = initial
    for item in items:
        result = func(result, item)
    return result

print(my_reduce(lambda a, b: a + b, [1, 2, 3], 0))


# 32.👉⭐ function returning function with configuration :
# Outer function configuration receive karke customized function return kar sakta hai.
# example :
def make_validator(minimum):
    def validate(value):
        return value >= minimum

    return validate

adult = make_validator(18)
print(adult(20))


# 33.👉⭐ higher-order function with *args :
# Higher-order function args ko received function me forward kar sakta hai.
# example :
def call_with_args(func, *args):
    return func(*args)

print(call_with_args(lambda a, b, c: a + b + c, 1, 2, 3))


# 34.👉⭐ higher-order function with **kwargs :
# Higher-order function kwargs ko received function me forward kar sakta hai.
# example :
def call_with_kwargs(func, **kwargs):
    return func(**kwargs)

def introduce(name, city):
    return name + " lives in " + city

print(call_with_kwargs(introduce, name="Alice", city="Delhi"))


# 35.👉⭐ method as function argument :
# Bound method ko function argument ke roop me pass kar sakte hain.
# example :
class Printer:
    def print_message(self, message):
        print(message)

printer = Printer()
def call_callback(callback, message):
    callback(message)

call_callback(printer.print_message, "Hello")


# 36.👉⭐ built-in function as argument :
# Built-in functions bhi pass ho sakte hain.
# example :
words = ["hello", "python"]
print(list(map(str.upper, words)))


# 37.👉⭐ function annotations with higher-order function :
# Type hints me Callable use karke function parameter ka type show kar sakte hain.
# example :
from typing import Callable

def apply_typed(func: Callable[[int], int], value: int) -> int:
    return func(value)

print(apply_typed(lambda number: number * 2, 5))


# 38.👉⭐ returning Callable type hint :
# Function returning function ke liye Callable return type hint use hota hai.
# example :
def make_double() -> Callable[[int], int]:
    return lambda number: number * 2

double_func = make_double()
print(double_func(5))


# 39.👉⭐ common mistake: passing function call result :
# Function pass karna hai to name pass karo, func() nahi.
# func() result pass karta hai.
# example :
def show():
    return "Hello"

def caller(func):
    return func()

print(caller(show))                         # correct
# print(caller(show()))                     # wrong, show() ka result pass ho gaya


# 40.👉⭐ common mistake: return function vs return result :
# return inner function object return karta hai.
# return inner() function ka result return karta hai.
# example :
def return_function():
    def inner():
        return "Result"

    return inner

func = return_function()
print(func())


# 41.👉⭐ common mistake: map object not list :
# Python 3 me map object lazy iterator hota hai.
# Output dekhne ke liye list() use kar sakte hain.
# example :
mapped = map(lambda number: number * 2, [1, 2, 3])
print(list(mapped))


# 42.👉⭐ common mistake: filter object not list :
# Python 3 me filter object lazy iterator hota hai.
# example :
filtered = filter(lambda number: number > 1, [1, 2, 3])
print(list(filtered))


# 43.👉⭐ common mistake: reduce without import :
# reduce use karne ke liye functools se import karna hota hai.
# example :
from functools import reduce
print(reduce(lambda a, b: a + b, [1, 2, 3]))


# 44.👉⭐ when to use higher-order function :
# Jab behavior ko parameterize karna ho ya repeated pattern abstract karna ho,
# higher-order function useful hota hai.
# example :
def transform(items, func):
    return [func(item) for item in items]

print(transform([1, 2, 3], lambda number: number + 10))


# 45.👉⭐ when not to use higher-order function :
# Agar simple direct code zyada readable hai, unnecessary abstraction avoid karo.
# example :
numbers = [1, 2, 3]
doubled = [number * 2 for number in numbers]
print(doubled)


# 46.👉⭐ higher-order function best practice :
# Function names clear rakho, passed function ka expected input/output clear rakho,
# aur complex lambda ke badle def use karo.
# example :
def apply_discount(price, discount_func):
    return discount_func(price)

def ten_off(price):
    return price - 10

print(apply_discount(100, ten_off))


# 🔥 important notes :
# 1. Higher-order function function ko argument me leta hai ya function return karta hai.
# 2. Python me functions first-class objects hain.
# 3. Function ko variable me store kar sakte hain.
# 4. Function ko list/dictionary me store kar sakte hain.
# 5. Function ko dusre function me argument bana sakte hain.
# 6. Function dusra function return kar sakta hai.
# 7. Callback higher-order function ka common use case hai.
# 8. map, filter, reduce higher-order functions hain.
# 9. sorted, min, max key function accept karte hain.
# 10. Decorator higher-order function hota hai.
# 11. Closure higher-order pattern ka part ho sakta hai.
# 12. partial fixed arguments ke sath new function banata hai.
# 13. map/filter Python 3 me lazy objects return karte hain.
# 14. reduce functools module me hota hai.
# 15. Function pass karna ho to func pass karo, func() nahi.
# 16. return inner aur return inner() me difference samjho.
# 17. Callable type hint function parameters ke liye useful hai.
# 18. Higher-order functions flexibility dete hain.
# 19. Over-abstraction readability reduce kar sakti hai.
# 20. Complex logic ke liye clear def function use karo.


# 👉 all topic names only :
# higher-order function
# first-class function
# function stored in variable
# function as argument
# function as return value
# passing lambda as argument
# returning lambda
# callback function
# callback with arguments
# map function
# filter function
# reduce function
# sorted with key function
# max with key function
# min with key function
# function list
# function dictionary
# strategy pattern with functions
# function composition
# pipeline functions
# decorator as higher-order function
# closure as higher-order function
# partial function
# operator module alternative
# itemgetter as key function
# attrgetter as key function
# all with predicate function
# any with predicate function
# custom filter function
# custom map function
# custom reduce function
# function returning function with configuration
# higher-order function with *args
# higher-order function with **kwargs
# method as function argument
# built-in function as argument
# function annotations with higher-order function
# returning Callable type hint
# common mistake: passing function call result
# common mistake: return function vs return result
# common mistake: map object not list
# common mistake: filter object not list
# common mistake: reduce without import
# when to use higher-order function
# when not to use higher-order function
# higher-order function best practice
'''
