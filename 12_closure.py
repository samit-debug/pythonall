'''# 👉 closure in python functions :
# In this topic we will learn closure deeply, same notes structure as function call topic.
# Closure tab banta hai jab inner function outer function ke variable ko remember karta hai,
# even after outer function execution complete ho jaye.
# Closure ke liye normally three things hoti hain:
# 1. nested function
# 2. inner function outer variable use kare
# 3. outer function inner function return kare
#
# 👉 syntax of closure :
# def outer_function(value):
#     def inner_function():
#         return value
#     return inner_function
#
# 👉 example of closure by code :
def outer_function(name):
    def inner_function():
        return "Hello " + name

    return inner_function

greet = outer_function("Alice")
print(greet())                              # this will print Hello Alice
#
# 👉 type/use of closure :
# Closure ko alag-alag situations me use kiya ja sakta hai:
# value remember karna, state maintain karna, counter banana, factory function,
# multiplier/power function, callback creator, decorator, private data, configuration,
# nonlocal state update, late-binding fix, function attributes alternative,
# class alternative, aur common mistakes jaise missing return, nonlocal missing,
# loop closure problem, mutable state confusion.


# 1.👉⭐ closure :
# Closure inner function hota hai jo outer function ke variable ko remember karta hai.
# Outer function finish hone ke baad bhi inner function variable use kar sakta hai.
# example :
def make_message(message):
    def show_message():
        return message

    return show_message

msg = make_message("Hello")
print(msg())


# 2.👉⭐ closure requirements :
# Closure ke liye nested function, outer variable access, aur inner function return hona chahiye.
# example :
def outer(value):
    def inner():
        return value

    return inner

function = outer(10)
print(function())


# 3.👉⭐ free variable :
# Free variable wo variable hota hai jo inner function me use ho raha hai,
# lekin inner function ke andar define nahi hua.
# example :
def outer_free():
    name = "Alice"

    def inner_free():
        return name                         # name free variable hai

    return inner_free

free_func = outer_free()
print(free_func())


# 4.👉⭐ enclosing scope :
# Closure enclosing scope ke variables ko remember karta hai.
# example :
def make_adder(a):
    def add(b):
        return a + b

    return add

add_10 = make_adder(10)
print(add_10(5))


# 5.👉⭐ closure remembers value :
# Outer function call ke baad bhi closure value remember rakhta hai.
# example :
def make_greeter(greeting):
    def greet(name):
        return greeting + ", " + name

    return greet

hello = make_greeter("Hello")
welcome = make_greeter("Welcome")
print(hello("Alice"))
print(welcome("Bob"))


# 6.👉⭐ returning inner function :
# Closure tab practical hota hai jab outer function inner function ko return karta hai.
# example :
def get_function():
    text = "Returned inner"

    def inner():
        return text

    return inner

func = get_function()
print(func())


# 7.👉⭐ closure vs normal nested function :
# Normal nested function outer ke andar call hota hai.
# Closure inner function ko bahar return karta hai aur state remember karta hai.
# example :
def normal_nested():
    value = 10

    def inner():
        return value

    return inner()

print(normal_nested())


# 8.👉⭐ closure with parameter :
# Closure returned function parameters le sakta hai.
# example :
def multiplier(factor):
    def multiply(number):
        return number * factor

    return multiply

double = multiplier(2)
print(double(5))


# 9.👉⭐ closure with multiple outer variables :
# Inner function multiple outer variables remember kar sakta hai.
# example :
def make_full_name(first, last):
    def full_name():
        return first + " " + last

    return full_name

name_func = make_full_name("Alice", "Sharma")
print(name_func())


# 10.👉⭐ closure with multiple inner parameters :
# Inner function multiple parameters receive kar sakta hai.
# example :
def calculator(operation):
    def calculate(a, b):
        if operation == "add":
            return a + b
        if operation == "multiply":
            return a * b
        return None

    return calculate

add = calculator("add")
print(add(10, 20))


# 11.👉⭐ closure for counter :
# Closure state remember karke counter bana sakta hai.
# example :
def make_counter():
    count = 0

    def counter():
        nonlocal count
        count = count + 1
        return count

    return counter

counter = make_counter()
print(counter())
print(counter())
print(counter())


# 12.👉⭐ nonlocal in closure :
# Closure ke andar outer variable modify karna ho to nonlocal use hota hai.
# example :
def make_total():
    total = 0

    def add(value):
        nonlocal total
        total = total + value
        return total

    return add

add_total = make_total()
print(add_total(10))
print(add_total(20))


# 13.👉⭐ closure without nonlocal for reading :
# Agar sirf outer variable read karna hai, nonlocal zaroori nahi.
# example :
def make_reader(value):
    def read():
        return value

    return read

reader = make_reader("Python")
print(reader())


# 14.👉⭐ modifying outer variable without nonlocal mistake :
# Outer variable assign karne ke liye nonlocal missing ho to UnboundLocalError aa sakta hai.
# wrong example commented :
# def make_counter_wrong():
#     count = 0
#     def counter():
#         count = count + 1                 # wrong, nonlocal missing
#         return count
#     return counter


# 15.👉⭐ closure with mutable object :
# Mutable object ke contents change karne ke liye nonlocal zaroori nahi hota.
# example :
def make_list_collector():
    items = []

    def add_item(item):
        items.append(item)
        return items

    return add_item

collector = make_list_collector()
print(collector("Python"))
print(collector("Java"))


# 16.👉⭐ closure with dictionary state :
# Closure dictionary state maintain kar sakta hai.
# example :
def make_profile():
    profile = {}

    def update(key, value):
        profile[key] = value
        return profile

    return update

update_profile = make_profile()
print(update_profile("name", "Alice"))
print(update_profile("age", 20))


# 17.👉⭐ closure as factory function :
# Factory function customized function create karke return karta hai.
# example :
def make_power(exponent):
    def power(base):
        return base ** exponent

    return power

square = make_power(2)
cube = make_power(3)
print(square(5))
print(cube(5))


# 18.👉⭐ closure for configuration :
# Closure configuration value remember kar sakta hai.
# example :
def make_formatter(prefix, suffix):
    def formatter(text):
        return prefix + text + suffix

    return formatter

bracket = make_formatter("[", "]")
print(bracket("Python"))


# 19.👉⭐ closure for discount calculator :
# Closure fixed discount remember kar sakta hai.
# example :
def make_discount(discount):
    def apply_discount(price):
        return price - discount

    return apply_discount

discount_10 = make_discount(10)
print(discount_10(100))


# 20.👉⭐ closure for validation :
# Closure validation rule remember kar sakta hai.
# example :
def minimum_length(length):
    def validate(text):
        return len(text) >= length

    return validate

password_check = minimum_length(8)
print(password_check("secret"))
print(password_check("verysecret"))


# 21.👉⭐ closure as callback creator :
# Closure configured callback create kar sakta hai.
# example :
def create_logger(level):
    def log(message):
        print(level + ": " + message)

    return log

info = create_logger("INFO")
info("Application started")


# 22.👉⭐ closure in decorator :
# Decorator usually closure use karta hai.
# Wrapper function original function ko remember karta hai.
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


# 23.👉⭐ closure wrapper with arguments :
# Decorator wrapper *args and **kwargs ke through original function ke arguments forward karta hai.
# example :
def logger(func):
    def wrapper(*args, **kwargs):
        print("Calling function")
        return func(*args, **kwargs)

    return wrapper

@logger
def add(a, b):
    return a + b

print(add(10, 20))


# 24.👉⭐ closure and private data :
# Closure data ko directly bahar expose nahi karta.
# Sirf returned function ke through data access/change hota hai.
# example :
def bank_account(initial_balance):
    balance = initial_balance

    def deposit(amount):
        nonlocal balance
        balance = balance + amount
        return balance

    return deposit

deposit_money = bank_account(1000)
print(deposit_money(500))


# 25.👉⭐ closure with getter and setter :
# Multiple closures ek hi outer state share kar sakte hain.
# example :
def make_account(initial_balance):
    balance = initial_balance

    def get_balance():
        return balance

    def deposit(amount):
        nonlocal balance
        balance = balance + amount
        return balance

    return get_balance, deposit

get_balance, deposit = make_account(100)
print(get_balance())
print(deposit(50))


# 26.👉⭐ closure and __closure__ :
# Function ka __closure__ attribute closure cells show kar sakta hai.
# Ye advanced introspection hai.
# example :
def make_closure(value):
    def inner():
        return value

    return inner

closure_func = make_closure("Python")
print(closure_func.__closure__)


# 27.👉⭐ closure cell contents :
# __closure__ ke cells me captured values hoti hain.
# example :
def make_closure_value(value):
    def inner():
        return value

    return inner

closure_value_func = make_closure_value(100)
print(closure_value_func.__closure__[0].cell_contents)


# 28.👉⭐ closure with multiple cells :
# Multiple free variables hone par __closure__ me multiple cells ho sakte hain.
# example :
def make_multi(a, b):
    def inner():
        return a + b

    return inner

multi = make_multi(10, 20)
for cell in multi.__closure__:
    print(cell.cell_contents)


# 29.👉⭐ closure and __code__.co_freevars :
# Function ke code object me free variable names dekh sakte hain.
# example :
def make_freevars(name):
    greeting = "Hello"

    def inner():
        return greeting + " " + name

    return inner

freevars_func = make_freevars("Alice")
print(freevars_func.__code__.co_freevars)


# 30.👉⭐ closure late binding mistake :
# Loop variable closure me late-bound hota hai, isliye last value use ho sakti hai.
# example :
functions = []
for number in range(3):
    def inner():
        return number
    functions.append(inner)

print(functions[0]())                       # often 2
print(functions[1]())                       # often 2
print(functions[2]())                       # often 2


# 31.👉⭐ fixing closure late binding with default argument :
# Default argument current loop value capture kar leta hai.
# example :
functions = []
for number in range(3):
    def inner(number=number):
        return number
    functions.append(inner)

print(functions[0]())
print(functions[1]())
print(functions[2]())


# 32.👉⭐ fixing closure late binding with factory :
# Factory function har loop value ke liye new scope create karta hai.
# example :
def make_number_function(number):
    def inner():
        return number

    return inner

functions = []
for number in range(3):
    functions.append(make_number_function(number))

print(functions[0]())
print(functions[1]())
print(functions[2]())


# 33.👉⭐ closure with lambda :
# Lambda bhi closure create kar sakta hai.
# example :
def make_lambda_multiplier(factor):
    return lambda number: number * factor

double = make_lambda_multiplier(2)
print(double(5))


# 34.👉⭐ closure and partial alternative :
# functools.partial kuch closure use cases ka alternative ho sakta hai.
# example :
from functools import partial

def power(base, exponent):
    return base ** exponent

square_partial = partial(power, exponent=2)
print(square_partial(5))


# 35.👉⭐ closure and class alternative :
# Closure state maintain kar sakta hai, lekin complex state ke liye class better ho sakti hai.
# example :
class Counter:
    def __init__(self):
        self.count = 0

    def __call__(self):
        self.count = self.count + 1
        return self.count

counter_object = Counter()
print(counter_object())
print(counter_object())


# 36.👉⭐ closure with recursion :
# Recursive inner function outer helper ke andar define ho sakta hai.
# example :
def factorial_factory():
    def factorial(number):
        if number == 0:
            return 1
        return number * factorial(number - 1)

    return factorial

factorial = factorial_factory()
print(factorial(5))


# 37.👉⭐ closure with memoization :
# Closure dictionary cache remember karke memoization kar sakta hai.
# example :
def make_fibonacci():
    cache = {}

    def fibonacci(number):
        if number in cache:
            return cache[number]
        if number <= 1:
            return number
        cache[number] = fibonacci(number - 1) + fibonacci(number - 2)
        return cache[number]

    return fibonacci

fib = make_fibonacci()
print(fib(10))


# 38.👉⭐ closure with generator :
# Closure generator function return kar sakta hai.
# example :
def make_counter_generator(start):
    def generator():
        current = start
        while current <= start + 2:
            yield current
            current = current + 1

    return generator

gen_func = make_counter_generator(5)
print(list(gen_func()))


# 39.👉⭐ closure with async function :
# Async inner function bhi outer variable remember kar sakta hai.
# example :
import asyncio

def make_async_greet(greeting):
    async def greet(name):
        return greeting + " " + name

    return greet

async_greet = make_async_greet("Hello")

async def main():
    print(await async_greet("Alice"))

asyncio.run(main())


# 40.👉⭐ closure in method :
# Method ke andar closure self ko access kar sakta hai.
# example :
class Person:
    def __init__(self, name):
        self.name = name

    def make_greeter(self):
        def greet():
            return "Hello " + self.name

        return greet

person = Person("Alice")
greet_person = person.make_greeter()
print(greet_person())


# 41.👉⭐ closure memory note :
# Closure captured variables ko memory me alive rakhta hai jab tak closure function alive hai.
# Isliye large objects capture karte time careful raho.
# example :
def hold_data():
    data = [1, 2, 3]

    def get_data():
        return data

    return get_data

data_func = hold_data()
print(data_func())


# 42.👉⭐ closure with immutable state :
# Immutable variable update karne ke liye nonlocal chahiye.
# example :
def make_text_appender():
    text = ""

    def append(word):
        nonlocal text
        text = text + word
        return text

    return append

append_text = make_text_appender()
print(append_text("A"))
print(append_text("B"))


# 43.👉⭐ closure with mutable state :
# Mutable state update karte waqt nonlocal ke bina contents change ho sakte hain.
# example :
def make_stack():
    stack = []

    def push(item):
        stack.append(item)
        return stack

    return push

push = make_stack()
print(push("A"))
print(push("B"))


# 44.👉⭐ closure for one-time setup :
# Closure setup value ek baar calculate karke use kar sakta hai.
# example :
def make_tax_calculator(rate):
    def calculate(price):
        return price + (price * rate)

    return calculate

gst = make_tax_calculator(0.18)
print(gst(100))


# 45.👉⭐ closure for function customization :
# Closure ek generic function se customized function bana sakta hai.
# example :
def make_repeater(times):
    def repeat(text):
        return text * times

    return repeat

repeat_three = make_repeater(3)
print(repeat_three("Hi"))


# 46.👉⭐ common mistake: not returning inner function :
# Agar outer function inner function return nahi karta, closure bahar use nahi hoga.
# example :
def wrong_closure():
    value = 10

    def inner():
        return value

    return inner

func = wrong_closure()
print(func())


# 47.👉⭐ common mistake: calling inner instead of returning it :
# return inner() result return karta hai, function object nahi.
# Closure ke liye usually return inner chahiye.
# example :
def return_result():
    value = 10

    def inner():
        return value

    return inner()

print(return_result())


# 48.👉⭐ common mistake: using global instead of nonlocal :
# Enclosing variable ke liye nonlocal use hota hai, global nahi.
# example :
def outer_count():
    count = 0

    def inner_count():
        nonlocal count
        count = count + 1
        return count

    return inner_count

count_func = outer_count()
print(count_func())


# 49.👉⭐ when to use closure :
# Jab small stateful function banana ho, configuration remember karni ho,
# ya decorator/factory/callback banana ho, closure useful hota hai.
# example :
def make_prefixer(prefix):
    def add_prefix(text):
        return prefix + text

    return add_prefix

add_hash = make_prefixer("#")
print(add_hash("Python"))


# 50.👉⭐ when not to use closure :
# Agar state complex hai, multiple methods chahiye, inheritance chahiye,
# ya debugging difficult ho rahi hai, class better ho sakti hai.
# example :
class Prefixer:
    def __init__(self, prefix):
        self.prefix = prefix

    def add_prefix(self, text):
        return self.prefix + text

prefixer = Prefixer("#")
print(prefixer.add_prefix("Python"))


# 51.👉⭐ closure best practice :
# Closure ko simple rakho, captured variables clear rakho,
# aur state update karte time nonlocal/mutable behavior samjho.
# example :
def make_safe_counter(start=0):
    count = start

    def counter():
        nonlocal count
        count = count + 1
        return count

    return counter

safe_counter = make_safe_counter()
print(safe_counter())


# 🔥 important notes :
# 1. Closure inner function hota hai jo outer variable remember karta hai.
# 2. Closure ke liye nested function, free variable, aur returned inner function common requirements hain.
# 3. Free variable inner function me use hota hai lekin inner me define nahi hota.
# 4. Closure outer function ke finish hone ke baad bhi variable remember karta hai.
# 5. Outer variable read karne ke liye nonlocal zaroori nahi hota.
# 6. Outer immutable variable modify karne ke liye nonlocal chahiye.
# 7. Mutable object ke contents change karne ke liye nonlocal zaroori nahi hota.
# 8. Decorators closures ka common use case hain.
# 9. Factory functions closures se customized functions banate hain.
# 10. Closure private/stateful data maintain kar sakta hai.
# 11. __closure__ captured cells show karta hai.
# 12. cell_contents captured value dikha sakta hai.
# 13. __code__.co_freevars free variable names dikha sakta hai.
# 14. Loop closures late-binding issue create kar sakte hain.
# 15. Default argument ya factory function late-binding fix kar sakta hai.
# 16. Closure captured objects ko memory me alive rakhta hai.
# 17. Complex state ke liye class closure se better ho sakti hai.
# 18. return inner aur return inner() me important difference hai.
# 19. Enclosing variable ke liye nonlocal use hota hai, global nahi.
# 20. Closure ko simple aur readable rakhna best practice hai.


# 👉 all topic names only :
# closure
# closure requirements
# free variable
# enclosing scope
# closure remembers value
# returning inner function
# closure vs normal nested function
# closure with parameter
# closure with multiple outer variables
# closure with multiple inner parameters
# closure for counter
# nonlocal in closure
# closure without nonlocal for reading
# modifying outer variable without nonlocal mistake
# closure with mutable object
# closure with dictionary state
# closure as factory function
# closure for configuration
# closure for discount calculator
# closure for validation
# closure as callback creator
# closure in decorator
# closure wrapper with arguments
# closure and private data
# closure with getter and setter
# closure and __closure__
# closure cell contents
# closure with multiple cells
# closure and __code__.co_freevars
# closure late binding mistake
# fixing closure late binding with default argument
# fixing closure late binding with factory
# closure with lambda
# closure and partial alternative
# closure and class alternative
# closure with recursion
# closure with memoization
# closure with generator
# closure with async function
# closure in method
# closure memory note
# closure with immutable state
# closure with mutable state
# closure for one-time setup
# closure for function customization
# common mistake: not returning inner function
# common mistake: calling inner instead of returning it
# common mistake: using global instead of nonlocal
# when to use closure
# when not to use closure
# closure best practice
'''
