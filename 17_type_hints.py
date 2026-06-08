'''# 👉 type hints in python functions :
# In this topic we will learn type hints deeply, same notes structure as function call topic.
# Type hints function parameters aur return value ke expected types ko show karte hain.
# Type hints code readability, editor autocomplete, documentation, aur static checking me help karte hain.
# Python runtime par type hints ko strictly enforce nahi karta.
# Type hints optional hain, lekin large codebases me bahut useful hote hain.
#
# 👉 syntax of type hints :
# def function_name(parameter: type) -> return_type:
#     statements
#
# 👉 example of type hints by code :
def add(a: int, b: int) -> int:
    return a + b

print(add(10, 20))
#
# 👉 type/use of type hints :
# Type hints ko alag-alag situations me use kiya ja sakta hai:
# parameter type, return type, None return, default values, list, dict, tuple, set,
# union types, Optional/None, Any, Callable, Iterable, Generator, TypeVar,
# class/object types, forward references, decorators, higher-order functions,
# aur common mistakes jaise runtime enforcement expect karna, wrong collection syntax.


# 1.👉⭐ type hints :
# Type hints expected data type batate hain.
# example :
def square(number: int) -> int:
    return number * number

print(square(5))


# 2.👉⭐ parameter type hint :
# Parameter ke baad colon : laga kar type likhte hain.
# example :
def greet(name: str):
    print("Hello " + name)

greet("Alice")


# 3.👉⭐ return type hint :
# Function return type -> ke baad likha jata hai.
# example :
def get_name() -> str:
    return "Alice"

print(get_name())


# 4.👉⭐ type hint syntax :
# syntax :
# def function(parameter: type) -> return_type:
# example :
def multiply(a: int, b: int) -> int:
    return a * b

print(multiply(5, 4))


# 5.👉⭐ type hints are not enforced at runtime :
# Python type hints ko runtime par strictly check nahi karta.
# Static type checker/editor warning de sakta hai.
# example :
def add_numbers(a: int, b: int) -> int:
    return a + b

print(add_numbers(10, 20))
# print(add_numbers("10", "20"))            # Python run karega, lekin type hint ke against hai


# 6.👉⭐ function returning None :
# Agar function meaningful value return nahi karta to -> None use karo.
# example :
def show_message(message: str) -> None:
    print(message)

show_message("Hello")


# 7.👉⭐ default value with type hint :
# Default parameter ke sath type hint use kar sakte hain.
# example :
def greet_user(name: str, message: str = "Hello") -> str:
    return message + " " + name

print(greet_user("Alice"))


# 8.👉⭐ int type hint :
# Integer value ke liye int use hota hai.
# example :
def double(number: int) -> int:
    return number * 2

print(double(5))


# 9.👉⭐ float type hint :
# Decimal number ke liye float use hota hai.
# example :
def calculate_price(price: float, tax: float) -> float:
    return price + (price * tax)

print(calculate_price(100.0, 0.18))


# 10.👉⭐ str type hint :
# String ke liye str use hota hai.
# example :
def title_case(text: str) -> str:
    return text.title()

print(title_case("hello python"))


# 11.👉⭐ bool type hint :
# True/False ke liye bool use hota hai.
# example :
def is_even(number: int) -> bool:
    return number % 2 == 0

print(is_even(10))


# 12.👉⭐ list type hint :
# Python 3.9+ me list[int] syntax use kar sakte hain.
# example :
def total(numbers: list[int]) -> int:
    return sum(numbers)

print(total([1, 2, 3]))


# 13.👉⭐ dict type hint :
# Dictionary ke key aur value types specify kar sakte hain.
# example :
def show_age(student: dict[str, int]) -> int:
    return student["age"]

print(show_age({"age": 20}))


# 14.👉⭐ tuple type hint :
# Tuple fixed types ke liye tuple[type1, type2] use hota hai.
# example :
def get_student() -> tuple[str, int]:
    return "Alice", 20

print(get_student())


# 15.👉⭐ variable length tuple type hint :
# Same type ke multiple tuple values ke liye tuple[int, ...] use hota hai.
# example :
def sum_tuple(numbers: tuple[int, ...]) -> int:
    return sum(numbers)

print(sum_tuple((1, 2, 3)))


# 16.👉⭐ set type hint :
# Set ke item type specify kar sakte hain.
# example :
def unique(items: list[str]) -> set[str]:
    return set(items)

print(unique(["a", "b", "a"]))


# 17.👉⭐ union type hint :
# Python 3.10+ me | se union type likh sakte hain.
# example :
def show_id(value: int | str) -> str:
    return str(value)

print(show_id(10))
print(show_id("A10"))


# 18.👉⭐ None union type :
# Agar value None bhi ho sakti hai to type | None use kar sakte hain.
# example :
def find_name(names: list[str], target: str) -> str | None:
    for name in names:
        if name == target:
            return name
    return None

print(find_name(["Alice", "Bob"], "Bob"))


# 19.👉⭐ Optional type hint :
# Optional[str] ka matlab str ya None.
# Modern syntax str | None bhi use hota hai.
# example :
from typing import Optional

def get_nickname(name: str) -> Optional[str]:
    if name == "Alice":
        return "Ally"
    return None

print(get_nickname("Alice"))


# 20.👉⭐ Any type hint :
# Any ka matlab koi bhi type allowed.
# Any flexibility deta hai lekin type safety kam karta hai.
# example :
from typing import Any

def show_value(value: Any) -> None:
    print(value)

show_value(10)
show_value("Python")


# 21.👉⭐ Callable type hint :
# Function parameter ke liye Callable use hota hai.
# example :
from typing import Callable

def apply(func: Callable[[int], int], value: int) -> int:
    return func(value)

print(apply(lambda number: number * 2, 5))


# 22.👉⭐ Callable with multiple arguments :
# Callable[[arg1_type, arg2_type], return_type]
# example :
def calculate(func: Callable[[int, int], int], a: int, b: int) -> int:
    return func(a, b)

print(calculate(lambda x, y: x + y, 10, 20))


# 23.👉⭐ Iterable type hint :
# Iterable ka matlab jiske upar loop chal sakta hai.
# example :
from typing import Iterable

def print_items(items: Iterable[str]) -> None:
    for item in items:
        print(item)

print_items(["Pen", "Book"])


# 24.👉⭐ Iterator type hint :
# Iterator next values provide karta hai.
# example :
from typing import Iterator

def count_up_to(limit: int) -> Iterator[int]:
    count = 1
    while count <= limit:
        yield count
        count = count + 1

print(list(count_up_to(3)))


# 25.👉⭐ Generator type hint :
# Generator[yield_type, send_type, return_type]
# example :
from typing import Generator

def simple_generator() -> Generator[int, None, None]:
    yield 1
    yield 2

print(list(simple_generator()))


# 26.👉⭐ Sequence type hint :
# Sequence list/tuple jaise ordered collection ke liye use hota hai.
# example :
from typing import Sequence

def first_item(items: Sequence[str]) -> str:
    return items[0]

print(first_item(["A", "B"]))


# 27.👉⭐ Mapping type hint :
# Mapping dictionary-like read-only access ke liye use hota hai.
# example :
from typing import Mapping

def get_city(data: Mapping[str, str]) -> str:
    return data["city"]

print(get_city({"city": "Delhi"}))


# 28.👉⭐ TypeAlias :
# Complex type ko readable naam de sakte hain.
# example :
from typing import TypeAlias

StudentData: TypeAlias = dict[str, str | int]

def show_student(data: StudentData) -> StudentData:
    return data

print(show_student({"name": "Alice", "age": 20}))


# 29.👉⭐ Literal type hint :
# Literal specific allowed values specify karta hai.
# example :
from typing import Literal

def set_mode(mode: Literal["read", "write"]) -> str:
    return "Mode is " + mode

print(set_mode("read"))


# 30.👉⭐ Final type hint :
# Final indicate karta hai ki value reassign nahi honi chahiye.
# Static checker isko check kar sakta hai.
# example :
from typing import Final

PI: Final = 3.14159
print(PI)


# 31.👉⭐ TypeVar :
# TypeVar generic functions ke liye use hota hai.
# example :
from typing import TypeVar

T = TypeVar("T")

def first(items: list[T]) -> T:
    return items[0]

print(first([1, 2, 3]))
print(first(["A", "B"]))


# 32.👉⭐ generic function :
# Generic function different types ke sath type-safe tarike se kaam kar sakta hai.
# example :
def identity(value: T) -> T:
    return value

print(identity(10))
print(identity("Python"))


# 33.👉⭐ class type hint :
# Class ka naam type hint ke roop me use kar sakte hain.
# example :
class Student:
    def __init__(self, name: str):
        self.name = name

def show_student(student: Student) -> str:
    return student.name

print(show_student(Student("Alice")))


# 34.👉⭐ forward reference :
# Jab class/function type baad me define ho ya same class reference ho,
# string annotation use kar sakte hain.
# example :
class Node:
    def __init__(self, value: int, next_node: "Node | None" = None):
        self.value = value
        self.next_node = next_node

node = Node(10)
print(node.value)


# 35.👉⭐ self return type :
# Method current object return kare to class name ya Self use kar sakte hain.
# example :
from typing import Self

class Builder:
    def set_name(self, name: str) -> Self:
        self.name = name
        return self

builder = Builder().set_name("Alice")
print(builder.name)


# 36.👉⭐ Protocol type hint :
# Protocol structural typing ke liye use hota hai.
# Agar object required methods rakhta hai to compatible ho sakta hai.
# example :
from typing import Protocol

class Printable(Protocol):
    def print_data(self) -> None:
        ...

def print_object(obj: Printable) -> None:
    obj.print_data()


# 37.👉⭐ overload type hint :
# overload multiple call signatures define karne ke liye use hota hai.
# Runtime implementation single hoti hai.
# example :
from typing import overload

@overload
def parse(value: int) -> int:
    ...

@overload
def parse(value: str) -> str:
    ...

def parse(value):
    return value

print(parse(10))
print(parse("Python"))


# 38.👉⭐ *args type hint :
# *args: int ka matlab each positional arg int expected hai.
# example :
def total_args(*numbers: int) -> int:
    return sum(numbers)

print(total_args(1, 2, 3))


# 39.👉⭐ **kwargs type hint :
# **kwargs: str ka matlab each keyword value str expected hai.
# example :
def show_kwargs(**details: str) -> None:
    print(details)

show_kwargs(name="Alice", course="Python")


# 40.👉⭐ lambda and type hints :
# Lambda me full annotation syntax practical nahi hoti.
# Type hints chahiye to def function better hai.
# example :
def double_typed(number: int) -> int:
    return number * 2

print(double_typed(5))


# 41.👉⭐ decorator type hint basic :
# Decorator me Callable type hint use kar sakte hain.
# example :
def simple_decorator(func: Callable[..., Any]) -> Callable[..., Any]:
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        return func(*args, **kwargs)

    return wrapper


# 42.👉⭐ type hint with docstring :
# Type hints type batate hain, docstring behavior explain karti hai.
# example :
def area(length: float, width: float) -> float:
    """Return rectangle area."""
    return length * width

print(area(5.0, 3.0))


# 43.👉⭐ __annotations__ :
# Function annotations __annotations__ dictionary me store hoti hain.
# example :
def annotated(a: int, b: str) -> str:
    return b * a

print(annotated.__annotations__)


# 44.👉⭐ runtime validation with isinstance :
# Type hints runtime validation nahi karte.
# Runtime check chahiye to isinstance ya validation code likho.
# example :
def safe_double(number: int) -> int:
    if not isinstance(number, int):
        raise TypeError("number must be int")
    return number * 2

print(safe_double(5))


# 45.👉⭐ mypy static checker :
# mypy jaise tools type hints ko statically check kar sakte hain.
# example command :
# mypy file.py


# 46.👉⭐ IDE support :
# Type hints editor autocomplete, warnings, and documentation improve karte hain.
# example :
def get_length(text: str) -> int:
    return len(text)

print(get_length("Python"))


# 47.👉⭐ common mistake: expecting runtime enforcement :
# Type hints by default runtime par error nahi dete.
# example :
def echo(value: int) -> int:
    return value

print(echo(10))


# 48.👉⭐ common mistake: using list without item type :
# list ke andar kis type ke items expected hain, specify karna better hai.
# Better: list[int] instead of only list.
# example :
def total_list(numbers: list[int]) -> int:
    return sum(numbers)

print(total_list([1, 2, 3]))


# 49.👉⭐ common mistake: wrong return type hint :
# Return type hint actual returned value se match hona chahiye.
# example :
def correct_return() -> str:
    return "Python"

print(correct_return())


# 50.👉⭐ when to use type hints :
# Public functions, libraries, large projects, complex data structures me type hints useful hote hain.
# example :
def create_user(name: str, age: int) -> dict[str, str | int]:
    return {"name": name, "age": age}

print(create_user("Alice", 20))


# 51.👉⭐ when not to overdo type hints :
# Very small learning scripts me excessive complex hints readability kam kar sakte hain.
# Simple hints enough rakho.
# example :
def simple(name: str) -> str:
    return "Hello " + name

print(simple("Alice"))


# 52.👉⭐ type hints best practice :
# Hints accurate, simple, readable rakho.
# Any ka unnecessary use avoid karo.
# example :
def normalize_names(names: list[str]) -> list[str]:
    return [name.strip().title() for name in names]

print(normalize_names([" alice ", " bob "]))


# 🔥 important notes :
# 1. Type hints expected parameter aur return types batate hain.
# 2. Syntax: parameter: type aur -> return_type.
# 3. Type hints optional hain.
# 4. Python runtime par type hints strictly enforce nahi karta.
# 5. Static checkers jaise mypy type hints check kar sakte hain.
# 6. Type hints IDE autocomplete aur readability improve karte hain.
# 7. No return value ke liye -> None use karo.
# 8. Collections ke liye list[int], dict[str, int], tuple[str, int] use kar sakte hain.
# 9. Union ke liye Python 3.10+ me | syntax use hota hai.
# 10. Optional[T] ka matlab T ya None hota hai.
# 11. Any flexibility deta hai lekin type safety kam karta hai.
# 12. Callable function parameters ke liye useful hai.
# 13. Iterable/Iterator/Generator iteration ke hints ke liye useful hain.
# 14. TypeVar generic functions ke liye use hota hai.
# 15. Class names type hints me use ho sakte hain.
# 16. Forward reference string annotation se ho sakta hai.
# 17. __annotations__ annotations dictionary store karta hai.
# 18. Runtime validation chahiye to isinstance/custom checks likho.
# 19. Type hints aur docstrings dono alag kaam karte hain.
# 20. Type hints simple, accurate aur readable rakho.


# 👉 all topic names only :
# type hints
# parameter type hint
# return type hint
# type hint syntax
# type hints are not enforced at runtime
# function returning None
# default value with type hint
# int type hint
# float type hint
# str type hint
# bool type hint
# list type hint
# dict type hint
# tuple type hint
# variable length tuple type hint
# set type hint
# union type hint
# None union type
# Optional type hint
# Any type hint
# Callable type hint
# Callable with multiple arguments
# Iterable type hint
# Iterator type hint
# Generator type hint
# Sequence type hint
# Mapping type hint
# TypeAlias
# Literal type hint
# Final type hint
# TypeVar
# generic function
# class type hint
# forward reference
# self return type
# Protocol type hint
# overload type hint
# *args type hint
# **kwargs type hint
# lambda and type hints
# decorator type hint basic
# type hint with docstring
# __annotations__
# runtime validation with isinstance
# mypy static checker
# IDE support
# common mistake: expecting runtime enforcement
# common mistake: using list without item type
# common mistake: wrong return type hint
# when to use type hints
# when not to overdo type hints
# type hints best practice
'''
