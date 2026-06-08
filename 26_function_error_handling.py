'''# 👉 function error handling in python :
# In this topic we will learn function error handling deeply, same notes structure as function call topic.
# Function error handling ka matlab hota hai function ke andar invalid input, runtime error,
# aur unexpected situations ko safe tarike se handle karna.
# Python me try, except, else, finally, raise, custom exception, input validation,
# and guard clauses ka use hota hai.
#
# 👉 syntax of function error handling :
# def function_name():
#     try:
#         risky_code
#     except ErrorType:
#         handle_error
#
# 👉 example of function error handling by code :
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None

print(safe_divide(10, 2))
print(safe_divide(10, 0))
#
# 👉 type/use of function error handling :
# Is topic me input validation, guard clause, try/except, else, finally, raise,
# custom exception, ValueError, TypeError, returning None vs raising, traceback,
# exception chaining, decorator-based handling, async error handling, and common mistakes cover honge.


# 1.👉⭐ error handling :
# Error handling code ko crash hone se bachata hai ya clear error signal deta hai.
# example :
def to_int(value):
    try:
        return int(value)
    except ValueError:
        return None

print(to_int("10"))
print(to_int("abc"))


# 2.👉⭐ input validation :
# Function start me input valid hai ya nahi check kar sakte hain.
# example :
def square(number):
    if not isinstance(number, int):
        raise TypeError("number must be int")
    return number * number

print(square(5))


# 3.👉⭐ guard clause :
# Guard clause invalid case ko early handle karta hai.
# example :
def average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

print(average([]))


# 4.👉⭐ try except :
# try risky code run karta hai, except error handle karta hai.
# example :
def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Cannot divide by zero"

print(divide(10, 0))


# 5.👉⭐ multiple except blocks :
# Different errors ke liye different except blocks likh sakte hain.
# example :
def parse_and_divide(a, b):
    try:
        return int(a) / int(b)
    except ValueError:
        return "Invalid number"
    except ZeroDivisionError:
        return "Zero not allowed"

print(parse_and_divide("10", "2"))


# 6.👉⭐ except as error :
# Error object ko variable me store kar sakte hain.
# example :
def parse(value):
    try:
        return int(value)
    except ValueError as error:
        print(error)
        return None

print(parse("abc"))


# 7.👉⭐ else block :
# try me error nahi aaya to else block run hota hai.
# example :
def safe_parse(value):
    try:
        number = int(value)
    except ValueError:
        return None
    else:
        return number

print(safe_parse("10"))


# 8.👉⭐ finally block :
# finally always run hota hai, error aaye ya na aaye.
# example :
def finally_example():
    try:
        return "try"
    finally:
        print("finally runs")

print(finally_example())


# 9.👉⭐ raise statement :
# raise se manually exception throw kar sakte hain.
# example :
def positive(number):
    if number <= 0:
        raise ValueError("number must be positive")
    return number

print(positive(5))


# 10.👉⭐ ValueError :
# ValueError invalid value ke liye common hai.
# example :
def set_age(age):
    if age < 0:
        raise ValueError("age cannot be negative")
    return age

print(set_age(20))


# 11.👉⭐ TypeError :
# TypeError wrong type ke liye use hota hai.
# example :
def repeat(text, times):
    if not isinstance(text, str):
        raise TypeError("text must be str")
    return text * times

print(repeat("Hi", 3))


# 12.👉⭐ custom exception :
# Apna exception class bana sakte hain.
# example :
class InvalidMarksError(Exception):
    pass

def check_marks(marks):
    if marks < 0 or marks > 100:
        raise InvalidMarksError("marks must be between 0 and 100")
    return marks

print(check_marks(80))


# 13.👉⭐ returning None for not found :
# Not found normal case ho to None return kar sakte hain.
# example :
def find_student(students, name):
    for student in students:
        if student == name:
            return student
    return None

print(find_student(["Alice"], "Bob"))


# 14.👉⭐ raise vs return None :
# Error condition ke liye raise, normal missing result ke liye None useful hota hai.
# example :
def get_item(items, index):
    if index < 0 or index >= len(items):
        raise IndexError("index out of range")
    return items[index]

print(get_item(["A", "B"], 1))


# 15.👉⭐ avoid bare except :
# bare except sab errors catch karta hai aur debugging difficult banata hai.
# Specific exception catch karo.
# example :
def safe_int(value):
    try:
        return int(value)
    except ValueError:
        return None

print(safe_int("abc"))


# 16.👉⭐ exception chaining :
# raise NewError from old_error se cause preserve hota hai.
# example :
def parse_age(value):
    try:
        return int(value)
    except ValueError as error:
        raise ValueError("invalid age") from error

# print(parse_age("abc"))                   # chained error


# 17.👉⭐ traceback idea :
# Traceback error ka path show karta hai.
# Debugging me traceback useful hota hai.
# example commented :
# positive(-1)


# 18.👉⭐ assert statement :
# assert debugging/internal assumptions check karne ke liye use hota hai.
# User input validation ke liye raise better hota hai.
# example :
def add_positive(a, b):
    assert a >= 0 and b >= 0
    return a + b

print(add_positive(1, 2))


# 19.👉⭐ decorator for error handling :
# Common error handling decorator me wrap kar sakte hain.
# example :
def handle_errors(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as error:
            return str(error)
    return wrapper

@handle_errors
def risky_divide(a, b):
    return a / b

print(risky_divide(10, 0))


# 20.👉⭐ async error handling :
# Async function me bhi try/except use hota hai.
# example :
import asyncio

async def async_safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None

async def main():
    print(await async_safe_divide(10, 0))

asyncio.run(main())


# 21.👉⭐ common mistake: hiding all errors :
# Exception catch karke silently pass karna bugs hide karta hai.
# example :
def better_handle(value):
    try:
        return int(value)
    except ValueError:
        return None

print(better_handle("10"))


# 22.👉⭐ common mistake: finally return override :
# finally me return likhna try/except return ko override kar sakta hai.
# Avoid karo.
# example commented :
# def bad():
#     try:
#         return "try"
#     finally:
#         return "finally"


# 23.👉⭐ common mistake: validation too late :
# Input validation function ke start me karna safer hota hai.
# example :
def calculate_discount(price, discount):
    if discount < 0:
        raise ValueError("discount cannot be negative")
    return price - discount

print(calculate_discount(100, 10))


# 24.👉⭐ error handling best practice :
# Specific exceptions catch karo, clear messages do, invalid input validate karo,
# aur normal missing values ke liye None/optional return use karo.
# example :
def safe_average(numbers):
    if not isinstance(numbers, list):
        raise TypeError("numbers must be list")
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

print(safe_average([10, 20, 30]))


# 🔥 important notes :
# 1. Function error handling invalid input aur runtime errors ko manage karta hai.
# 2. try risky code ke liye use hota hai.
# 3. except specific error handle karta hai.
# 4. else tab run hota hai jab try me error nahi aata.
# 5. finally hamesha run hota hai.
# 6. raise manually error throw karta hai.
# 7. ValueError invalid value ke liye common hai.
# 8. TypeError invalid type ke liye common hai.
# 9. Custom exception class bana sakte hain.
# 10. Bare except avoid karo.
# 11. Clear error messages likho.
# 12. Normal not-found case me None return kar sakte hain.
# 13. Real invalid/error case me raise better hota hai.
# 14. finally me return avoid karo.
# 15. Input validation early karo.


# 👉 all topic names only :
# error handling
# input validation
# guard clause
# try except
# multiple except blocks
# except as error
# else block
# finally block
# raise statement
# ValueError
# TypeError
# custom exception
# returning None for not found
# raise vs return None
# avoid bare except
# exception chaining
# traceback idea
# assert statement
# decorator for error handling
# async error handling
# common mistake: hiding all errors
# common mistake: finally return override
# common mistake: validation too late
# error handling best practice
'''
