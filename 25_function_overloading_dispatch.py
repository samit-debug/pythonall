'''# 👉 function overloading and dispatch in python :
# In this topic we will learn function overloading and dispatch deeply, same notes structure as function call topic.
# Function overloading ka matlab hota hai same function name se different inputs ke according different behavior.
# Python me traditional overloading directly nahi hoti jaise Java/C++ me hoti hai.
# Python me agar same naam se function dobara define karte hain, to old function replace ho jata hai.
# Python me overloading-like behavior default arguments, *args, **kwargs, type checking,
# functools.singledispatch, singledispatchmethod, dictionary dispatch, aur manual dispatch se achieve karte hain.
#
# 👉 syntax/example idea of dispatch :
# def function(value):
#     if isinstance(value, int):
#         ...
#     elif isinstance(value, str):
#         ...
#
# 👉 example of dispatch by code :
def process(value):
    if isinstance(value, int):
        return value * 2
    if isinstance(value, str):
        return value.upper()
    return value

print(process(10))
print(process("python"))
#
# 👉 type/use of overloading and dispatch :
# Is topic me traditional overloading, Python name replacement, default argument dispatch,
# *args dispatch, **kwargs dispatch, type-based dispatch, singledispatch,
# singledispatchmethod, dictionary dispatch, match-case dispatch, operator overloading,
# method overriding, and common mistakes cover honge.


# 1.👉⭐ traditional function overloading :
# Traditional overloading me same name ke multiple functions different signatures ke sath hote hain.
# Python normal function definitions me ye directly support nahi karta.
# example idea commented :
# def add(a: int, b: int): ...
# def add(a: str, b: str): ...


# 2.👉⭐ same name function replacement :
# Python me same naam se function dobara define karne par old definition replace hoti hai.
# example :
def show(value):
    return "First"

def show(value):
    return "Second"

print(show(10))                             # Second


# 3.👉⭐ overloading using default arguments :
# Default arguments se optional behavior bana sakte hain.
# example :
def greet(name, message="Hello"):
    return message + " " + name

print(greet("Alice"))
print(greet("Bob", "Welcome"))


# 4.👉⭐ overloading using None default :
# None default se missing value detect kar sakte hain.
# example :
def area(length, width=None):
    if width is None:
        return length * length
    return length * width

print(area(5))
print(area(5, 3))


# 5.👉⭐ overloading using *args :
# *args number of arguments ke basis par behavior change kar sakta hai.
# example :
def total(*args):
    if len(args) == 2:
        return args[0] + args[1]
    if len(args) == 3:
        return args[0] + args[1] + args[2]
    return sum(args)

print(total(10, 20))
print(total(10, 20, 30))


# 6.👉⭐ overloading using **kwargs :
# **kwargs named options ke basis par behavior change kar sakta hai.
# example :
def create_user(**kwargs):
    if "role" not in kwargs:
        kwargs["role"] = "Student"
    return kwargs

print(create_user(name="Alice"))
print(create_user(name="Bob", role="Admin"))


# 7.👉⭐ type-based dispatch :
# Input type ke basis par logic choose karna type-based dispatch hai.
# example :
def format_value(value):
    if isinstance(value, int):
        return str(value)
    if isinstance(value, list):
        return ", ".join(value)
    return value

print(format_value(10))
print(format_value(["A", "B"]))


# 8.👉⭐ isinstance dispatch :
# isinstance() se object ka type check kar sakte hain.
# example :
def describe(value):
    if isinstance(value, str):
        return "string"
    if isinstance(value, int):
        return "integer"
    return "other"

print(describe("x"))
print(describe(10))


# 9.👉⭐ match-case dispatch :
# Python 3.10+ me match-case pattern matching ke liye use hota hai.
# example :
def command_action(command):
    match command:
        case "start":
            return "Starting"
        case "stop":
            return "Stopping"
        case _:
            return "Unknown"

print(command_action("start"))


# 10.👉⭐ dictionary dispatch :
# Dictionary me keys actions aur values functions store kar sakte hain.
# example :
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

operations = {"add": add, "subtract": subtract}
print(operations["add"](10, 5))


# 11.👉⭐ dispatch with lambda dictionary :
# Short operations ke liye dictionary me lambda store kar sakte hain.
# example :
ops = {
    "multiply": lambda a, b: a * b,
    "divide": lambda a, b: a / b,
}
print(ops["multiply"](5, 4))


# 12.👉⭐ dispatch with functions as values :
# Functions first-class objects hote hain, isliye dispatch table me store ho sakte hain.
# example :
def handle_text(value):
    return value.upper()

def handle_number(value):
    return value * 2

handlers = {str: handle_text, int: handle_number}
print(handlers[type("python")]("python"))
print(handlers[type(10)](10))


# 13.👉⭐ functools.singledispatch :
# singledispatch type ke basis par function implementation choose karta hai.
# example :
from functools import singledispatch

@singledispatch
def show_type(value):
    return "default"

@show_type.register
def _(value: int):
    return "integer"

@show_type.register
def _(value: str):
    return "string"

print(show_type(10))
print(show_type("hello"))
print(show_type(3.5))


# 14.👉⭐ singledispatch default implementation :
# @singledispatch wali original function default behavior hoti hai.
# example :
print(show_type([1, 2, 3]))


# 15.👉⭐ singledispatch register :
# .register se specific type ke liye implementation register hoti hai.
# example upar int aur str register kiye gaye.


# 16.👉⭐ singledispatch with explicit type :
# Type explicitly pass karke bhi register kar sakte hain.
# example :
@show_type.register(float)
def _(value):
    return "float"

print(show_type(2.5))


# 17.👉⭐ singledispatch limitation :
# singledispatch sirf first argument ke type par dispatch karta hai.
# Multiple arguments ke type par automatic dispatch nahi hota.
# example :
print(show_type(True))                      # bool int ka subclass hai


# 18.👉⭐ singledispatchmethod :
# Class methods/instance methods ke liye singledispatchmethod use hota hai.
# example :
from functools import singledispatchmethod

class Formatter:
    @singledispatchmethod
    def format(self, value):
        return "default"

    @format.register
    def _(self, value: int):
        return str(value)

    @format.register
    def _(self, value: str):
        return value.upper()

formatter = Formatter()
print(formatter.format(10))
print(formatter.format("python"))


# 19.👉⭐ manual dispatch by argument count :
# len(args) ke basis par behavior choose kar sakte hain.
# example :
def join_values(*args):
    if len(args) == 1:
        return str(args[0])
    return " ".join(str(arg) for arg in args)

print(join_values("Hello"))
print(join_values("Hello", "Python"))


# 20.👉⭐ manual dispatch by keyword :
# Keyword option ke basis par behavior choose kar sakte hain.
# example :
def convert(value, *, mode="str"):
    if mode == "str":
        return str(value)
    if mode == "int":
        return int(value)
    return value

print(convert("10", mode="int"))


# 21.👉⭐ operator overloading :
# Operator overloading special methods se hoti hai jaise __add__, __len__, __str__.
# example :
class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return Number(self.value + other.value)

result = Number(10) + Number(20)
print(result.value)


# 22.👉⭐ method overriding vs overloading :
# Overriding me child class parent method ko replace karta hai.
# Overloading me same name different signatures ka idea hota hai.
# example :
class Parent:
    def greet(self):
        return "Parent"

class Child(Parent):
    def greet(self):
        return "Child"

print(Child().greet())


# 23.👉⭐ dispatch with class strategy :
# Strategy classes alag behavior provide kar sakti hain.
# example :
class Add:
    def __call__(self, a, b):
        return a + b

class Multiply:
    def __call__(self, a, b):
        return a * b

def calculate(a, b, strategy):
    return strategy(a, b)

print(calculate(10, 20, Add()))
print(calculate(10, 20, Multiply()))


# 24.👉⭐ dispatch with protocols idea :
# Different objects same method provide karein to polymorphism milta hai.
# example :
class Dog:
    def speak(self):
        return "Bark"

class Cat:
    def speak(self):
        return "Meow"

def make_sound(animal):
    return animal.speak()

print(make_sound(Dog()))
print(make_sound(Cat()))


# 25.👉⭐ common mistake: redefining function for overload :
# Same name se function redefine karne par old function lost ho jata hai.
# example already show() me dikhaya gaya.


# 26.👉⭐ common mistake: too much isinstance :
# Bahut zyada isinstance checks code ko complex bana sakte hain.
# Dispatch table ya polymorphism better ho sakta hai.
# example :
def clean_dispatch(value):
    return handlers.get(type(value), lambda x: x)(value)

print(clean_dispatch("hello"))


# 27.👉⭐ common mistake: no default dispatch :
# Dispatch table me unknown key handle karna zaroori hota hai.
# example :
def default_handler(value):
    return value

print(handlers.get(float, default_handler)(2.5))


# 28.👉⭐ when to use dispatch :
# Jab input type/action/command ke basis par different behavior choose karna ho.
# example :
print(command_action("stop"))


# 29.👉⭐ when not to use dispatch :
# Simple if-else enough ho to complex dispatch avoid karo.
# example :
def pass_fail(marks):
    return "Pass" if marks >= 33 else "Fail"

print(pass_fail(80))


# 30.👉⭐ dispatch best practice :
# Behavior clear rakho, default case handle karo, aur dispatch table ko readable banao.
# example :
def unknown():
    return "Unknown"

actions = {"start": lambda: "Start"}
print(actions.get("missing", unknown)())


# 🔥 important notes :
# 1. Python traditional function overloading directly support nahi karta.
# 2. Same function name dobara define karne par old definition replace hoti hai.
# 3. Default arguments overloading-like behavior de sakte hain.
# 4. *args argument count based dispatch ke liye useful hai.
# 5. **kwargs named options based dispatch ke liye useful hai.
# 6. isinstance type-based dispatch ke liye use ho sakta hai.
# 7. Dictionary dispatch command/action mapping ke liye clean hota hai.
# 8. functools.singledispatch first argument type ke basis par dispatch karta hai.
# 9. singledispatchmethod methods ke liye use hota hai.
# 10. Operator overloading magic methods se hoti hai.
# 11. Method overriding overloading se different concept hai.
# 12. Unknown/default dispatch case handle karna chahiye.
# 13. Too much isinstance code ko complex bana sakta hai.
# 14. Polymorphism/strategy pattern dispatch ka clean alternative ho sakta hai.
# 15. Simple condition ke liye simple if-else enough hota hai.


# 👉 all topic names only :
# traditional function overloading
# same name function replacement
# overloading using default arguments
# overloading using None default
# overloading using *args
# overloading using **kwargs
# type-based dispatch
# isinstance dispatch
# match-case dispatch
# dictionary dispatch
# dispatch with lambda dictionary
# dispatch with functions as values
# functools.singledispatch
# singledispatch default implementation
# singledispatch register
# singledispatch with explicit type
# singledispatch limitation
# singledispatchmethod
# manual dispatch by argument count
# manual dispatch by keyword
# operator overloading
# method overriding vs overloading
# dispatch with class strategy
# dispatch with protocols idea
# common mistake: redefining function for overload
# common mistake: too much isinstance
# common mistake: no default dispatch
# when to use dispatch
# when not to use dispatch
# dispatch best practice
'''
