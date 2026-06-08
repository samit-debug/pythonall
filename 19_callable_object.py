'''# 👉 callable object in python functions :
# In this topic we will learn callable object deeply, same notes structure as function call topic.
# Callable ka matlab hota hai aisi cheez jise function ki tarah parentheses () laga kar call kar sakein.
# Python me functions callable hote hain, methods callable hote hain, classes callable hoti hain,
# aur jis object/class me __call__ method define hota hai uska object bhi callable hota hai.
#
# 👉 syntax of callable object :
# class ClassName:
#     def __call__(self, arguments):
#         statements
#
# object_name = ClassName()
# object_name(arguments)
#
# 👉 example of callable object by code :
class Greeter:
    def __call__(self, name):
        return "Hello " + name

greet = Greeter()
print(greet("Alice"))
#
# 👉 type/use of callable object :
# Callable objects ko alag-alag situations me use kiya ja sakta hai:
# callable(), function callable, lambda callable, class callable, method callable,
# object with __call__, stateful callable, decorator class, callback object,
# validator object, strategy object, partial object, type hints with Callable,
# aur common mistakes jaise object ko call karna without __call__.


# 1.👉⭐ callable :
# Callable wo object hota hai jise parentheses () ke sath call kar sakte hain.
# example :
def greet():
    return "Hello"

print(greet())


# 2.👉⭐ callable function :
# Normal function callable hota hai.
# example :
def add(a, b):
    return a + b

print(callable(add))
print(add(10, 20))


# 3.👉⭐ callable lambda :
# Lambda function bhi callable hota hai.
# example :
double = lambda number: number * 2
print(callable(double))
print(double(5))


# 4.👉⭐ callable class :
# Class callable hoti hai kyunki class ko call karne par object create hota hai.
# example :
class Student:
    def __init__(self, name):
        self.name = name

student = Student("Alice")
print(callable(Student))
print(student.name)


# 5.👉⭐ callable method :
# Object ka method callable hota hai.
# example :
class Calculator:
    def add(self, a, b):
        return a + b

calc = Calculator()
print(callable(calc.add))
print(calc.add(10, 20))


# 6.👉⭐ callable object with __call__ :
# Agar class me __call__ method define ho to us class ka object function ki tarah call ho sakta hai.
# example :
class Multiplier:
    def __call__(self, a, b):
        return a * b

multiply = Multiplier()
print(callable(multiply))
print(multiply(5, 4))


# 7.👉⭐ __call__ magic method :
# __call__ magic method object ko callable banata hai.
# example :
class SayHello:
    def __call__(self):
        print("Hello")

hello = SayHello()
hello()


# 8.👉⭐ callable object with state :
# Callable object apne andar state/data store kar sakta hai.
# example :
class Counter:
    def __init__(self):
        self.count = 0

    def __call__(self):
        self.count = self.count + 1
        return self.count

counter = Counter()
print(counter())
print(counter())


# 9.👉⭐ callable object with parameters :
# __call__ method parameters receive kar sakta hai.
# example :
class Power:
    def __call__(self, base, exponent):
        return base ** exponent

power = Power()
print(power(2, 3))


# 10.👉⭐ callable object as callback :
# Callable object callback function ki jagah pass ho sakta hai.
# example :
class DoneCallback:
    def __call__(self):
        print("Done")

def run_task(callback):
    print("Running task")
    callback()

run_task(DoneCallback())


# 11.👉⭐ callable object as validator :
# Callable object validation rule store kar sakta hai.
# example :
class MinimumLength:
    def __init__(self, length):
        self.length = length

    def __call__(self, text):
        return len(text) >= self.length

check_password = MinimumLength(8)
print(check_password("secret"))
print(check_password("verysecret"))


# 12.👉⭐ callable object as strategy :
# Different callable objects behavior change kar sakte hain.
# example :
class Add:
    def __call__(self, a, b):
        return a + b

class Multiply:
    def __call__(self, a, b):
        return a * b

def calculate(a, b, operation):
    return operation(a, b)

print(calculate(10, 20, Add()))
print(calculate(10, 20, Multiply()))


# 13.👉⭐ callable object in map :
# map() callable object accept kar sakta hai.
# example :
class Square:
    def __call__(self, number):
        return number * number

print(list(map(Square(), [1, 2, 3])))


# 14.👉⭐ callable object in sorted key :
# sorted key ke roop me callable object use ho sakta hai.
# example :
class ByAge:
    def __call__(self, student):
        return student[1]

students = [("Alice", 20), ("Bob", 18)]
print(sorted(students, key=ByAge()))


# 15.👉⭐ callable object as decorator :
# Class based decorator callable object ka practical example hai.
# example :
class Logger:
    def __init__(self, func):
        self.func = func

    def __call__(self, *args, **kwargs):
        print("Calling function")
        return self.func(*args, **kwargs)

@Logger
def add_numbers(a, b):
    return a + b

print(add_numbers(10, 20))


# 16.👉⭐ callable function with attributes :
# Function object par attributes attach kiye ja sakte hain.
# example :
def hello():
    return "Hello"

hello.language = "English"
print(hello.language)


# 17.👉⭐ callable object attributes :
# Callable object state attributes ke through store karta hai.
# example :
class Greeter:
    def __init__(self, message):
        self.message = message

    def __call__(self, name):
        return self.message + " " + name

greeter = Greeter("Welcome")
print(greeter("Alice"))


# 18.👉⭐ callable check with callable() :
# callable() True return karta hai agar object callable hai.
# example :
print(callable(print))
print(callable(10))


# 19.👉⭐ non-callable object :
# Normal int/list/dict object callable nahi hote jab tak __call__ na ho.
# example :
number = 10
print(callable(number))


# 20.👉⭐ TypeError when calling non-callable :
# Non-callable object ko call karne par TypeError aata hai.
# example commented :
# number = 10
# number()                                  # wrong, int object is not callable


# 21.👉⭐ callable object vs function :
# Function simple behavior ke liye good hai.
# Callable object tab useful hai jab state maintain karni ho.
# example :
def double(number):
    return number * 2

class Double:
    def __call__(self, number):
        return number * 2

print(double(5))
print(Double()(5))


# 22.👉⭐ callable object vs closure :
# Closure bhi state remember kar sakta hai.
# Callable object class-based stateful alternative hai.
# example :
def make_counter():
    count = 0

    def counter():
        nonlocal count
        count = count + 1
        return count

    return counter

closure_counter = make_counter()
print(closure_counter())


# 23.👉⭐ callable object type hint :
# Callable type hint function/callable parameter ke liye use hota hai.
# example :
from typing import Callable

def apply(func: Callable[[int], int], value: int) -> int:
    return func(value)

print(apply(lambda number: number * 2, 5))


# 24.👉⭐ callable object with *args :
# __call__ me *args use ho sakta hai.
# example :
class Total:
    def __call__(self, *numbers):
        return sum(numbers)

total = Total()
print(total(1, 2, 3))


# 25.👉⭐ callable object with **kwargs :
# __call__ me **kwargs use ho sakta hai.
# example :
class ProfileBuilder:
    def __call__(self, **details):
        return details

build_profile = ProfileBuilder()
print(build_profile(name="Alice", age=20))


# 26.👉⭐ partial object is callable :
# functools.partial se bana object callable hota hai.
# example :
from functools import partial

def power(base, exponent):
    return base ** exponent

square = partial(power, exponent=2)
print(callable(square))
print(square(5))


# 27.👉⭐ callable object in class attribute :
# Callable object class attribute me store ho sakta hai.
# example :
class Tool:
    operation = Square()

print(Tool.operation(5))


# 28.👉⭐ common mistake: forgetting __call__ :
# Object ko function ki tarah call karna hai to class me __call__ define hona chahiye.
# example commented :
# class Demo:
#     pass
# demo = Demo()
# demo()                                    # wrong


# 29.👉⭐ common mistake: wrong __call__ parameters :
# __call__ ke parameters call ke arguments se match hone chahiye.
# example :
class OneArgument:
    def __call__(self, value):
        return value

one = OneArgument()
print(one("Python"))
# one("A", "B")                             # wrong, too many arguments


# 30.👉⭐ when to use callable object :
# Jab function-like behavior ke sath state/configuration maintain karni ho,
# callable object useful hota hai.
# example :
class Prefixer:
    def __init__(self, prefix):
        self.prefix = prefix

    def __call__(self, text):
        return self.prefix + text

add_hash = Prefixer("#")
print(add_hash("Python"))


# 31.👉⭐ when not to use callable object :
# Simple one-time operation ke liye normal function zyada readable hota hai.
# example :
def add_prefix(prefix, text):
    return prefix + text

print(add_prefix("#", "Python"))


# 32.👉⭐ callable object best practice :
# __call__ behavior clear rakho, state meaningful rakho, aur class name action/purpose bataye.
# example :
class TaxCalculator:
    def __init__(self, rate):
        self.rate = rate

    def __call__(self, price):
        return price + (price * self.rate)

gst = TaxCalculator(0.18)
print(gst(100))


# 🔥 important notes :
# 1. Callable object ko parentheses () se call kar sakte hain.
# 2. Functions callable hote hain.
# 3. Lambda functions callable hote hain.
# 4. Classes callable hoti hain, call karne par object create hota hai.
# 5. Methods callable hote hain.
# 6. Object callable tab hota hai jab class me __call__ method ho.
# 7. callable() check karta hai object callable hai ya nahi.
# 8. Non-callable object call karne par TypeError aata hai.
# 9. Callable object state maintain kar sakta hai.
# 10. Callable objects callbacks, validators, strategies, decorators me useful hote hain.
# 11. __call__ parameters call ke arguments se match hone chahiye.
# 12. functools.partial object callable hota hai.
# 13. Callable type hint function/callable parameters ke liye useful hai.
# 14. Simple behavior ke liye normal function enough hota hai.
# 15. Stateful function-like behavior ke liye callable object useful hota hai.


# 👉 all topic names only :
# callable
# callable function
# callable lambda
# callable class
# callable method
# callable object with __call__
# __call__ magic method
# callable object with state
# callable object with parameters
# callable object as callback
# callable object as validator
# callable object as strategy
# callable object in map
# callable object in sorted key
# callable object as decorator
# callable function with attributes
# callable object attributes
# callable check with callable()
# non-callable object
# TypeError when calling non-callable
# callable object vs function
# callable object vs closure
# callable object type hint
# callable object with *args
# callable object with **kwargs
# partial object is callable
# callable object in class attribute
# common mistake: forgetting __call__
# common mistake: wrong __call__ parameters
# when to use callable object
# when not to use callable object
# callable object best practice
'''
