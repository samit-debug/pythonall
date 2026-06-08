'''# 👉 generator function in python :
# In this topic we will learn generator function deeply, same notes structure as function call topic.
# Generator function special function hota hai jo values one by one produce karta hai.
# Generator function me return ki jagah yield keyword use hota hai.
# yield function execution ko pause karta hai aur value caller ko deta hai.
# Next value request hone par function wahi se resume hota hai jaha pause hua tha.
# Generator memory efficient hota hai kyunki sari values ek sath memory me store nahi karta.
#
# 👉 syntax of generator function :
# def generator_name():
#     yield value
#
# 👉 example of generator function by code :
def count_up_to_three():
    yield 1
    yield 2
    yield 3

for number in count_up_to_three():
    print(number)
#
# 👉 type/use of generator function :
# Generator function ko alag-alag situations me use kiya ja sakta hai:
# one by one values produce karna, lazy evaluation, memory efficient iteration,
# large data processing, infinite sequences, file-like streaming, pipelines,
# yield from, recursive generator, generator expression, next(), StopIteration,
# send(), close(), throw(), generator return value, async generator intro,
# aur common mistakes jaise generator ko reuse karna, yield vs return confusion.


# 1.👉⭐ generator function :
# Generator function wo function hai jisme yield keyword hota hai.
# Function call karne par ye generator object return karta hai.
# example :
def simple_generator():
    yield "Python"

gen = simple_generator()
print(gen)


# 2.👉⭐ yield keyword :
# yield value ko caller ko deta hai aur function execution pause kar deta hai.
# example :
def numbers():
    yield 10
    yield 20

for number in numbers():
    print(number)


# 3.👉⭐ generator object :
# Generator function call karne par code immediately execute nahi hota.
# Ye generator object return karta hai.
# example :
def demo_generator():
    print("Inside generator")
    yield 1

gen = demo_generator()
print("Generator created")
print(next(gen))


# 4.👉⭐ generator with for loop :
# Generator ko for loop se iterate kar sakte hain.
# example :
def count_three():
    yield 1
    yield 2
    yield 3

for value in count_three():
    print(value)


# 5.👉⭐ generator with next :
# next() generator se next value nikalta hai.
# example :
def letters():
    yield "A"
    yield "B"

gen = letters()
print(next(gen))
print(next(gen))


# 6.👉⭐ StopIteration :
# Generator ki values khatam hone par next() StopIteration raise karta hai.
# example :
def one_value():
    yield 100

gen = one_value()
print(next(gen))
# print(next(gen))                          # wrong, StopIteration


# 7.👉⭐ yield pauses function :
# yield ke baad function pause hota hai.
# next call par yield ke baad se resume hota hai.
# example :
def pause_example():
    print("Before first yield")
    yield 1
    print("Before second yield")
    yield 2

gen = pause_example()
print(next(gen))
print(next(gen))


# 8.👉⭐ generator remembers state :
# Generator apne local variables aur execution point remember rakhta hai.
# example :
def counter():
    count = 1
    yield count
    count = count + 1
    yield count

gen = counter()
print(next(gen))
print(next(gen))


# 9.👉⭐ multiple yield statements :
# Generator me multiple yield statements ho sakte hain.
# example :
def colors():
    yield "red"
    yield "green"
    yield "blue"

for color in colors():
    print(color)


# 10.👉⭐ generator with loop :
# yield ko loop ke andar use karke multiple values produce kar sakte hain.
# example :
def count_up_to(limit):
    count = 1
    while count <= limit:
        yield count
        count = count + 1

for number in count_up_to(5):
    print(number)


# 11.👉⭐ yield vs return :
# yield value produce karta hai aur function pause karta hai.
# return function/generator ko stop karta hai.
# example :
def yield_return_example():
    yield 1
    return
    yield 2

for value in yield_return_example():
    print(value)


# 12.👉⭐ return in generator :
# Generator me return generator ko stop karta hai.
# for loop return value show nahi karta.
# example :
def generator_return():
    yield 1
    return

for value in generator_return():
    print(value)


# 13.👉⭐ generator return value :
# Generator return value StopIteration ke value attribute me mil sakti hai.
# Advanced concept hai.
# example :
def generator_with_return():
    yield 1
    return "Finished"

gen = generator_with_return()
print(next(gen))
try:
    next(gen)
except StopIteration as error:
    print(error.value)


# 14.👉⭐ generator is iterator :
# Generator object iterator hota hai.
# Isme __iter__() aur __next__() methods hote hain.
# example :
gen = count_up_to(2)
print(iter(gen) is gen)
print(next(gen))


# 15.👉⭐ iterator protocol :
# Iterator protocol me __iter__() aur __next__() methods hote hain.
# Generator automatically iterator protocol follow karta hai.
# example :
gen = count_up_to(2)
print(hasattr(gen, "__iter__"))
print(hasattr(gen, "__next__"))


# 16.👉⭐ generator is lazy :
# Generator values tab banata hai jab request hoti hai.
# Isko lazy evaluation bolte hain.
# example :
def lazy_numbers():
    print("Generating 1")
    yield 1
    print("Generating 2")
    yield 2

gen = lazy_numbers()
print("Before next")
print(next(gen))


# 17.👉⭐ memory efficient generator :
# Generator sari values ek sath list me store nahi karta.
# Large data ke liye memory efficient hota hai.
# example :
def large_range(limit):
    number = 0
    while number < limit:
        yield number
        number = number + 1

for value in large_range(3):
    print(value)


# 18.👉⭐ generator vs list :
# List sari values memory me store karti hai.
# Generator values one by one produce karta hai.
# example :
numbers_list = [number * number for number in range(5)]
numbers_gen = (number * number for number in range(5))
print(numbers_list)
print(numbers_gen)


# 19.👉⭐ generator expression :
# Generator expression list comprehension jaisa hota hai,
# lekin square brackets ki jagah parentheses use hote hain.
# example :
squares = (number * number for number in range(5))
for square in squares:
    print(square)


# 20.👉⭐ generator expression vs generator function :
# Generator expression short/simple generator ke liye useful hai.
# Generator function complex logic ke liye better hai.
# example :
gen_expr = (number + 1 for number in range(3))
print(list(gen_expr))


# 21.👉⭐ converting generator to list :
# list() generator ki sari remaining values consume karke list bana deta hai.
# example :
gen = count_up_to(3)
print(list(gen))


# 22.👉⭐ generator can be consumed once :
# Generator once consumed ho jata hai.
# Dobara iterate karne par values nahi milti.
# example :
gen = count_up_to(3)
print(list(gen))
print(list(gen))                            # empty, generator already consumed


# 23.👉⭐ create new generator for reuse :
# Reuse ke liye generator function ko dobara call karke new generator banao.
# example :
print(list(count_up_to(3)))
print(list(count_up_to(3)))


# 24.👉⭐ infinite generator :
# Infinite generator endless values produce kar sakta hai.
# Isko break/limit ke sath use karna chahiye.
# example :
def infinite_numbers():
    number = 1
    while True:
        yield number
        number = number + 1

gen = infinite_numbers()
print(next(gen))
print(next(gen))
print(next(gen))


# 25.👉⭐ finite use of infinite generator :
# Infinite generator ko for loop me break ke sath use kar sakte hain.
# example :
for number in infinite_numbers():
    if number > 3:
        break
    print(number)


# 26.👉⭐ generator pipeline :
# Generators ko chain karke pipeline bana sakte hain.
# example :
def generate_numbers(limit):
    for number in range(limit):
        yield number

def square_numbers(numbers):
    for number in numbers:
        yield number * number

for value in square_numbers(generate_numbers(4)):
    print(value)


# 27.👉⭐ filtering with generator :
# Generator condition ke according values yield kar sakta hai.
# example :
def even_numbers(numbers):
    for number in numbers:
        if number % 2 == 0:
            yield number

print(list(even_numbers([1, 2, 3, 4, 5, 6])))


# 28.👉⭐ mapping with generator :
# Generator input values transform karke yield kar sakta hai.
# example :
def double_numbers(numbers):
    for number in numbers:
        yield number * 2

print(list(double_numbers([1, 2, 3])))


# 29.👉⭐ yield from :
# yield from dusre iterable/generator ki values directly yield karta hai.
# example :
def combined():
    yield from [1, 2, 3]
    yield from [4, 5]

print(list(combined()))


# 30.👉⭐ yield from another generator :
# Ek generator dusre generator se values yield kar sakta hai.
# example :
def first_generator():
    yield 1
    yield 2

def second_generator():
    yield from first_generator()
    yield 3

print(list(second_generator()))


# 31.👉⭐ recursive generator :
# Recursive generator nested data ko process kar sakta hai.
# example :
def flatten(items):
    for item in items:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item

print(list(flatten([1, [2, 3], [4, [5]]])))


# 32.👉⭐ generator with function parameters :
# Generator function normal parameters accept kar sakta hai.
# example :
def repeat_value(value, times):
    for _ in range(times):
        yield value

print(list(repeat_value("Hi", 3)))


# 33.👉⭐ generator with default parameter :
# Generator function default parameters use kar sakta hai.
# example :
def count_with_step(limit, step=1):
    number = 0
    while number <= limit:
        yield number
        number = number + step

print(list(count_with_step(5, step=2)))


# 34.👉⭐ generator with *args :
# Generator function *args receive kar sakta hai.
# example :
def yield_args(*args):
    for item in args:
        yield item

print(list(yield_args("A", "B", "C")))


# 35.👉⭐ generator with **kwargs :
# Generator function **kwargs receive kar sakta hai.
# example :
def yield_kwargs(**kwargs):
    for key, value in kwargs.items():
        yield key, value

print(list(yield_kwargs(name="Alice", age=20)))


# 36.👉⭐ generator with try finally :
# Generator close hone par finally block run ho sakta hai.
# example :
def managed_generator():
    try:
        yield 1
        yield 2
    finally:
        print("Generator closed")

gen = managed_generator()
print(next(gen))
gen.close()


# 37.👉⭐ generator close method :
# close() generator ko close karta hai.
# example :
def simple_count():
    yield 1
    yield 2

gen = simple_count()
print(next(gen))
gen.close()


# 38.👉⭐ generator send method :
# send() generator ko value bhej sakta hai.
# Generator ke andar yield expression value receive kar sakta hai.
# advanced example :
def echo():
    received = yield "Ready"
    yield "Received: " + received

gen = echo()
print(next(gen))
print(gen.send("Hello"))


# 39.👉⭐ generator throw method :
# throw() generator ke andar exception throw kar sakta hai.
# advanced example :
def handle_error():
    try:
        yield 1
    except ValueError:
        yield "Error handled"

gen = handle_error()
print(next(gen))
print(gen.throw(ValueError))


# 40.👉⭐ generator with exception handling :
# Generator try/except use kar sakta hai.
# example :
def safe_values(values):
    for value in values:
        try:
            yield int(value)
        except ValueError:
            yield None

print(list(safe_values(["10", "abc", "20"])))


# 41.👉⭐ generator in class method :
# Method generator function ho sakta hai.
# example :
class NumberBox:
    def __init__(self, numbers):
        self.numbers = numbers

    def even_numbers(self):
        for number in self.numbers:
            if number % 2 == 0:
                yield number

box = NumberBox([1, 2, 3, 4])
print(list(box.even_numbers()))


# 42.👉⭐ generator with decorator :
# Decorator generator function ko wrap kar sakta hai.
# example :
def generator_logger(func):
    def wrapper(*args, **kwargs):
        print("Start generator")
        yield from func(*args, **kwargs)
        print("End generator")

    return wrapper

@generator_logger
def generate_three():
    yield 1
    yield 2
    yield 3

for value in generate_three():
    print(value)


# 43.👉⭐ generator with type hints :
# Generator type hints ke liye typing.Generator use ho sakta hai.
# example :
from typing import Generator

def typed_generator() -> Generator[int, None, None]:
    yield 1
    yield 2

print(list(typed_generator()))


# 44.👉⭐ Iterable type hint for generator :
# Agar sirf iteration important hai, Iterable type hint use kar sakte hain.
# example :
from typing import Iterable

def get_numbers() -> Iterable[int]:
    yield 1
    yield 2

print(list(get_numbers()))


# 45.👉⭐ generator and enumerate :
# Generator ko enumerate ke sath use kar sakte hain.
# example :
for index, value in enumerate(count_up_to(3), start=1):
    print(index, value)


# 46.👉⭐ generator and zip :
# Generator ko zip ke sath combine kar sakte hain.
# example :
letters = (letter for letter in ["A", "B", "C"])
numbers = count_up_to(3)
print(list(zip(letters, numbers)))


# 47.👉⭐ generator and any :
# any() generator expression ke sath lazy condition check kar sakta hai.
# example :
numbers = [1, 3, 5, 8]
print(any(number % 2 == 0 for number in numbers))


# 48.👉⭐ generator and all :
# all() generator expression ke sath lazy validation kar sakta hai.
# example :
numbers = [2, 4, 6]
print(all(number % 2 == 0 for number in numbers))


# 49.👉⭐ generator and sum :
# sum() generator expression consume karke total calculate kar sakta hai.
# example :
print(sum(number * number for number in range(5)))


# 50.👉⭐ async generator intro :
# Async generator async def ke andar yield use karta hai.
# Isko async for se iterate karte hain.
# example :
import asyncio

async def async_count():
    for number in range(1, 4):
        yield number

async def main():
    async for number in async_count():
        print(number)

asyncio.run(main())


# 51.👉⭐ generator cannot use return value in async generator :
# Async generator me value ke sath return allowed nahi hota.
# Bare return allowed ho sakta hai.
# example commented :
# async def wrong_async_generator():
#     yield 1
#     return 10                              # wrong


# 52.👉⭐ common mistake: expecting generator to run immediately :
# Generator function call karne se body immediately run nahi hoti.
# next() ya loop se run hoti hai.
# example :
def lazy_demo():
    print("Running")
    yield 1

gen = lazy_demo()
print("Not running yet")
print(next(gen))


# 53.👉⭐ common mistake: reusing consumed generator :
# Consumed generator dobara values nahi deta.
# example :
gen = count_up_to(2)
for value in gen:
    print(value)
for value in gen:
    print(value)                            # no output


# 54.👉⭐ common mistake: using return instead of yield :
# return function ko stop karta hai.
# yield value generate karta hai.
# example :
def wrong_generator():
    return [1, 2, 3]

print(wrong_generator())


# 55.👉⭐ common mistake: infinite generator without break :
# Infinite generator ko limit/break ke bina use karna endless loop create karega.
# example :
gen = infinite_numbers()
for number in gen:
    print(number)
    if number == 3:
        break


# 56.👉⭐ when to use generator :
# Jab values one by one process karni ho, large data ho,
# ya lazy pipeline chahiye ho, generator useful hota hai.
# example :
def process_items(items):
    for item in items:
        yield item.strip().title()

print(list(process_items([" alice ", " bob "])))


# 57.👉⭐ when not to use generator :
# Agar same data multiple times access karna hai ya random indexing chahiye,
# list better ho sakti hai.
# example :
values = list(count_up_to(3))
print(values[0])
print(values[1])


# 58.👉⭐ generator best practice :
# Generator ko simple rakho, clear yield points rakho, aur infinite generator me stop condition caller ko clear rakho.
# example :
def clean_numbers(numbers):
    for number in numbers:
        if number >= 0:
            yield number

print(list(clean_numbers([1, -2, 3])))


# 🔥 important notes :
# 1. Generator function me yield keyword hota hai.
# 2. Generator function call karne par generator object return hota hai.
# 3. Generator body immediately execute nahi hoti.
# 4. next() ya for loop generator ko execute karta hai.
# 5. yield value return karta hai aur function pause karta hai.
# 6. Next value request hone par generator wahi se resume hota hai.
# 7. Generator apni local state remember rakhta hai.
# 8. Values khatam hone par StopIteration raise hota hai.
# 9. for loop StopIteration ko automatically handle karta hai.
# 10. return generator ko stop karta hai.
# 11. Generator return value StopIteration.value me mil sakti hai.
# 12. Generator lazy evaluation karta hai.
# 13. Generator memory efficient hota hai.
# 14. Generator once consumed hota hai, reuse ke liye new generator banao.
# 15. Generator expression parentheses se banta hai.
# 16. yield from nested iterable/generator ki values forward karta hai.
# 17. Infinite generator ko break/limit ke sath use karo.
# 18. send(), close(), throw() advanced generator methods hain.
# 19. Async generator ko async for se iterate karte hain.
# 20. Large data, streams, pipelines ke liye generator useful hai.


# 👉 all topic names only :
# generator function
# yield keyword
# generator object
# generator with for loop
# generator with next
# StopIteration
# yield pauses function
# generator remembers state
# multiple yield statements
# generator with loop
# yield vs return
# return in generator
# generator return value
# generator is iterator
# iterator protocol
# generator is lazy
# memory efficient generator
# generator vs list
# generator expression
# generator expression vs generator function
# converting generator to list
# generator can be consumed once
# create new generator for reuse
# infinite generator
# finite use of infinite generator
# generator pipeline
# filtering with generator
# mapping with generator
# yield from
# yield from another generator
# recursive generator
# generator with function parameters
# generator with default parameter
# generator with *args
# generator with **kwargs
# generator with try finally
# generator close method
# generator send method
# generator throw method
# generator with exception handling
# generator in class method
# generator with decorator
# generator with type hints
# Iterable type hint for generator
# generator and enumerate
# generator and zip
# generator and any
# generator and all
# generator and sum
# async generator intro
# generator cannot use return value in async generator
# common mistake: expecting generator to run immediately
# common mistake: reusing consumed generator
# common mistake: using return instead of yield
# common mistake: infinite generator without break
# when to use generator
# when not to use generator
# generator best practice
'''
