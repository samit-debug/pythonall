'''# 👉 docstring in python functions :
# In this topic we will learn function docstring deeply, same notes structure as function call topic.
# Docstring documentation string hoti hai jo function, class, method, ya module ke purpose ko explain karti hai.
# Function docstring function body ki first statement hoti hai.
# Docstring usually triple double quotes """ """ ke andar likhi jati hai.
# Python docstring ko __doc__ attribute me store karta hai.
#
# 👉 syntax of function docstring :
# def function_name(parameters):
#     """Function ka purpose explain karo."""
#     statements
#
# 👉 example of function docstring by code :
def add(a, b):
    """Return the sum of two numbers."""
    return a + b

print(add.__doc__)
#
# 👉 type/use of docstring :
# Docstring ko alag-alag situations me use kiya ja sakta hai:
# function docstring, module docstring, class docstring, method docstring,
# one-line docstring, multi-line docstring, parameter description, return description,
# raises section, examples section, help(), __doc__, pydoc, type hints ke sath,
# decorator ke sath docstring preserve karna, aur common mistakes.


# 1.👉⭐ docstring :
# Docstring code ki documentation hoti hai.
# Ye batati hai function kya karta hai.
# example :
def greet(name):
    """Return greeting message for the given name."""
    return "Hello " + name

print(greet("Alice"))


# 2.👉⭐ function docstring :
# Function docstring function ki first statement hoti hai.
# example :
def square(number):
    """Return square of a number."""
    return number * number

print(square(5))


# 3.👉⭐ docstring syntax :
# Function ke andar first line me triple quotes me documentation likhte hain.
# example :
def multiply(a, b):
    """Return multiplication of a and b."""
    return a * b

print(multiply(5, 4))


# 4.👉⭐ __doc__ attribute :
# Python docstring ko function.__doc__ me store karta hai.
# example :
def subtract(a, b):
    """Return a minus b."""
    return a - b

print(subtract.__doc__)


# 5.👉⭐ help function :
# help() function docstring show karta hai.
# example :
def divide(a, b):
    """Return a divided by b."""
    return a / b

# help(divide)                              # interactive help show karega


# 6.👉⭐ one-line docstring :
# Simple function ke liye one-line docstring enough hoti hai.
# example :
def is_even(number):
    """Return True if number is even."""
    return number % 2 == 0

print(is_even(10))


# 7.👉⭐ multi-line docstring :
# Complex function ke liye multi-line docstring use hoti hai.
# example :
def calculate_price(price, tax, discount):
    """
    Calculate final price.

    Price me tax add hota hai aur discount subtract hota hai.
    """
    return price + (price * tax) - discount

print(calculate_price(100, 0.18, 10))


# 8.👉⭐ docstring for parameters :
# Docstring me parameters explain kar sakte hain.
# example :
def power(base, exponent):
    """
    Return base raised to exponent.

    Parameters:
    base: number
    exponent: power value
    """
    return base ** exponent

print(power(2, 3))


# 9.👉⭐ docstring for return value :
# Function kya return karta hai docstring me mention karna useful hota hai.
# example :
def full_name(first, last):
    """
    Create full name.

    Returns:
    Combined first and last name as a string.
    """
    return first + " " + last

print(full_name("Alice", "Sharma"))


# 10.👉⭐ docstring for raises :
# Function kis condition me error raise karta hai ye docstring me mention kar sakte hain.
# example :
def safe_divide(a, b):
    """
    Return a divided by b.

    Raises:
    ZeroDivisionError: if b is zero.
    """
    return a / b

print(safe_divide(10, 2))


# 11.👉⭐ docstring with examples :
# Docstring me examples de sakte hain.
# example :
def add_numbers(a, b):
    """
    Return sum of two numbers.

    Example:
    add_numbers(2, 3) -> 5
    """
    return a + b

print(add_numbers(2, 3))


# 12.👉⭐ module docstring :
# Python file ke top par module docstring likhi ja sakti hai.
# Ye poore file/module ka purpose batati hai.
# example :
# """This module explains function docstrings."""


# 13.👉⭐ class docstring :
# Class ke andar first statement class docstring hoti hai.
# example :
class Student:
    """Represent a student."""

    def __init__(self, name):
        self.name = name

print(Student.__doc__)


# 14.👉⭐ method docstring :
# Class methods/instance methods me bhi docstring hoti hai.
# example :
class Calculator:
    def add(self, a, b):
        """Return sum of a and b."""
        return a + b

calc = Calculator()
print(calc.add.__doc__)


# 15.👉⭐ static method docstring :
# Static method docstring bhi __doc__ me store hoti hai.
# example :
class MathHelper:
    @staticmethod
    def square(number):
        """Return square of number."""
        return number * number

print(MathHelper.square.__doc__)


# 16.👉⭐ class method docstring :
# Class method me docstring use kar sakte hain.
# example :
class User:
    @classmethod
    def create(cls):
        """Create a default user."""
        return cls()

print(User.create.__doc__)


# 17.👉⭐ property docstring :
# @property method ka docstring property documentation ban sakta hai.
# example :
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    @property
    def area(self):
        """Return rectangle area."""
        return self.length * self.width

print(Rectangle.area.__doc__)


# 18.👉⭐ nested function docstring :
# Nested function me bhi docstring ho sakti hai.
# example :
def outer():
    """Outer function."""

    def inner():
        """Inner helper function."""
        return "inner"

    return inner()

print(outer.__doc__)


# 19.👉⭐ generator function docstring :
# Generator function docstring me yielded values explain kar sakte hain.
# example :
def count_up_to(limit):
    """Yield numbers from 1 to limit."""
    count = 1
    while count <= limit:
        yield count
        count = count + 1

print(count_up_to.__doc__)


# 20.👉⭐ async function docstring :
# Async function me bhi docstring use hoti hai.
# example :
async def fetch_data():
    """Fetch data asynchronously."""
    return "data"

print(fetch_data.__doc__)


# 21.👉⭐ lambda docstring limitation :
# Lambda function ke liye normal docstring practical nahi hoti.
# Agar documentation chahiye to def function use karo.
# example :
square_lambda = lambda number: number * number
print(square_lambda.__doc__)


# 22.👉⭐ docstring vs comment :
# Comment developer ke liye code ke paas explanation hota hai.
# Docstring function/class/module documentation hoti hai aur __doc__ me available hoti hai.
# example :
def commented_function():
    """This is a docstring."""
    # This is a comment.
    return "Done"

print(commented_function.__doc__)


# 23.👉⭐ docstring indentation :
# Multi-line docstring indentation clean honi chahiye.
# Python tools indentation ko process kar sakte hain.
# example :
def indentation_example():
    """
    Clean indentation improves readability.
    """
    return True

print(indentation_example.__doc__)


# 24.👉⭐ inspect getdoc :
# inspect.getdoc() cleaned docstring return karta hai.
# example :
import inspect

def inspect_example():
    """
    This docstring will be cleaned.
    """
    return None

print(inspect.getdoc(inspect_example))


# 25.👉⭐ pydoc :
# pydoc Python documentation generate/show karne ke liye use ho sakta hai.
# command line me pydoc module/function docs show kar sakta hai.
# example :
# python -m pydoc module_name


# 26.👉⭐ Google style docstring :
# Google style me Args, Returns, Raises sections use hote hain.
# example :
def google_style(name, age):
    """
    Create student text.

    Args:
        name: Student name.
        age: Student age.

    Returns:
        Student description string.
    """
    return name + " " + str(age)

print(google_style("Alice", 20))


# 27.👉⭐ NumPy style docstring :
# NumPy style scientific projects me common hai.
# example :
def numpy_style(number):
    """
    Return double value.

    Parameters
    ----------
    number : int
        Input number.

    Returns
    -------
    int
        Double of number.
    """
    return number * 2

print(numpy_style(5))


# 28.👉⭐ reStructuredText style docstring :
# reST style Sphinx documentation me common hai.
# example :
def rest_style(a, b):
    """
    Add two numbers.

    :param a: first number
    :param b: second number
    :return: sum of numbers
    """
    return a + b

print(rest_style(10, 20))


# 29.👉⭐ docstring with type hints :
# Type hints ke sath docstring concise ho sakti hai.
# Type hints type batate hain, docstring behavior explain karti hai.
# example :
def typed_add(a: int, b: int) -> int:
    """Return sum of a and b."""
    return a + b

print(typed_add(10, 20))


# 30.👉⭐ decorator and docstring problem :
# Decorator wrapper original function ka docstring hide kar sakta hai.
# example :
def bad_decorator(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper

@bad_decorator
def original_function():
    """Original documentation."""
    return "Done"

print(original_function.__doc__)


# 31.👉⭐ preserving docstring with functools.wraps :
# functools.wraps original docstring aur metadata preserve karta hai.
# example :
from functools import wraps

def good_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper

@good_decorator
def documented_function():
    """Original documentation preserved."""
    return "Done"

print(documented_function.__doc__)


# 32.👉⭐ docstring should describe behavior :
# Docstring me function kya karta hai explain karo, kaise karta hai har baar zaroori nahi.
# example :
def calculate_area(length, width):
    """Return area of a rectangle."""
    return length * width

print(calculate_area(5, 3))


# 33.👉⭐ docstring should be concise :
# Simple function ke liye short docstring enough hoti hai.
# example :
def get_name():
    """Return user name."""
    return "Alice"

print(get_name())


# 34.👉⭐ docstring for complex function :
# Complex function me purpose, parameters, returns, errors, examples add kar sakte hain.
# example :
def find_student(students, name):
    """
    Find student by name.

    Args:
        students: List of student names.
        name: Name to search.

    Returns:
        Matching student name or None.
    """
    for student in students:
        if student == name:
            return student
    return None

print(find_student(["Alice", "Bob"], "Bob"))


# 35.👉⭐ common mistake: docstring not first statement :
# Docstring function body ki first statement honi chahiye.
# Agar pehle koi aur statement aa gaya to __doc__ None ho sakta hai.
# example :
def wrong_docstring():
    x = 10
    "This is not function docstring."
    return x

print(wrong_docstring.__doc__)


# 36.👉⭐ common mistake: too vague docstring :
# "This function runs" jaisi vague docstring helpful nahi hoti.
# Clear purpose likho.
# example :
def clear_docstring(number):
    """Return True if number is positive."""
    return number > 0

print(clear_docstring(5))


# 37.👉⭐ common mistake: outdated docstring :
# Function change ho jaye to docstring update karna zaroori hai.
# Outdated docstring code se zyada dangerous ho sakti hai.
# example :
def updated_function(a, b):
    """Return product of a and b."""
    return a * b

print(updated_function(5, 4))


# 38.👉⭐ when to use docstring :
# Public/reusable functions, classes, methods, modules me docstring use karo.
# example :
def public_function(value):
    """Return value converted to string."""
    return str(value)

print(public_function(10))


# 39.👉⭐ when comment is enough :
# Very small private helper me clear name ho to short comment ya no docstring enough ho sakta hai.
# example :
def _helper(value):
    return value * 2

print(_helper(5))


# 40.👉⭐ docstring best practice :
# Docstring clear, accurate, concise aur behavior-focused honi chahiye.
# example :
def best_practice(name):
    """Return normalized name in title case."""
    return name.strip().title()

print(best_practice(" alice "))


# 🔥 important notes :
# 1. Docstring documentation string hoti hai.
# 2. Function docstring function body ki first statement hoti hai.
# 3. Docstring usually triple double quotes me likhte hain.
# 4. Python docstring ko __doc__ attribute me store karta hai.
# 5. help() docstring show kar sakta hai.
# 6. inspect.getdoc() cleaned docstring return karta hai.
# 7. Module, class, method, function sabki docstring ho sakti hai.
# 8. One-line docstring simple functions ke liye enough hoti hai.
# 9. Multi-line docstring complex functions ke liye useful hoti hai.
# 10. Docstring me parameters, returns, raises, examples explain kar sakte hain.
# 11. Type hints type batate hain, docstring behavior explain karti hai.
# 12. Decorators docstring hide kar sakte hain.
# 13. functools.wraps original docstring preserve karta hai.
# 14. Lambda ke liye normal docstring practical nahi hoti.
# 15. Docstring behavior explain kare, implementation details nahi.
# 16. Docstring accurate aur updated honi chahiye.
# 17. Vague docstrings avoid karo.
# 18. Public/reusable functions me docstring useful hoti hai.
# 19. Private tiny helpers me clear naming kabhi enough hoti hai.
# 20. Best docstring concise, clear, and correct hoti hai.


# 👉 all topic names only :
# docstring
# function docstring
# docstring syntax
# __doc__ attribute
# help function
# one-line docstring
# multi-line docstring
# docstring for parameters
# docstring for return value
# docstring for raises
# docstring with examples
# module docstring
# class docstring
# method docstring
# static method docstring
# class method docstring
# property docstring
# nested function docstring
# generator function docstring
# async function docstring
# lambda docstring limitation
# docstring vs comment
# docstring indentation
# inspect getdoc
# pydoc
# Google style docstring
# NumPy style docstring
# reStructuredText style docstring
# docstring with type hints
# decorator and docstring problem
# preserving docstring with functools.wraps
# docstring should describe behavior
# docstring should be concise
# docstring for complex function
# common mistake: docstring not first statement
# common mistake: too vague docstring
# common mistake: outdated docstring
# when to use docstring
# when comment is enough
# docstring best practice
'''
