'''# 👉 partial function in python :
# In this topic we will learn partial function deeply, same notes structure as function call topic.
# Partial function ka matlab hota hai kisi function ke kuch arguments ko pehle se fix karke
# ek new function banana.
# Python me functools.partial partial function banane ke liye use hota hai.
# Partial function reusable customized function create karne me useful hota hai.
#
# 👉 syntax of partial function :
# from functools import partial
# new_function = partial(original_function, fixed_arguments)
#
# 👉 example of partial function by code :
from functools import partial

def power(base, exponent):
    return base ** exponent

square = partial(power, exponent=2)
print(square(5))
#
# 👉 type/use of partial function :
# Partial function ko alag-alag situations me use kiya ja sakta hai:
# positional argument fix karna, keyword argument fix karna, built-in functions customize karna,
# callbacks, map/filter/sorted key, decorators ke alternatives, class methods,
# partialmethod, async function partial, closure/lambda alternatives, aur common mistakes.


# 1.👉⭐ partial function :
# Partial function original function ke kuch arguments fix karke new function banata hai.
# example :
def add(a, b):
    return a + b

add_five = partial(add, 5)
print(add_five(3))


# 2.👉⭐ functools.partial :
# functools.partial Python ka built-in helper hai partial functions banane ke liye.
# example :
from functools import partial

def multiply(a, b):
    return a * b

double = partial(multiply, 2)
print(double(10))


# 3.👉⭐ fixing positional argument :
# partial original function ke starting positional arguments fix kar sakta hai.
# example :
def subtract(a, b):
    return a - b

subtract_from_10 = partial(subtract, 10)
print(subtract_from_10(3))


# 4.👉⭐ fixing keyword argument :
# Keyword argument ko fix karke new function bana sakte hain.
# example :
def greet(name, message):
    return message + " " + name

say_hello = partial(greet, message="Hello")
print(say_hello("Alice"))


# 5.👉⭐ partial with multiple fixed arguments :
# Multiple arguments fix kar sakte hain.
# example :
def calculate(a, b, c):
    return a + b + c

add_10_20 = partial(calculate, 10, 20)
print(add_10_20(30))


# 6.👉⭐ partial object is callable :
# partial() se bana object callable hota hai.
# example :
def square_number(number):
    return number * number

square_func = partial(square_number)
print(callable(square_func))
print(square_func(5))


# 7.👉⭐ partial args attribute :
# partial object ke .args me fixed positional arguments hote hain.
# example :
def add(a, b):
    return a + b

add_ten = partial(add, 10)
print(add_ten.args)


# 8.👉⭐ partial keywords attribute :
# partial object ke .keywords me fixed keyword arguments hote hain.
# example :
def power(base, exponent):
    return base ** exponent

square = partial(power, exponent=2)
print(square.keywords)


# 9.👉⭐ partial func attribute :
# partial object ke .func me original function hota hai.
# example :
print(square.func)


# 10.👉⭐ partial with built-in function :
# Built-in functions ke sath partial use kar sakte hain.
# example :
int_base_2 = partial(int, base=2)
print(int_base_2("1010"))


# 11.👉⭐ partial with print :
# print ke default sep/end fix kar sakte hain.
# example :
print_dash = partial(print, sep="-")
print_dash("A", "B", "C")


# 12.👉⭐ partial with sorted key :
# Partial key function customize karne me useful ho sakta hai.
# example :
def get_index(item, index):
    return item[index]

by_age = partial(get_index, index=1)
students = [("Alice", 20), ("Bob", 18)]
print(sorted(students, key=by_age))


# 13.👉⭐ partial as callback :
# Callback me kuch arguments fix karne ke liye partial useful hai.
# example :
def show_message(prefix, message):
    print(prefix + ": " + message)

callback = partial(show_message, "INFO")
callback("Task completed")


# 14.👉⭐ partial in map :
# map ke function me fixed argument use kar sakte hain.
# example :
def multiply(a, b):
    return a * b

double = partial(multiply, 2)
print(list(map(double, [1, 2, 3])))


# 15.👉⭐ partial vs lambda :
# Lambda bhi fixed argument behavior de sakta hai.
# partial kabhi more direct aur readable hota hai.
# example :
def power(base, exponent):
    return base ** exponent

square_lambda = lambda number: power(number, 2)
square_partial = partial(power, exponent=2)
print(square_lambda(5))
print(square_partial(5))


# 16.👉⭐ partial vs closure :
# Closure bhi configuration remember kar sakta hai.
# partial simple argument fixing ke liye useful hai.
# example :
def make_multiplier(factor):
    def multiply(number):
        return factor * number
    return multiply

triple = make_multiplier(3)
print(triple(5))


# 17.👉⭐ partial with methods :
# Bound method ke sath partial use kar sakte hain.
# example :
class Calculator:
    def add(self, a, b):
        return a + b

calc = Calculator()
add_ten = partial(calc.add, 10)
print(add_ten(5))


# 18.👉⭐ partialmethod :
# functools.partialmethod class methods ke liye method variant create karta hai.
# example :
from functools import partialmethod

class Greeter:
    def greet(self, message, name):
        return message + " " + name

    say_hello = partialmethod(greet, "Hello")

greeter = Greeter()
print(greeter.say_hello("Alice"))


# 19.👉⭐ partial with class constructor :
# Class constructor ke arguments fix kar sakte hain.
# example :
class Student:
    def __init__(self, course, name):
        self.course = course
        self.name = name

PythonStudent = partial(Student, "Python")
student = PythonStudent("Alice")
print(student.course, student.name)


# 20.👉⭐ partial with decorator-like use :
# Partial configured function create kar sakta hai.
# example :
def add_prefix(prefix, text):
    return prefix + text

hash_prefix = partial(add_prefix, "#")
print(hash_prefix("Python"))


# 21.👉⭐ partial with async function :
# Async function par partial call karne se new callable banta hai jo coroutine return karega.
# example :
import asyncio

async def async_add(a, b):
    return a + b

async_add_ten = partial(async_add, 10)

async def main():
    print(await async_add_ten(20))

asyncio.run(main())


# 22.👉⭐ partial with *args :
# Partial original function ke positional arguments fix karta hai,
# baaki arguments call time par pass hote hain.
# example :
def total(a, b, c, d):
    return a + b + c + d

add_first_two = partial(total, 1, 2)
print(add_first_two(3, 4))


# 23.👉⭐ partial with **kwargs :
# Partial keyword arguments fix karta hai, call time par baaki keywords pass ho sakte hain.
# example :
def create_user(name, role="Student", active=True):
    return name, role, active

create_admin = partial(create_user, role="Admin")
print(create_admin("Alice"))


# 24.👉⭐ overriding partial keyword :
# Call time par same keyword pass karke fixed keyword override ho sakta hai.
# example :
def greet(name, message="Hello"):
    return message + " " + name

welcome = partial(greet, message="Welcome")
print(welcome("Alice"))
print(welcome("Bob", message="Hi"))


# 25.👉⭐ common mistake: wrong argument order :
# partial positional arguments left se fix karta hai.
# Agar wrong position fix ho gayi to result wrong ho sakta hai.
# example :
def divide(a, b):
    return a / b

divide_by_2 = partial(divide, b=2)
print(divide_by_2(10))


# 26.👉⭐ common mistake: too many arguments :
# Fixed arguments aur call-time arguments total function signature se match hone chahiye.
# example commented :
# def add(a, b):
#     return a + b
# add_ten = partial(add, 10)
# add_ten(20, 30)                           # wrong


# 27.👉⭐ common mistake: partial hides signature :
# Partial object ka signature original function se less obvious ho sakta hai.
# Clear names use karo.
# example :
calculate_square = partial(power, exponent=2)
print(calculate_square(6))


# 28.👉⭐ when to use partial :
# Jab same function ko fixed arguments ke sath baar-baar call karna ho,
# partial useful hota hai.
# example :
to_percent = partial(round, ndigits=2)
print(to_percent(12.3456))


# 29.👉⭐ when not to use partial :
# Agar logic complex hai ya readability kam ho rahi hai,
# normal def function zyada clear ho sakta hai.
# example :
def square_clear(number):
    return power(number, 2)

print(square_clear(5))


# 30.👉⭐ partial best practice :
# Partial function ko meaningful variable name do aur fixed arguments clear rakho.
# example :
calculate_gst_price = partial(calculate_price := (lambda price, rate: price + price * rate), rate=0.18)
print(calculate_gst_price(100))


# 🔥 important notes :
# 1. Partial function kuch arguments fix karke new function banata hai.
# 2. functools.partial partial function banane ke liye use hota hai.
# 3. Partial object callable hota hai.
# 4. Positional arguments left se fix hote hain.
# 5. Keyword arguments name ke through fix hote hain.
# 6. partial object me .func, .args, .keywords attributes hote hain.
# 7. partial built-in functions ke sath use ho sakta hai.
# 8. partial callbacks me useful hota hai.
# 9. partial lambda/closure ka simple alternative ho sakta hai.
# 10. partialmethod class methods ke variants banane ke liye use hota hai.
# 11. Fixed aur call-time arguments function signature se match hone chahiye.
# 12. Meaningful names partial readability improve karte hain.
# 13. Complex logic ke liye def function better ho sakta hai.
# 14. Async function par partial coroutine-returning callable bana sakta hai.
# 15. Partial ko simple argument fixing ke liye use karna best hai.


# 👉 all topic names only :
# partial function
# functools.partial
# fixing positional argument
# fixing keyword argument
# partial with multiple fixed arguments
# partial object is callable
# partial args attribute
# partial keywords attribute
# partial func attribute
# partial with built-in function
# partial with print
# partial with sorted key
# partial as callback
# partial in map
# partial vs lambda
# partial vs closure
# partial with methods
# partialmethod
# partial with class constructor
# partial with decorator-like use
# partial with async function
# partial with *args
# partial with **kwargs
# overriding partial keyword
# common mistake: wrong argument order
# common mistake: too many arguments
# common mistake: partial hides signature
# when to use partial
# when not to use partial
# partial best practice
'''
