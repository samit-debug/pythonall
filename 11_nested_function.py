'''# 👉 nested function in python :
# In this topic we will learn nested function deeply, same notes structure as function call topic.
# Nested function ka matlab hota hai ek function ke andar dusra function define karna.
# Bahar wale function ko outer function bolte hain.
# Andar wale function ko inner function ya nested function bolte hain.
# Inner function normally outer function ke bahar directly accessible nahi hota.
# Inner function outer function ke variables ko read kar sakta hai.
#
# 👉 syntax of nested function :
# def outer_function():
#     def inner_function():
#         statements
#     inner_function()
#
# 👉 example of nested function by code :
def outer_function():
    print("This is outer function")

    def inner_function():
        print("This is inner function")

    inner_function()

outer_function()
#
# 👉 type/use of nested function :
# Nested function ko alag-alag situations me use kiya ja sakta hai:
# helper function, private/internal function, outer variable access, returning inner function,
# closure creation, decorator wrapper, validation helper, recursion helper, factory function,
# callback creation, class method helper, async nested function, generator nested function,
# aur common mistakes jaise inner function ko bahar call karna, missing return, scope confusion.


# 1.👉⭐ nested function :
# Nested function wo function hai jo kisi dusre function ke andar define hota hai.
# example :
def outer():
    def inner():
        print("Inner function")

    inner()

outer()


# 2.👉⭐ outer function :
# Outer function wo function hai jiske andar nested/inner function define hota hai.
# example :
def outer_function():
    print("Outer started")

    def inner_function():
        print("Inner running")

    inner_function()

outer_function()


# 3.👉⭐ inner function :
# Inner function outer function ke andar defined function hota hai.
# Inner function outer function ke scope me available hota hai.
# example :
def show():
    def message():
        print("Hello from inner")

    message()

show()


# 4.👉⭐ syntax of nested function :
# syntax :
# def outer():
#     def inner():
#         code
#     inner()
# example :
def syntax_example():
    def helper():
        return "Result from helper"

    print(helper())

syntax_example()


# 5.👉⭐ calling inner function inside outer :
# Inner function ko usually outer function ke andar hi call kiya jata hai.
# example :
def greet_outer():
    def greet_inner():
        print("Hello")

    greet_inner()

greet_outer()


# 6.👉⭐ inner function not accessible outside :
# Inner function outer function ke bahar directly accessible nahi hota.
# example :
def create_inner():
    def inner():
        print("Inside")

    inner()

create_inner()
# inner()                                   # wrong, inner outer ke bahar defined nahi hai


# 7.👉⭐ nested function with return value :
# Inner function value return kar sakta hai.
# Outer function inner function ke return value ko use kar sakta hai.
# example :
def calculate():
    def add():
        return 10 + 20

    return add()

print(calculate())


# 8.👉⭐ outer function returning inner result :
# Outer function inner function ka result return kar sakta hai.
# example :
def outer_result():
    def inner_result():
        return "Inner result"

    return inner_result()

print(outer_result())


# 9.👉⭐ outer function returning inner function :
# Outer function inner function object ko return kar sakta hai.
# Isse inner function outer function ke bahar call ho sakta hai.
# example :
def get_greet_function():
    def greet(name):
        return "Hello " + name

    return greet

greet_function = get_greet_function()
print(greet_function("Alice"))


# 10.👉⭐ nested function as helper :
# Nested helper function tab useful hota hai jab helper sirf outer function ke liye needed ho.
# example :
def calculate_total(price, tax):
    def calculate_tax():
        return price * tax

    return price + calculate_tax()

print(calculate_total(100, 0.18))


# 11.👉⭐ nested function for validation :
# Validation logic ko nested helper function me rakh sakte hain.
# example :
def register_user(name, age):
    def is_valid_age():
        return age >= 18

    if is_valid_age():
        return name + " registered"
    return name + " is under age"

print(register_user("Alice", 20))


# 12.👉⭐ nested function for private logic :
# Inner function outer function ke bahar accessible nahi hota,
# isliye internal/private logic ke liye useful ho sakta hai.
# example :
def process_password(password):
    def hide_password():
        return "*" * len(password)

    return hide_password()

print(process_password("secret"))


# 13.👉⭐ inner function accesses outer variable :
# Inner function outer function ke variables ko read kar sakta hai.
# example :
def outer_name():
    name = "Alice"

    def inner_name():
        print(name)

    inner_name()

outer_name()


# 14.👉⭐ inner function parameter :
# Inner function apne parameters bhi le sakta hai.
# example :
def outer_multiplier(factor):
    def multiply(number):
        return number * factor

    return multiply(5)

print(outer_multiplier(3))


# 15.👉⭐ outer and inner parameters :
# Outer function aur inner function dono ke apne parameters ho sakte hain.
# example :
def outer_add(a):
    def inner_add(b):
        return a + b

    return inner_add(20)

print(outer_add(10))


# 16.👉⭐ variable scope in nested function :
# Inner function apna local scope create karta hai.
# Outer function ka scope enclosing scope hota hai.
# example :
def scope_demo():
    outer_value = "outer"

    def inner_demo():
        inner_value = "inner"
        print(outer_value)
        print(inner_value)

    inner_demo()

scope_demo()


# 17.👉⭐ local variable in inner function :
# Inner function ka local variable bahar accessible nahi hota.
# example :
def outer_scope():
    def inner_scope():
        value = 10
        print(value)

    inner_scope()
    # print(value)                          # wrong

outer_scope()


# 18.👉⭐ shadowing in nested function :
# Inner function me same naam ka variable outer variable ko shadow kar sakta hai.
# example :
def shadow_outer():
    name = "Outer"

    def shadow_inner():
        name = "Inner"
        print(name)

    shadow_inner()
    print(name)

shadow_outer()


# 19.👉⭐ modifying outer variable without nonlocal mistake :
# Inner function outer variable ko read kar sakta hai.
# Modify karne ke liye nonlocal chahiye.
# wrong example commented :
# def outer():
#     count = 0
#     def inner():
#         count = count + 1                 # wrong, nonlocal missing
#     inner()


# 20.👉⭐ modifying outer variable with nonlocal :
# nonlocal use karke inner function outer variable modify kar sakta hai.
# example :
def counter_outer():
    count = 0

    def counter_inner():
        nonlocal count
        count = count + 1
        return count

    print(counter_inner())
    print(counter_inner())

counter_outer()


# 21.👉⭐ nested function and global variable :
# Inner function global variable ko read kar sakta hai.
# example :
language = "Python"

def outer_language():
    def inner_language():
        print(language)

    inner_language()

outer_language()


# 22.👉⭐ nested function using global keyword :
# Agar inner function global variable modify kare to global keyword use kar sakte hain.
# example :
status = "old"

def outer_status():
    def inner_status():
        global status
        status = "new"

    inner_status()

outer_status()
print(status)


# 23.👉⭐ nested function and LEGB rule :
# Inner function variable search LEGB rule se karta hai:
# Local, Enclosing, Global, Built-in.
# example :
value = "global"

def outer_legb():
    value = "enclosing"

    def inner_legb():
        value = "local"
        print(value)

    inner_legb()

outer_legb()


# 24.👉⭐ nested function creates closure :
# Jab outer function inner function ko return karta hai aur inner outer variable use karta hai,
# to closure banta hai.
# example :
def make_greeter(greeting):
    def greet(name):
        return greeting + ", " + name

    return greet

hello = make_greeter("Hello")
print(hello("Alice"))


# 25.👉⭐ nested function without closure :
# Agar inner function outer variable use nahi karta, to closure concept apply nahi hota.
# example :
def get_function():
    def say_hi():
        return "Hi"

    return say_hi

hi = get_function()
print(hi())


# 26.👉⭐ nested function in decorator :
# Decorator me wrapper function usually nested function hota hai.
# example :
def decorator(func):
    def wrapper():
        print("Before")
        func()
        print("After")

    return wrapper

@decorator
def say_hello():
    print("Hello")

say_hello()


# 27.👉⭐ nested wrapper with *args and **kwargs :
# Decorator wrapper me *args and **kwargs use karna flexible hota hai.
# example :
def logger(func):
    def wrapper(*args, **kwargs):
        print("Function called")
        return func(*args, **kwargs)

    return wrapper

@logger
def add(a, b):
    return a + b

print(add(10, b=20))


# 28.👉⭐ nested function for recursion helper :
# Helper nested function recursion ke extra parameters hide kar sakta hai.
# example :
def binary_search(items, target):
    def helper(low, high):
        if low > high:
            return -1
        middle = (low + high) // 2
        if items[middle] == target:
            return middle
        if target < items[middle]:
            return helper(low, middle - 1)
        return helper(middle + 1, high)

    return helper(0, len(items) - 1)

print(binary_search([10, 20, 30], 20))


# 29.👉⭐ nested function for repeated code :
# Agar outer function ke andar same logic repeat ho raha hai,
# to inner helper function use kar sakte hain.
# example :
def format_user(first, last):
    def clean(text):
        return text.strip().title()

    return clean(first) + " " + clean(last)

print(format_user(" alice ", " sharma "))


# 30.👉⭐ nested function with default argument :
# Inner function ke parameters me default values ho sakti hain.
# example :
def outer_default():
    def greet(name, message="Hello"):
        return message + " " + name

    return greet("Alice")

print(outer_default())


# 31.👉⭐ nested function with *args :
# Inner function *args receive kar sakta hai.
# example :
def outer_sum():
    def inner_sum(*numbers):
        return sum(numbers)

    return inner_sum(10, 20, 30)

print(outer_sum())


# 32.👉⭐ nested function with **kwargs :
# Inner function **kwargs receive kar sakta hai.
# example :
def outer_profile():
    def inner_profile(**details):
        return details

    return inner_profile(name="Alice", age=20)

print(outer_profile())


# 33.👉⭐ nested function returning multiple values :
# Inner function multiple values return kar sakta hai.
# example :
def outer_student():
    def inner_student():
        return "Alice", 20, "Python"

    return inner_student()

print(outer_student())


# 34.👉⭐ nested function and lambda :
# Outer function ke andar lambda bhi define kar sakte hain.
# example :
def outer_lambda(factor):
    multiply = lambda number: number * factor
    return multiply(5)

print(outer_lambda(3))


# 35.👉⭐ returning lambda from nested context :
# Function lambda return karke closure create kar sakta hai.
# example :
def make_multiplier(factor):
    return lambda number: number * factor

double = make_multiplier(2)
print(double(5))


# 36.👉⭐ nested function as callback creator :
# Outer function configured callback return kar sakta hai.
# example :
def create_callback(prefix):
    def callback(message):
        print(prefix + ": " + message)

    return callback

log = create_callback("INFO")
log("Application started")


# 37.👉⭐ nested function in loop warning :
# Loop ke andar nested functions closures create kar sakte hain.
# Late binding issue aa sakta hai.
# example :
functions = []
for number in range(3):
    def show_number():
        return number
    functions.append(show_number)

print(functions[0]())                       # often last value


# 38.👉⭐ fixing nested function late binding :
# Default argument se current loop value capture kar sakte hain.
# example :
functions = []
for number in range(3):
    def show_number(number=number):
        return number
    functions.append(show_number)

print(functions[0]())
print(functions[1]())
print(functions[2]())


# 39.👉⭐ nested function and mutable object :
# Inner function outer mutable object ke contents change kar sakta hai.
# example :
def outer_list():
    items = []

    def add_item(item):
        items.append(item)

    add_item("Python")
    add_item("Java")
    return items

print(outer_list())


# 40.👉⭐ nested function factory :
# Factory function customized function create karke return karta hai.
# example :
def make_discount(discount):
    def apply(price):
        return price - discount

    return apply

discount_10 = make_discount(10)
print(discount_10(100))


# 41.👉⭐ nested function for configuration :
# Outer function configuration receive karta hai aur inner function configured behavior use karta hai.
# example :
def make_formatter(prefix, suffix):
    def formatter(text):
        return prefix + text + suffix

    return formatter

bracket = make_formatter("[", "]")
print(bracket("Python"))


# 42.👉⭐ nested generator function :
# Outer function ke andar generator function define kar sakte hain.
# example :
def outer_generator(limit):
    def generate():
        for number in range(1, limit + 1):
            yield number

    return generate()

for value in outer_generator(3):
    print(value)


# 43.👉⭐ nested async function :
# Async function ke andar nested async function define ho sakta hai.
# example :
import asyncio

async def outer_async():
    async def inner_async():
        return "Async inner result"

    result = await inner_async()
    print(result)

asyncio.run(outer_async())


# 44.👉⭐ nested function in method :
# Class method/instance method ke andar helper nested function define kar sakte hain.
# example :
class Calculator:
    def average(self, *numbers):
        def total():
            return sum(numbers)

        return total() / len(numbers)

calc = Calculator()
print(calc.average(10, 20, 30))


# 45.👉⭐ nested function and self :
# Nested function method ke self ko access kar sakta hai.
# example :
class Person:
    def __init__(self, name):
        self.name = name

    def greet(self):
        def message():
            return "Hello " + self.name

        return message()

person = Person("Alice")
print(person.greet())


# 46.👉⭐ nested function with try except :
# Error handling helper nested function ke andar ho sakti hai.
# example :
def safe_convert(value):
    def convert():
        try:
            return int(value)
        except ValueError:
            return None

    return convert()

print(safe_convert("10"))
print(safe_convert("abc"))


# 47.👉⭐ nested function with type hints :
# Nested function me type hints use kar sakte hain.
# example :
def outer_typed(a: int, b: int) -> int:
    def inner_typed(x: int, y: int) -> int:
        return x + y

    return inner_typed(a, b)

print(outer_typed(10, 20))


# 48.👉⭐ nested function documentation :
# Inner function ke liye comments useful ho sakte hain.
# Agar helper complex ho raha hai to separate top-level function banana better ho sakta hai.
# example :
def calculate_area(length, width):
    def validate():
        return length > 0 and width > 0

    if validate():
        return length * width
    return 0

print(calculate_area(5, 3))


# 49.👉⭐ common mistake: forgetting to call inner function :
# Inner function define karne ke baad call na karne par uska code execute nahi hota.
# example :
def outer_forget():
    def inner():
        print("This will run only if called")

    inner()

outer_forget()


# 50.👉⭐ common mistake: returning inner result vs function :
# return inner() inner function ka result return karta hai.
# return inner inner function object return karta hai.
# example :
def return_result():
    def inner():
        return "result"

    return inner()

def return_function():
    def inner():
        return "function result"

    return inner

print(return_result())
func = return_function()
print(func())


# 51.👉⭐ common mistake: inner function name conflict :
# Inner function ka naam outer scope ke kisi variable/function ko shadow kar sakta hai.
# Meaningful names use karo.
# example :
def outer_conflict():
    value = "text"

    def value_function():
        return value

    return value_function()

print(outer_conflict())


# 52.👉⭐ common mistake: too much nesting :
# Bahut zyada nested functions code ko hard to read bana sakte hain.
# Agar helper reusable hai to separate function bana sakte hain.
# example :
def simple_outer(value):
    def helper():
        return value * 2

    return helper()

print(simple_outer(5))


# 53.👉⭐ when to use nested function :
# Jab helper sirf ek function ke andar use hota ho,
# ya outer variables ka direct access useful ho, nested function use kar sakte hain.
# example :
def process_marks(marks):
    def is_pass(mark):
        return mark >= 33

    return [is_pass(mark) for mark in marks]

print(process_marks([20, 40, 60]))


# 54.👉⭐ when not to use nested function :
# Agar function reusable hai, testing chahiye, ya logic long ho raha hai,
# to top-level function better ho sakta hai.
# example :
def is_pass(mark):
    return mark >= 33

def process_marks_top(marks):
    return [is_pass(mark) for mark in marks]

print(process_marks_top([20, 40, 60]))


# 55.👉⭐ nested function best practice :
# Inner function ko clear name do, simple rakho, aur sirf related logic ke liye use karo.
# example :
def final_price(price, tax):
    def tax_amount():
        return price * tax

    return price + tax_amount()

print(final_price(100, 0.18))


# 🔥 important notes :
# 1. Nested function function ke andar define hota hai.
# 2. Outer function ke andar inner function accessible hota hai.
# 3. Inner function normally outer function ke bahar directly accessible nahi hota.
# 4. Inner function outer/enclosing scope ke variables ko read kar sakta hai.
# 5. Outer variable modify karne ke liye nonlocal keyword chahiye.
# 6. Global variable modify karne ke liye global keyword chahiye.
# 7. Nested function helper/private logic ke liye useful hota hai.
# 8. Outer function inner function ka result return kar sakta hai.
# 9. Outer function inner function object bhi return kar sakta hai.
# 10. Inner function return karne par closure ban sakta hai.
# 11. Decorator me wrapper usually nested function hota hai.
# 12. Nested function recursion helper ke liye useful hota hai.
# 13. Nested function late-binding issue create kar sakta hai loop ke andar.
# 14. Default argument capture late-binding fix kar sakta hai.
# 15. Nested function method ke self ko access kar sakta hai.
# 16. Nested generator aur nested async function possible hain.
# 17. return inner() aur return inner me difference hai.
# 18. Bahut zyada nesting readability kam kar sakti hai.
# 19. Reusable helper ko top-level function banana better ho sakta hai.
# 20. Nested function ko meaningful name dena chahiye.


# 👉 all topic names only :
# nested function
# outer function
# inner function
# syntax of nested function
# calling inner function inside outer
# inner function not accessible outside
# nested function with return value
# outer function returning inner result
# outer function returning inner function
# nested function as helper
# nested function for validation
# nested function for private logic
# inner function accesses outer variable
# inner function parameter
# outer and inner parameters
# variable scope in nested function
# local variable in inner function
# shadowing in nested function
# modifying outer variable without nonlocal mistake
# modifying outer variable with nonlocal
# nested function and global variable
# nested function using global keyword
# nested function and LEGB rule
# nested function creates closure
# nested function without closure
# nested function in decorator
# nested wrapper with *args and **kwargs
# nested function for recursion helper
# nested function for repeated code
# nested function with default argument
# nested function with *args
# nested function with **kwargs
# nested function returning multiple values
# nested function and lambda
# returning lambda from nested context
# nested function as callback creator
# nested function in loop warning
# fixing nested function late binding
# nested function and mutable object
# nested function factory
# nested function for configuration
# nested generator function
# nested async function
# nested function in method
# nested function and self
# nested function with try except
# nested function with type hints
# nested function documentation
# common mistake: forgetting to call inner function
# common mistake: returning inner result vs function
# common mistake: inner function name conflict
# common mistake: too much nesting
# when to use nested function
# when not to use nested function
# nested function best practice
'''
