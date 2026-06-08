'''# 👉 function best practices in python :
# In this topic we will learn function best practices deeply, same notes structure as function call topic.
# Best practices ka matlab hota hai function ko clean, readable, reusable, testable,
# aur less error-prone tarike se likhna.
# Good function ka naam clear hota hai, kaam focused hota hai, inputs clear hote hain,
# return value predictable hoti hai, aur side effects controlled hote hain.
#
# 👉 syntax/example idea of clean function :
# def clear_function_name(parameter: type) -> return_type:
#     """Short useful docstring."""
#     return result
#
# 👉 example of good function by code :
def calculate_area(length: float, width: float) -> float:
    """Return area of a rectangle."""
    return length * width

print(calculate_area(5, 3))
#
# 👉 type/use of function best practices :
# Function best practices me alag-alag concepts aate hain:
# naming, single responsibility, small functions, meaningful parameters, return consistency,
# avoid mutable defaults, avoid global state, input validation, error handling, docstrings,
# type hints, pure functions, side effects, testing, decorators, generators, recursion,
# args/kwargs usage, comments, performance, and common mistakes.


# 1.👉⭐ meaningful function name :
# Function ka naam batana chahiye function kya karta hai.
# example :
def calculate_total(price, tax):
    return price + tax

print(calculate_total(100, 18))


# 2.👉⭐ use verb in function name :
# Function action perform karta hai, isliye naam me verb useful hota hai.
# example :
def get_user_name():
    return "Alice"

print(get_user_name())


# 3.👉⭐ avoid unclear names :
# f, data, do_it jaise names unclear ho sakte hain.
# Clear names code ko self-explanatory banate hain.
# example :
def convert_to_uppercase(text):
    return text.upper()

print(convert_to_uppercase("python"))


# 4.👉⭐ single responsibility :
# Ek function ko ideally ek clear kaam karna chahiye.
# example :
def calculate_tax(price, rate):
    return price * rate

print(calculate_tax(100, 0.18))


# 5.👉⭐ small focused function :
# Small focused functions read, test, and reuse karna easy hota hai.
# example :
def is_even(number):
    return number % 2 == 0

print(is_even(10))


# 6.👉⭐ avoid too long function :
# Agar function bahut long ho raha hai, to helper functions me split kar sakte hain.
# example :
def clean_name(name):
    return name.strip().title()

def create_greeting(name):
    return "Hello " + clean_name(name)

print(create_greeting(" alice "))


# 7.👉⭐ clear parameters :
# Parameters ke naam meaningful hone chahiye.
# example :
def calculate_rectangle_area(length, width):
    return length * width

print(calculate_rectangle_area(5, 3))


# 8.👉⭐ avoid too many parameters :
# Bahut zyada parameters function call ko confusing bana sakte hain.
# Related values ko dictionary/class/object me group kar sakte hain.
# example :
def create_student(student):
    return student["name"] + " " + str(student["age"])

print(create_student({"name": "Alice", "age": 20}))


# 9.👉⭐ use default arguments carefully :
# Common optional values ke liye default arguments useful hote hain.
# example :
def greet(name, message="Hello"):
    return message + " " + name

print(greet("Alice"))


# 10.👉⭐ avoid mutable default arguments :
# List/dict/set ko direct default value mat banao.
# None pattern use karo.
# example :
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items

print(add_item("Python"))


# 11.👉⭐ use keyword-only for important options :
# Important optional settings ko keyword-only banana clear calls deta hai.
# example :
def send_email(to, *, subject="No subject", urgent=False):
    return to, subject, urgent

print(send_email("user@example.com", subject="Meeting", urgent=True))


# 12.👉⭐ return predictable type :
# Function ka return type consistent hona chahiye.
# example :
def find_even(numbers):
    for number in numbers:
        if number % 2 == 0:
            return number
    return None

print(find_even([1, 3, 4]))


# 13.👉⭐ avoid mixing print and return :
# Calculation function return kare.
# Display function print kare.
# example :
def add(a, b):
    return a + b

print(add(10, 20))


# 14.👉⭐ use early return :
# Early return unnecessary nesting kam karta hai.
# example :
def divide(a, b):
    if b == 0:
        return None
    return a / b

print(divide(10, 2))


# 15.👉⭐ validate input :
# Invalid input handle karne se bugs kam hote hain.
# example :
def factorial(number):
    if number < 0:
        raise ValueError("number must be non-negative")
    if number == 0:
        return 1
    return number * factorial(number - 1)

print(factorial(5))


# 16.👉⭐ use exceptions for errors :
# Real error conditions ke liye exception use karna clear hota hai.
# example :
def get_item(items, index):
    if index < 0 or index >= len(items):
        raise IndexError("index out of range")
    return items[index]

print(get_item(["A", "B"], 1))


# 17.👉⭐ avoid unnecessary global variables :
# Global state function ko hard to test bana sakta hai.
# Values parameters me pass karo.
# example :
def calculate_price(price, tax_rate):
    return price + (price * tax_rate)

print(calculate_price(100, 0.18))


# 18.👉⭐ prefer pure functions when possible :
# Pure function same input par same output deta hai aur side effect nahi karta.
# example :
def pure_add(a, b):
    return a + b

print(pure_add(10, 20))


# 19.👉⭐ control side effects :
# Side effect jaise print, file write, global change ko clearly separate rakho.
# example :
def create_message(name):
    return "Hello " + name

print(create_message("Alice"))


# 20.👉⭐ use docstrings for reusable functions :
# Public/reusable function me docstring helpful hoti hai.
# example :
def square(number):
    """Return square of number."""
    return number * number

print(square(5))


# 21.👉⭐ use type hints :
# Type hints readability aur editor support improve karte hain.
# example :
def multiply(a: int, b: int) -> int:
    return a * b

print(multiply(5, 4))


# 22.👉⭐ keep docstring accurate :
# Function change ho to docstring bhi update karo.
# example :
def subtract(a, b):
    """Return a minus b."""
    return a - b

print(subtract(10, 3))


# 23.👉⭐ avoid overusing *args and **kwargs :
# *args/**kwargs flexibility dete hain, lekin signature less clear ho sakti hai.
# Use tab karo jab truly variable arguments chahiye.
# example :
def total(*numbers):
    return sum(numbers)

print(total(1, 2, 3))


# 24.👉⭐ use *args and **kwargs in wrappers :
# Decorators/wrappers me *args/**kwargs useful hote hain.
# example :
def logger(func):
    def wrapper(*args, **kwargs):
        print("Calling")
        return func(*args, **kwargs)

    return wrapper


# 25.👉⭐ preserve decorator metadata :
# Decorator me functools.wraps use karo.
# example :
from functools import wraps

def good_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper


# 26.👉⭐ keep lambdas simple :
# Lambda short expression ke liye use karo.
# Complex logic ke liye def use karo.
# example :
double = lambda number: number * 2
print(double(5))


# 27.👉⭐ use def for complex logic :
# Multi-step logic ko normal def function me likhna better hota hai.
# example :
def final_price(price, tax, discount):
    total = price + (price * tax)
    return total - discount

print(final_price(100, 0.18, 10))


# 28.👉⭐ use recursion carefully :
# Recursion me base case, smaller input, return value clear hona chahiye.
# example :
def sum_n(number):
    if number == 0:
        return 0
    return number + sum_n(number - 1)

print(sum_n(5))


# 29.👉⭐ prefer loop for simple repetition :
# Simple linear repetition ke liye loop recursion se zyada clear ho sakta hai.
# example :
def sum_loop(number):
    total = 0
    for value in range(1, number + 1):
        total = total + value
    return total

print(sum_loop(5))


# 30.👉⭐ use generators for lazy values :
# Large data ya one-by-one values ke liye generator useful hai.
# example :
def count_up_to(limit):
    count = 1
    while count <= limit:
        yield count
        count = count + 1

print(list(count_up_to(3)))


# 31.👉⭐ avoid consuming generator accidentally :
# Generator once consumed hota hai.
# Reuse ke liye new generator create karo.
# example :
values = count_up_to(3)
print(list(values))
print(list(count_up_to(3)))


# 32.👉⭐ write testable functions :
# Function ko input-output based rakho to test easy hota hai.
# example :
def is_adult(age):
    return age >= 18

print(is_adult(20))


# 33.👉⭐ avoid hidden dependencies :
# Function ko hidden global values ke bajay parameters se data do.
# example :
def apply_discount(price, discount):
    return price - discount

print(apply_discount(100, 10))


# 34.👉⭐ avoid changing input unexpectedly :
# Agar function input list modify karta hai, name/docstring me clear karo ya copy use karo.
# example :
def sorted_copy(numbers):
    return sorted(numbers)

numbers = [3, 1, 2]
print(sorted_copy(numbers))
print(numbers)


# 35.👉⭐ copy mutable input if needed :
# Original list protect karni ho to copy use karo.
# example :
def add_item_copy(items, item):
    new_items = items.copy()
    new_items.append(item)
    return new_items

original = ["A"]
print(add_item_copy(original, "B"))
print(original)


# 36.👉⭐ use clear error messages :
# Error message bataaye problem kya hai.
# example :
def positive_number(number):
    if number <= 0:
        raise ValueError("number must be greater than zero")
    return number

print(positive_number(5))


# 37.👉⭐ avoid bare except :
# Bare except sab errors catch karta hai, debugging difficult hoti hai.
# Specific exception catch karo.
# example :
def to_int(value):
    try:
        return int(value)
    except ValueError:
        return None

print(to_int("10"))


# 38.👉⭐ keep comments useful :
# Comments complex logic explain karein, obvious code repeat na karein.
# example :
def percentage(total, part):
    if total == 0:
        return 0
    return (part / total) * 100

print(percentage(100, 25))


# 39.👉⭐ avoid duplicate code :
# Repeated code ko function me extract karo.
# example :
def normalize(text):
    return text.strip().lower()

print(normalize(" Python "))
print(normalize(" JAVA "))


# 40.👉⭐ make function reusable :
# Hard-coded values kam rakho, parameters use karo.
# example :
def repeat_text(text, times):
    return text * times

print(repeat_text("Hi", 3))


# 41.👉⭐ avoid surprising behavior :
# Function ka naam aur behavior match hona chahiye.
# example :
def get_even_numbers(numbers):
    return [number for number in numbers if number % 2 == 0]

print(get_even_numbers([1, 2, 3, 4]))


# 42.👉⭐ separate calculation and input/output :
# input()/print() ko calculation se separate karna testability improve karta hai.
# example :
def calculate_total_marks(marks):
    return sum(marks)

print(calculate_total_marks([80, 90, 70]))


# 43.👉⭐ use built-in functions :
# Built-in functions readable aur optimized hote hain.
# example :
def average(numbers):
    return sum(numbers) / len(numbers)

print(average([10, 20, 30]))


# 44.👉⭐ avoid premature optimization :
# Pehle correct aur readable function likho.
# Performance issue real ho to optimize karo.
# example :
def simple_total(numbers):
    return sum(numbers)

print(simple_total([1, 2, 3]))


# 45.👉⭐ handle empty input :
# Empty list/string/dict cases handle karna important hota hai.
# example :
def average_safe(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

print(average_safe([]))


# 46.👉⭐ consistent formatting :
# Function indentation, spacing, and naming consistent rakho.
# example :
def clean_email(email):
    return email.strip().lower()

print(clean_email(" USER@EXAMPLE.COM "))


# 47.👉⭐ avoid nested complexity :
# Deep nested if/loops/functions readability kam kar sakte hain.
# Early return aur helper functions use karo.
# example :
def grade(marks):
    if marks < 0 or marks > 100:
        return "Invalid"
    if marks >= 33:
        return "Pass"
    return "Fail"

print(grade(80))


# 48.👉⭐ function should be easy to call :
# Function signature simple aur obvious honi chahiye.
# example :
def create_username(first_name, last_name):
    return (first_name + "_" + last_name).lower()

print(create_username("Alice", "Sharma"))


# 49.👉⭐ function should be easy to test :
# Testable function deterministic hota hai aur external dependency kam rakhta hai.
# example :
def add_bonus(salary, bonus):
    return salary + bonus

print(add_bonus(10000, 1000))


# 50.👉⭐ final best practice checklist :
# Function likhte time check karo:
# clear name, focused work, clear parameters, predictable return,
# input validation, docstring/type hints if useful, minimal side effects.
# example :
def calculate_discounted_price(price: float, discount: float) -> float:
    """Return price after discount."""
    if discount < 0:
        raise ValueError("discount cannot be negative")
    return price - discount

print(calculate_discounted_price(100, 10))


# 🔥 important notes :
# 1. Function ka naam meaningful hona chahiye.
# 2. Function ideally ek clear kaam kare.
# 3. Small focused functions read/test/reuse karna easy hota hai.
# 4. Parameters meaningful aur limited rakho.
# 5. Mutable default arguments avoid karo.
# 6. Return type predictable rakho.
# 7. Calculation functions return karein, display functions print karein.
# 8. Early return nesting kam karta hai.
# 9. Invalid input validate karo.
# 10. Errors ke liye clear exceptions/messages use karo.
# 11. Global state avoid karo.
# 12. Pure functions test karna easy hota hai.
# 13. Side effects controlled rakho.
# 14. Reusable functions me docstring useful hoti hai.
# 15. Type hints readability aur tooling improve karte hain.
# 16. Decorators me wraps, args, kwargs, and return result ka dhyan rakho.
# 17. Lambda simple rakho, complex logic ke liye def use karo.
# 18. Recursion me base case zaroori hai.
# 19. Generators lazy values ke liye useful hain.
# 20. Function ko easy to call, easy to understand, easy to test banao.


# 👉 all topic names only :
# meaningful function name
# use verb in function name
# avoid unclear names
# single responsibility
# small focused function
# avoid too long function
# clear parameters
# avoid too many parameters
# use default arguments carefully
# avoid mutable default arguments
# use keyword-only for important options
# return predictable type
# avoid mixing print and return
# use early return
# validate input
# use exceptions for errors
# avoid unnecessary global variables
# prefer pure functions when possible
# control side effects
# use docstrings for reusable functions
# use type hints
# keep docstring accurate
# avoid overusing *args and **kwargs
# use *args and **kwargs in wrappers
# preserve decorator metadata
# keep lambdas simple
# use def for complex logic
# use recursion carefully
# prefer loop for simple repetition
# use generators for lazy values
# avoid consuming generator accidentally
# write testable functions
# avoid hidden dependencies
# avoid changing input unexpectedly
# copy mutable input if needed
# use clear error messages
# avoid bare except
# keep comments useful
# avoid duplicate code
# make function reusable
# avoid surprising behavior
# separate calculation and input/output
# use built-in functions
# avoid premature optimization
# handle empty input
# consistent formatting
# avoid nested complexity
# function should be easy to call
# function should be easy to test
# final best practice checklist
'''
