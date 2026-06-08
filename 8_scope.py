'''# 👉 scope in python functions :
# In this topic we will learn scope deeply, same notes structure as function call topic.
# Scope ka matlab hota hai kisi variable/function/name ko code ke kis part me access kiya ja sakta hai.
# Python me variable ka scope decide karta hai ki variable kaha available hai aur kaha available nahi hai.
# Function ke andar banaya gaya variable normally function ke bahar access nahi hota.
# Function ke bahar banaya gaya variable global scope me hota hai.
#
# 👉 syntax/example idea of scope :
# def function_name():
#     local_variable = value
#
# global_variable = value
#
# 👉 example of scope by code :
message = "Global message"

def show_message():
    local_message = "Local message"
    print(local_message)                    # local variable function ke andar accessible hai
    print(message)                          # global variable function ke andar read ho sakta hai

show_message()
# print(local_message)                      # wrong, local_message function ke bahar accessible nahi hai
#
# 👉 type/use of scope :
# Scope ko alag-alag situations me samjha jata hai:
# local scope, global scope, enclosing scope, built-in scope, LEGB rule,
# function parameter scope, nested function scope, global keyword, nonlocal keyword,
# variable shadowing, UnboundLocalError, mutable object scope, class scope,
# loop/comprehension scope, lambda scope, closure scope, generator/async scope,
# module scope, globals(), locals(), dir(), vars(), aur common mistakes.


# 1.👉⭐ scope :
# Scope ka matlab hai variable/name kis area me available hai.
# Agar variable current scope me available hai to use access kar sakte hain.
# Agar variable current scope me nahi hai to Python outer scopes me search karta hai.
# example :
def scope_example():
    name = "Alice"
    print(name)

scope_example()


# 2.👉⭐ local scope :
# Function ke andar banaya gaya variable local scope me hota hai.
# Local variable sirf us function ke andar accessible hota hai.
# example :
def greet():
    message = "Hello"                       # local variable
    print(message)

greet()
# print(message)                            # wrong, message local variable hai


# 3.👉⭐ local variable :
# Local variable function ke andar create hota hai.
# Function call khatam hone ke baad local variable normally destroy ho jata hai.
# example :
def add():
    total = 10 + 20                         # total local variable hai
    print(total)

add()


# 4.👉⭐ parameter scope :
# Function parameters bhi local variables ki tarah behave karte hain.
# Parameter sirf function ke andar accessible hota hai.
# example :
def show_name(name):
    print(name)                             # name parameter local scope me hai

show_name("Alice")
# print(name)                               # wrong, name function ke bahar available nahi hai


# 5.👉⭐ global scope :
# Function ke bahar banaya gaya variable global scope me hota hai.
# Global variable same module/file me kahi bhi read kiya ja sakta hai.
# example :
course = "Python"                           # global variable

def show_course():
    print(course)                           # global variable read

show_course()
print(course)


# 6.👉⭐ global variable :
# Global variable top-level par define hota hai.
# Iska scope poori file/module me hota hai.
# example :
app_name = "Learning App"

def print_app_name():
    print(app_name)

print_app_name()


# 7.👉⭐ reading global variable inside function :
# Function ke andar global variable ko read karna allowed hai.
# Agar function ke andar same naam ka local variable assign nahi ho raha,
# to Python global variable ko read kar leta hai.
# example :
language = "Python"

def show_language():
    print(language)

show_language()


# 8.👉⭐ modifying global variable without global keyword mistake :
# Function ke andar global variable ko directly assign karne par Python us naam ko local maan leta hai.
# Isse original global variable modify nahi hota.
# example :
count = 0

def wrong_update():
    count = 10                              # ye local count hai, global count nahi
    print("Inside:", count)

wrong_update()
print("Outside:", count)                    # global count still 0


# 9.👉⭐ global keyword :
# global keyword function ke andar batata hai ki ye variable global scope wala variable hai.
# Iske baad assignment global variable ko modify karega.
# example :
score = 0

def update_score():
    global score
    score = score + 10

update_score()
print(score)                                # this will print 10


# 10.👉⭐ global keyword syntax :
# syntax :
# global variable_name
# global statement function ke andar assignment se pehle likhna chahiye.
# example :
number = 5

def change_number():
    global number
    number = 20

change_number()
print(number)                               # this will print 20


# 11.👉⭐ global keyword with multiple variables :
# Ek global statement me multiple global variables declare kar sakte hain.
# example :
x = 1
y = 2

def change_values():
    global x, y
    x = 10
    y = 20

change_values()
print(x, y)


# 12.👉⭐ avoid too much global keyword :
# Global variables ko bahut zyada modify karna code ko confusing bana sakta hai.
# Better approach: function value return kare aur caller variable update kare.
# example :
def increase(value):
    return value + 1

counter = 0
counter = increase(counter)
print(counter)


# 13.👉⭐ UnboundLocalError :
# Agar function ke andar kisi variable ko assign bhi karte hain aur assignment se pehle read bhi karte hain,
# to Python us variable ko local maan leta hai aur UnboundLocalError aa sakta hai.
# wrong example commented :
# total = 100
#
# def show_total():
#     print(total)                           # wrong, Python total ko local samjhega
#     total = 200
#
# show_total()


# 14.👉⭐ fixing UnboundLocalError with global :
# Agar intention global variable modify karna hai to global keyword use karo.
# example :
total = 100

def show_total_fixed():
    global total
    print(total)
    total = 200

show_total_fixed()
print(total)


# 15.👉⭐ local variable shadows global variable :
# Agar local variable ka naam global variable jaisa hai,
# to function ke andar local variable global variable ko shadow karta hai.
# example :
name = "Global Alice"

def show_shadow():
    name = "Local Bob"
    print(name)                             # local name print hoga

show_shadow()
print(name)                                 # global name print hoga


# 16.👉⭐ variable shadowing :
# Shadowing ka matlab same naam ka inner scope variable outer scope variable ko temporarily hide kar deta hai.
# Ye allowed hai, lekin confusing ho sakta hai.
# example :
message = "outside"

def shadow_example():
    message = "inside"
    print(message)

shadow_example()
print(message)


# 17.👉⭐ enclosing scope :
# Nested function me outer function ka scope enclosing scope hota hai.
# Inner function outer function ke variables ko read kar sakta hai.
# example :
def outer():
    text = "Outer text"

    def inner():
        print(text)                         # enclosing scope se text read

    inner()

outer()


# 18.👉⭐ nested function scope :
# Inner function ke andar banaya variable inner function ka local variable hota hai.
# Outer function us variable ko directly access nahi kar sakta.
# example :
def outer_function():
    def inner_function():
        inner_value = "Inside inner"
        print(inner_value)

    inner_function()
    # print(inner_value)                    # wrong, inner_value inner local hai

outer_function()


# 19.👉⭐ nonlocal keyword :
# nonlocal keyword inner function me use hota hai.
# Ye batata hai ki variable nearest enclosing function scope ka hai, local nahi.
# example :
def make_counter():
    count = 0

    def counter():
        nonlocal count
        count = count + 1
        return count

    return counter

counter1 = make_counter()
print(counter1())
print(counter1())


# 20.👉⭐ nonlocal keyword syntax :
# syntax :
# nonlocal variable_name
# nonlocal variable global scope ke liye use nahi hota, sirf enclosing function scope ke liye hota hai.
# example :
def outer_nonlocal():
    value = 10

    def inner_nonlocal():
        nonlocal value
        value = 20

    inner_nonlocal()
    print(value)

outer_nonlocal()


# 21.👉⭐ nonlocal vs global :
# global module-level variable ko refer karta hai.
# nonlocal enclosing function ke variable ko refer karta hai.
# example :
level = "global"

def outer_level():
    level = "enclosing"

    def inner_level():
        nonlocal level
        level = "changed enclosing"

    inner_level()
    print(level)

outer_level()
print(level)


# 22.👉⭐ nonlocal without enclosing variable mistake :
# nonlocal tabhi use hota hai jab variable enclosing function scope me exist karta ho.
# Agar enclosing scope me variable nahi hai to SyntaxError aata hai.
# wrong example commented :
# def outer():
#     def inner():
#         nonlocal value                     # wrong, value enclosing scope me nahi hai
#         value = 10


# 23.👉⭐ LEGB rule :
# Python variable ko search karne ke liye LEGB rule follow karta hai.
# L = Local
# E = Enclosing
# G = Global
# B = Built-in
# example :
word = "global word"

def outer_legb():
    word = "enclosing word"

    def inner_legb():
        word = "local word"
        print(word)                         # Local first

    inner_legb()

outer_legb()


# 24.👉⭐ local in LEGB :
# Python sabse pehle local scope me variable search karta hai.
# example :
value = "global"

def show_local():
    value = "local"
    print(value)

show_local()


# 25.👉⭐ enclosing in LEGB :
# Local me variable nahi milta to Python enclosing scope me search karta hai.
# example :
def outer_search():
    value = "enclosing"

    def inner_search():
        print(value)                        # enclosing se value milegi

    inner_search()

outer_search()


# 26.👉⭐ global in LEGB :
# Local aur enclosing me variable nahi milta to Python global scope me search karta hai.
# example :
value_for_global = "global value"

def search_global():
    print(value_for_global)

search_global()


# 27.👉⭐ built-in scope :
# Built-in scope me Python ke built-in names hote hain jaise print, len, sum, max.
# Agar name local/enclosing/global me nahi milta, Python built-in scope me search karta hai.
# example :
numbers = [1, 2, 3]
print(len(numbers))                         # len built-in scope se aata hai


# 28.👉⭐ built-in name shadowing mistake :
# Built-in function ke naam ko variable name banana avoid karo.
# Agar len naam ka variable bana diya to built-in len shadow ho sakta hai.
# example commented :
# len = 10
# print(len([1, 2, 3]))                     # wrong, len ab integer hai function nahi


# 29.👉⭐ function scope vs block scope :
# Python me if/for/while blocks normally new local scope create nahi karte.
# Function scope create karta hai.
# example :
if True:
    block_value = "Created inside if"

print(block_value)                          # if block ke bahar accessible hai


# 30.👉⭐ loop variable scope :
# for loop ka variable loop ke baad bhi same scope me accessible hota hai.
# example :
for item in [1, 2, 3]:
    last_item = item

print(item)                                 # loop variable accessible hai
print(last_item)


# 31.👉⭐ function creates new scope :
# Function ke andar variables separate local scope me hote hain.
# example :
number_inside = 100

def new_scope():
    number_inside = 200
    print(number_inside)

new_scope()
print(number_inside)


# 32.👉⭐ if block does not create function-like scope :
# if block me banaya variable surrounding scope me available hota hai.
# example :
condition = True
if condition:
    result = "Pass"

print(result)


# 33.👉⭐ for block does not create function-like scope :
# for block bhi separate function-like scope create nahi karta.
# example :
for n in range(3):
    square = n * n

print(square)


# 34.👉⭐ while block does not create function-like scope :
# while block me banaya variable surrounding scope me available hota hai.
# example :
i = 0
while i < 1:
    while_value = "Created in while"
    i = i + 1

print(while_value)


# 35.👉⭐ comprehension scope :
# List comprehension apna inner scope create karti hai.
# Comprehension ka loop variable bahar leak nahi hota.
# example :
squares = [num * num for num in range(3)]
print(squares)
# print(num)                                # wrong, num comprehension ke bahar available nahi


# 36.👉⭐ generator expression scope :
# Generator expression ka loop variable bhi bahar available nahi hota.
# example :
gen = (num * num for num in range(3))
print(list(gen))
# print(num)                                # wrong


# 37.👉⭐ lambda scope :
# Lambda function bhi normal function ki tarah local scope create karta hai.
# example :
square = lambda number: number * number
print(square(5))
# print(number)                             # wrong, number lambda ka local parameter hai


# 38.👉⭐ lambda and outer variable :
# Lambda outer/global variable ko read kar sakta hai.
# example :
factor = 10
multiply = lambda number: number * factor
print(multiply(5))


# 39.👉⭐ closure scope :
# Closure inner function ko outer function ke variables remember karne deta hai.
# Ye enclosing scope ka practical use hai.
# example :
def multiplier(factor):
    def multiply(number):
        return number * factor
    return multiply

double = multiplier(2)
print(double(5))


# 40.👉⭐ closure remembers enclosing variable :
# Outer function finish hone ke baad bhi closure variable remember karta hai.
# example :
def make_greeter(greeting):
    def greet(name):
        return greeting + ", " + name
    return greet

hello = make_greeter("Hello")
print(hello("Alice"))


# 41.👉⭐ modifying enclosing variable without nonlocal mistake :
# Inner function enclosing variable ko read kar sakta hai.
# Lekin modify karne ke liye nonlocal chahiye.
# wrong example commented :
# def outer():
#     count = 0
#     def inner():
#         count = count + 1                 # wrong, nonlocal missing
#         return count


# 42.👉⭐ modifying enclosing variable with nonlocal :
# nonlocal use karke inner function enclosing variable modify kar sakta hai.
# example :
def outer_counter():
    count = 0

    def inner_counter():
        nonlocal count
        count = count + 1
        return count

    return inner_counter

counter2 = outer_counter()
print(counter2())
print(counter2())


# 43.👉⭐ mutable object in outer scope :
# Agar outer/global variable mutable object hai, to function uske contents change kar sakta hai.
# List append karne ke liye global keyword zaroori nahi hota, kyunki variable reassign nahi ho raha.
# example :
items = []

def add_item():
    items.append("Python")

add_item()
print(items)


# 44.👉⭐ reassigning mutable global needs global :
# Agar global list ko new list assign karni hai, to global keyword chahiye.
# example :
subjects = ["Math"]

def reset_subjects():
    global subjects
    subjects = ["Python"]

reset_subjects()
print(subjects)


# 45.👉⭐ mutating parameter object :
# Function parameter local hota hai, lekin agar value mutable object hai,
# to function us object ke andar change kar sakta hai.
# example :
def add_subject(subject_list):
    subject_list.append("Python")

my_subjects = ["Math"]
add_subject(my_subjects)
print(my_subjects)


# 46.👉⭐ rebinding parameter does not change outside variable :
# Parameter ko new object assign karne se outside variable change nahi hota.
# example :
def change_list(items):
    items = ["New list"]                    # local parameter rebind
    print(items)

my_list = ["Old list"]
change_list(my_list)
print(my_list)


# 47.👉⭐ immutable object scope :
# int, float, string immutable hote hain.
# Function ke andar unhe modify karne par new local value banti hai.
# example :
def increase_number(number):
    number = number + 1
    print("Inside:", number)

x = 5
increase_number(x)
print("Outside:", x)


# 48.👉⭐ returning value instead of changing outer scope :
# Clean approach: function calculation kare aur value return kare.
# Caller returned value ko store kare.
# example :
def increase(value):
    return value + 1

age = 20
age = increase(age)
print(age)


# 49.👉⭐ module scope :
# Python file/module ke top-level par jo names define hote hain,
# wo module scope/global scope me hote hain.
# example :
module_variable = "This is module scope"

def show_module_variable():
    print(module_variable)

show_module_variable()


# 50.👉⭐ imported names scope :
# import kiye gaye modules/names bhi current module ke global scope me store hote hain.
# example :
import math

def show_square_root():
    print(math.sqrt(25))

show_square_root()


# 51.👉⭐ built-in functions scope :
# print(), len(), sum(), max(), min() built-in scope me available hote hain.
# example :
def show_builtin_example():
    numbers = [10, 20, 30]
    print(sum(numbers))

show_builtin_example()


# 52.👉⭐ globals function :
# globals() current global namespace ki dictionary return karta hai.
# Isme global variables ke names aur values hote hain.
# example :
global_name = "Alice"
print(globals()["global_name"])


# 53.👉⭐ locals function :
# locals() current local namespace ki dictionary return karta hai.
# Function ke andar locals() local variables dikha sakta hai.
# example :
def show_locals():
    local_name = "Bob"
    print(locals())

show_locals()


# 54.👉⭐ globals vs locals :
# Function ke bahar globals() aur locals() often similar dikhenge.
# Function ke andar locals() local variables dikhata hai, globals() global variables.
# example :
city = "Delhi"

def show_namespaces():
    country = "India"
    print("city in globals:", "city" in globals())
    print("country in locals:", "country" in locals())

show_namespaces()


# 55.👉⭐ modifying globals dictionary :
# globals() dictionary ko modify karke global variable set kiya ja sakta hai.
# Ye advanced hai aur normal code me avoid karna chahiye.
# example :
globals()["new_global_value"] = 123
print(new_global_value)


# 56.👉⭐ modifying locals dictionary warning :
# Function ke andar locals() dictionary modify karna reliable way nahi hota local variables change karne ka.
# Isko normal coding me avoid karo.
# example :
def locals_warning():
    value = 10
    local_data = locals()
    local_data["value"] = 20
    print(value)                            # value usually 10 hi rahega

locals_warning()


# 57.👉⭐ dir function and scope :
# dir() current scope me available names ki list dikha sakta hai.
# example :
def show_dir():
    local_value = 10
    print("local_value" in dir())

show_dir()


# 58.👉⭐ vars function :
# vars() object ya current namespace ki dictionary return kar sakta hai.
# Without argument, vars() locals() jaisa behave karta hai.
# example :
def show_vars():
    name = "Alice"
    print(vars())

show_vars()


# 59.👉⭐ del and scope :
# del kisi name binding ko current scope se remove kar sakta hai.
# example :
def delete_local():
    value = 10
    print(value)
    del value
    # print(value)                          # wrong, value delete ho chuka hai

delete_local()


# 60.👉⭐ deleting global variable :
# Function ke andar global variable delete karna ho to global keyword chahiye.
# Isko normal code me carefully use karna chahiye.
# example :
temp_value = "temporary"

def delete_global():
    global temp_value
    del temp_value

delete_global()
# print(temp_value)                         # wrong, temp_value delete ho chuka hai


# 61.👉⭐ class scope :
# Class body ka apna namespace hota hai.
# Class ke andar defined variables class attributes ban sakte hain.
# example :
class Student:
    school = "ABC School"                   # class scope/class attribute

print(Student.school)


# 62.👉⭐ method local scope :
# Method ke andar variables local scope me hote hain.
# self object ko refer karta hai.
# example :
class Person:
    def show(self):
        message = "Hello from method"
        print(message)

person1 = Person()
person1.show()


# 63.👉⭐ self and instance scope :
# self.attribute object/instance ke data ko store karta hai.
# self ke through value method ke bahar bhi object par available hoti hai.
# example :
class User:
    def __init__(self, name):
        self.name = name

user1 = User("Alice")
print(user1.name)


# 64.👉⭐ class attribute vs local variable :
# Class attribute class/object ke through access hota hai.
# Method ke andar same naam ka local variable class attribute ko change nahi karta.
# example :
class Demo:
    value = 10

    def show(self):
        value = 20                          # local variable
        print(value)

demo1 = Demo()
demo1.show()
print(Demo.value)


# 65.👉⭐ modifying class attribute :
# Class attribute ko class name ya self ke through change kar sakte hain.
# Lekin self.value = new_value often instance attribute create karta hai.
# example :
class Counter:
    count = 0

    @classmethod
    def increase(cls):
        cls.count = cls.count + 1

Counter.increase()
print(Counter.count)


# 66.👉⭐ exception variable scope :
# except block me jo exception variable hota hai, Python block ke baad usko clean kar sakta hai.
# Isliye exception variable ko block ke bahar depend karna avoid karo.
# example :
try:
    int("abc")
except ValueError as error:
    print(error)


# 67.👉⭐ try block does not create new scope :
# try/except/finally blocks function-like new scope create nahi karte.
# example :
try:
    try_value = "Created in try"
except Exception:
    pass

print(try_value)


# 68.👉⭐ with block does not create new scope :
# with block bhi function-like new scope create nahi karta.
# example :
class SimpleContext:
    def __enter__(self):
        return "context value"

    def __exit__(self, exc_type, exc_value, traceback):
        pass

with SimpleContext() as context_value:
    print(context_value)

print(context_value)


# 69.👉⭐ match block scope :
# match/case block bhi function-like new scope create nahi karta.
# Python version ke according match Python 3.10+ me available hai.
# example :
status = "success"
match status:
    case "success":
        match_message = "Done"
    case _:
        match_message = "Unknown"

print(match_message)


# 70.👉⭐ default argument and scope :
# Default argument values function define hote time outer/global value se set ho sakti hain.
# Baad me outer variable change karne se existing default value change nahi hoti.
# example :
default_course = "Python"

def show_default_course(course=default_course):
    print(course)

default_course = "Java"
show_default_course()                       # old default Python


# 71.👉⭐ annotation scope :
# Type hints/annotations function signature me names use kar sakte hain.
# Modern Python me annotations ka behavior version/settings ke hisab se differ kar sakta hai.
# Basic level par type hints readability ke liye hote hain.
# example :
def add_numbers(a: int, b: int) -> int:
    return a + b

print(add_numbers(10, 20))


# 72.👉⭐ scope in decorator :
# Decorator me wrapper function outer function ke func variable ko closure ke through remember karta hai.
# example :
def decorator(func):
    def wrapper(*args, **kwargs):
        print("Before")
        return func(*args, **kwargs)
    return wrapper

@decorator
def say_hello(name):
    return "Hello " + name

print(say_hello("Alice"))


# 73.👉⭐ scope in generator function :
# Generator function apne local variables ko yield ke beech remember rakhta hai.
# example :
def count_up_to(limit):
    count = 1
    while count <= limit:
        yield count
        count = count + 1

for value in count_up_to(3):
    print(value)


# 74.👉⭐ scope in async function :
# Async function bhi normal function ki tarah local scope create karta hai.
# Await ke baad bhi local variables function ke execution state me rehte hain.
# example :
import asyncio

async def async_scope_example():
    message = "Async local"
    await asyncio.sleep(0)
    print(message)

asyncio.run(async_scope_example())


# 75.👉⭐ scope in recursive function :
# Recursive function ki har call ka apna separate local scope hota hai.
# Isliye har recursive call me parameter value alag hoti hai.
# example :
def factorial(number):
    if number == 0:
        return 1
    return number * factorial(number - 1)

print(factorial(5))


# 76.👉⭐ each function call has separate local scope :
# Same function ko multiple times call karne par har call ka local scope separate hota hai.
# example :
def show_call(value):
    local_value = value
    print(local_value)

show_call(10)
show_call(20)


# 77.👉⭐ recursion local scope example :
# Recursive calls stack me alag-alag local variables maintain karti hain.
# example :
def countdown(number):
    print("Current:", number)
    if number == 0:
        return
    countdown(number - 1)

countdown(3)


# 78.👉⭐ scope and namespace :
# Namespace ek mapping hoti hai name se object tak.
# Scope decide karta hai ki kaunsa namespace kab accessible hai.
# example :
def namespace_example():
    name = "Alice"
    print(locals())                         # local namespace

namespace_example()


# 79.👉⭐ name resolution :
# Name resolution ka matlab Python ka kisi name ka actual object find karna.
# Python LEGB order me name search karta hai.
# example :
title = "Global title"

def resolve_name():
    print(title)

resolve_name()


# 80.👉⭐ NameError :
# Agar Python ko kisi scope me name nahi milta, to NameError aata hai.
# example commented :
# print(unknown_variable)                   # wrong, NameError


# 81.👉⭐ scope and import inside function :
# Agar import function ke andar karte hain, to imported name function local scope me hota hai.
# example :
def local_import():
    import random
    print(random.randint(1, 3))

local_import()
# print(random)                             # wrong, random local import hai


# 82.👉⭐ scope and import at top level :
# Top-level import global/module scope me hota hai.
# example :
import datetime

def show_today():
    print(datetime.date.today())

show_today()


# 83.👉⭐ common mistake: same variable name everywhere :
# Har jagah same variable name use karna confusion create kar sakta hai.
# Meaningful names scope confusion kam karte hain.
# example :
student_name = "Alice"

def print_student(student_name):
    print(student_name)

print_student("Bob")
print(student_name)


# 84.👉⭐ common mistake: relying on global state :
# Global state par depend karna function ko hard to test bana sakta hai.
# Better: value parameter me pass karo.
# example :
tax_rate = 0.18

def calculate_price(price, tax):
    return price + (price * tax)

print(calculate_price(100, tax_rate))


# 85.👉⭐ best practice: keep variables close to use :
# Variable ko us scope me define karo jaha uska use hai.
# Unnecessary global variables avoid karo.
# example :
def calculate_area(length, width):
    area = length * width
    return area

print(calculate_area(5, 3))


# 🔥 important notes :
# 1. Scope decide karta hai variable/name kaha accessible hai.
# 2. Function ke andar banaya variable local scope me hota hai.
# 3. Function ke bahar banaya variable global/module scope me hota hai.
# 4. Function parameters local variables ki tarah behave karte hain.
# 5. Function ke andar global variable read kar sakte hain.
# 6. Global variable modify karne ke liye global keyword chahiye.
# 7. Enclosing scope nested functions me outer function ka scope hota hai.
# 8. Enclosing variable modify karne ke liye nonlocal keyword chahiye.
# 9. Python name search ke liye LEGB rule follow karta hai: Local, Enclosing, Global, Built-in.
# 10. Local variable same naam ke global variable ko shadow kar sakta hai.
# 11. global module-level variable ke liye hota hai.
# 12. nonlocal nearest enclosing function scope ke variable ke liye hota hai.
# 13. if/for/while/try/with blocks function-like local scope create nahi karte.
# 14. Function, lambda, generator, async function local scope create karte hain.
# 15. List comprehension ka loop variable bahar leak nahi hota.
# 16. Mutable global object ke contents change karne ke liye global zaroori nahi hota.
# 17. Global object ko reassign karne ke liye global chahiye.
# 18. UnboundLocalError tab aa sakta hai jab variable ko local maana gaya ho aur assignment se pehle read kiya gaya ho.
# 19. Built-in names jaise len, sum, print ko variable name banana avoid karo.
# 20. globals() global namespace dictionary deta hai.
# 21. locals() current local namespace dictionary deta hai.
# 22. locals() modify karke local variables change karna reliable nahi hota.
# 23. Recursive function ki har call ka apna local scope hota hai.
# 24. Closure enclosing variables ko remember karta hai.
# 25. Clean code ke liye unnecessary global variables avoid karo.


# 👉 all topic names only :
# scope
# local scope
# local variable
# parameter scope
# global scope
# global variable
# reading global variable inside function
# modifying global variable without global keyword mistake
# global keyword
# global keyword syntax
# global keyword with multiple variables
# avoid too much global keyword
# UnboundLocalError
# fixing UnboundLocalError with global
# local variable shadows global variable
# variable shadowing
# enclosing scope
# nested function scope
# nonlocal keyword
# nonlocal keyword syntax
# nonlocal vs global
# nonlocal without enclosing variable mistake
# LEGB rule
# local in LEGB
# enclosing in LEGB
# global in LEGB
# built-in scope
# built-in name shadowing mistake
# function scope vs block scope
# loop variable scope
# function creates new scope
# if block does not create function-like scope
# for block does not create function-like scope
# while block does not create function-like scope
# comprehension scope
# generator expression scope
# lambda scope
# lambda and outer variable
# closure scope
# closure remembers enclosing variable
# modifying enclosing variable without nonlocal mistake
# modifying enclosing variable with nonlocal
# mutable object in outer scope
# reassigning mutable global needs global
# mutating parameter object
# rebinding parameter does not change outside variable
# immutable object scope
# returning value instead of changing outer scope
# module scope
# imported names scope
# built-in functions scope
# globals function
# locals function
# globals vs locals
# modifying globals dictionary
# modifying locals dictionary warning
# dir function and scope
# vars function
# del and scope
# deleting global variable
# class scope
# method local scope
# self and instance scope
# class attribute vs local variable
# modifying class attribute
# exception variable scope
# try block does not create new scope
# with block does not create new scope
# match block scope
# default argument and scope
# annotation scope
# scope in decorator
# scope in generator function
# scope in async function
# scope in recursive function
# each function call has separate local scope
# recursion local scope example
# scope and namespace
# name resolution
# NameError
# scope and import inside function
# scope and import at top level
# common mistake: same variable name everywhere
# common mistake: relying on global state
# best practice: keep variables close to use
'''
