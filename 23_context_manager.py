'''# 👉 context manager in python functions :
# In this topic we will learn context manager deeply, same notes structure as function call topic.
# Context manager resource setup aur cleanup manage karta hai.
# Python me with statement context manager ke sath use hota hai.
# File open/close, lock acquire/release, database connection, temporary setup jaise kaam me useful hota hai.
# Context manager __enter__ aur __exit__ methods se ban sakta hai.
#
# 👉 syntax of context manager :
# class ContextManager:
#     def __enter__(self):
#         return resource
#
#     def __exit__(self, exc_type, exc_value, traceback):
#         cleanup
#
# with ContextManager() as resource:
#     statements
#
# 👉 example of context manager by code :
class SimpleContext:
    def __enter__(self):
        print("Enter")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Exit")

with SimpleContext():
    print("Inside with")
#
# 👉 type/use of context manager :
# Context managers ko alag-alag situations me use kiya ja sakta hai:
# with statement, file handling, class-based context manager, __enter__, __exit__,
# exception handling, suppressing exceptions, contextlib.contextmanager,
# nested context managers, ExitStack, async context manager, decorator use,
# aur common mistakes jaise cleanup bhoolna, wrong __exit__ return.


# 1.👉⭐ context manager :
# Context manager setup aur cleanup ko automatic banata hai.
# example :
class DemoContext:
    def __enter__(self):
        print("Setup")

    def __exit__(self, exc_type, exc_value, traceback):
        print("Cleanup")

with DemoContext():
    print("Work")


# 2.👉⭐ with statement :
# with statement context manager ko enter aur exit automatically call karta hai.
# example :
with DemoContext():
    print("Using context")


# 3.👉⭐ __enter__ method :
# __enter__ with block start hone par call hota hai.
# Jo value return hoti hai wo as variable me mil sakti hai.
# example :
class EnterExample:
    def __enter__(self):
        return "Resource"

    def __exit__(self, exc_type, exc_value, traceback):
        pass

with EnterExample() as resource:
    print(resource)


# 4.👉⭐ __exit__ method :
# __exit__ with block end hone par call hota hai.
# Exception aaye tab bhi __exit__ call hota hai.
# example :
class ExitExample:
    def __enter__(self):
        print("Enter")

    def __exit__(self, exc_type, exc_value, traceback):
        print("Exit")

with ExitExample():
    print("Inside")


# 5.👉⭐ context manager with as :
# as keyword __enter__ return value ko variable me store karta hai.
# example :
class MessageContext:
    def __enter__(self):
        return "Hello"

    def __exit__(self, exc_type, exc_value, traceback):
        pass

with MessageContext() as message:
    print(message)


# 6.👉⭐ file context manager :
# open() context manager return karta hai.
# with file ko automatically close karta hai.
# example commented :
# with open("example.txt", "w") as file:
#     file.write("Hello")


# 7.👉⭐ cleanup even with error :
# Error aaye tab bhi __exit__ cleanup ke liye call hota hai.
# example :
class ErrorContext:
    def __enter__(self):
        print("Enter")

    def __exit__(self, exc_type, exc_value, traceback):
        print("Exit after error or normal")

try:
    with ErrorContext():
        raise ValueError("demo")
except ValueError:
    print("Handled outside")


# 8.👉⭐ __exit__ parameters :
# __exit__(exc_type, exc_value, traceback) exception information receive karta hai.
# Normal exit par ye None hote hain.
# example :
class ExceptionInfo:
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print(exc_type)
        print(exc_value)

with ExceptionInfo():
    print("No error")


# 9.👉⭐ suppressing exception :
# Agar __exit__ True return kare to exception suppress ho sakta hai.
# example :
class SuppressValueError:
    def __enter__(self):
        pass

    def __exit__(self, exc_type, exc_value, traceback):
        return exc_type is ValueError

with SuppressValueError():
    raise ValueError("This will be suppressed")

print("Continued")


# 10.👉⭐ not suppressing exception :
# __exit__ False/None return kare to exception propagate hota hai.
# example :
class NoSuppress:
    def __enter__(self):
        pass

    def __exit__(self, exc_type, exc_value, traceback):
        return False

try:
    with NoSuppress():
        raise ValueError("not suppressed")
except ValueError:
    print("Exception propagated")


# 11.👉⭐ contextlib.contextmanager :
# contextlib.contextmanager decorator generator function ko context manager banata hai.
# example :
from contextlib import contextmanager

@contextmanager
def simple_context():
    print("Enter")
    try:
        yield "Resource"
    finally:
        print("Exit")

with simple_context() as resource:
    print(resource)


# 12.👉⭐ yield in contextmanager :
# contextmanager me yield se with block ko value milti hai.
# yield ke pehle setup, yield ke baad cleanup.
# example :
@contextmanager
def managed_value():
    print("Setup")
    yield 10
    print("Cleanup")

with managed_value() as value:
    print(value)


# 13.👉⭐ contextmanager with try finally :
# Cleanup guarantee karne ke liye try/finally use karo.
# example :
@contextmanager
def safe_context():
    print("Start")
    try:
        yield
    finally:
        print("End")

with safe_context():
    print("Working")


# 14.👉⭐ contextmanager with exception handling :
# Generator-based context manager exception handle kar sakta hai.
# example :
@contextmanager
def handle_error():
    try:
        yield
    except ValueError:
        print("ValueError handled")

with handle_error():
    raise ValueError("demo")


# 15.👉⭐ nested context managers :
# Multiple context managers ek hi with me use ho sakte hain.
# example :
with simple_context() as first, managed_value() as second:
    print(first, second)


# 16.👉⭐ contextlib.suppress :
# suppress specified exception ko ignore kar sakta hai.
# example :
from contextlib import suppress

with suppress(ValueError):
    int("abc")

print("Suppressed")


# 17.👉⭐ contextlib.nullcontext :
# nullcontext no-op context manager hota hai.
# Conditional context ke liye useful hai.
# example :
from contextlib import nullcontext

with nullcontext("value") as value:
    print(value)


# 18.👉⭐ contextlib.ExitStack :
# ExitStack dynamic multiple context managers manage kar sakta hai.
# example :
from contextlib import ExitStack

with ExitStack() as stack:
    stack.enter_context(simple_context())
    print("Inside ExitStack")


# 19.👉⭐ context manager as decorator :
# contextmanager-created object ContextDecorator behavior support kar sakta hai.
# Simple function decorator ke liye contextlib.ContextDecorator use ho sakta hai.
# example :
from contextlib import ContextDecorator

class PrintContext(ContextDecorator):
    def __enter__(self):
        print("Enter decorator context")

    def __exit__(self, exc_type, exc_value, traceback):
        print("Exit decorator context")

@PrintContext()
def decorated_function():
    print("Function body")

decorated_function()


# 20.👉⭐ async context manager :
# Async context manager __aenter__ aur __aexit__ use karta hai.
# async with ke sath use hota hai.
# example :
import asyncio

class AsyncContext:
    async def __aenter__(self):
        print("Async enter")
        return self

    async def __aexit__(self, exc_type, exc_value, traceback):
        print("Async exit")

async def main():
    async with AsyncContext():
        print("Async inside")

asyncio.run(main())


# 21.👉⭐ asynccontextmanager :
# contextlib.asynccontextmanager async generator ko async context manager banata hai.
# example :
from contextlib import asynccontextmanager

@asynccontextmanager
async def async_context():
    print("Async setup")
    try:
        yield "async resource"
    finally:
        print("Async cleanup")

async def async_context_main():
    async with async_context() as resource:
        print(resource)

asyncio.run(async_context_main())


# 22.👉⭐ context manager for timer :
# Context manager timing measure kar sakta hai.
# example :
import time

class Timer:
    def __enter__(self):
        self.start = time.time()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.end = time.time()
        print("Time:", self.end - self.start)

with Timer():
    time.sleep(0.05)


# 23.👉⭐ context manager for temporary state :
# Context manager temporary state set karke cleanup kar sakta hai.
# example :
class TemporaryValue:
    def __init__(self, obj, attr, value):
        self.obj = obj
        self.attr = attr
        self.value = value

    def __enter__(self):
        self.old_value = getattr(self.obj, self.attr)
        setattr(self.obj, self.attr, self.value)

    def __exit__(self, exc_type, exc_value, traceback):
        setattr(self.obj, self.attr, self.old_value)

class Config:
    mode = "normal"

with TemporaryValue(Config, "mode", "debug"):
    print(Config.mode)
print(Config.mode)


# 24.👉⭐ common mistake: missing __exit__ :
# Class-based context manager me __enter__ aur __exit__ dono chahiye.
# example commented :
# class WrongContext:
#     def __enter__(self):
#         pass
# with WrongContext():
#     pass                                  # wrong, __exit__ missing


# 25.👉⭐ common mistake: wrong __exit__ return :
# __exit__ True exception suppress karta hai.
# Galti se True return karne se errors hide ho sakte hain.
# example :
class CarefulContext:
    def __enter__(self):
        pass

    def __exit__(self, exc_type, exc_value, traceback):
        return False


# 26.👉⭐ common mistake: no finally in contextmanager :
# Generator-based context manager me cleanup ke liye try/finally important hai.
# example :
@contextmanager
def good_cleanup():
    print("setup")
    try:
        yield
    finally:
        print("cleanup")

with good_cleanup():
    print("work")


# 27.👉⭐ when to use context manager :
# Resource setup/cleanup pair ho to context manager useful hai.
# example :
with Timer():
    sum([1, 2, 3])


# 28.👉⭐ when not to use context manager :
# Agar setup/cleanup ki need nahi hai, normal function simpler ho sakta hai.
# example :
def add(a, b):
    return a + b

print(add(10, 20))


# 29.👉⭐ context manager best practice :
# __exit__ cleanup reliable rakho, exceptions intentionally suppress karo,
# aur contextmanager me try/finally use karo.
# example :
@contextmanager
def best_context():
    print("open")
    try:
        yield
    finally:
        print("close")

with best_context():
    print("use")


# 🔥 important notes :
# 1. Context manager setup aur cleanup manage karta hai.
# 2. with statement context manager ke sath use hota hai.
# 3. __enter__ with block start par call hota hai.
# 4. __exit__ with block end par call hota hai.
# 5. __enter__ return value as variable me mil sakti hai.
# 6. __exit__ exception information receive karta hai.
# 7. __exit__ True return kare to exception suppress hota hai.
# 8. File handling me with automatic close karta hai.
# 9. contextlib.contextmanager generator function ko context manager banata hai.
# 10. contextmanager me yield ke pehle setup, baad me cleanup hota hai.
# 11. Cleanup ke liye try/finally important hai.
# 12. contextlib.suppress exceptions suppress kar sakta hai.
# 13. ExitStack dynamic context managers manage karta hai.
# 14. Async context manager __aenter__/__aexit__ use karta hai.
# 15. asynccontextmanager async generator ko async context manager banata hai.
# 16. Context manager resource safety ke liye useful hai.


# 👉 all topic names only :
# context manager
# with statement
# __enter__ method
# __exit__ method
# context manager with as
# file context manager
# cleanup even with error
# __exit__ parameters
# suppressing exception
# not suppressing exception
# contextlib.contextmanager
# yield in contextmanager
# contextmanager with try finally
# contextmanager with exception handling
# nested context managers
# contextlib.suppress
# contextlib.nullcontext
# contextlib.ExitStack
# context manager as decorator
# async context manager
# asynccontextmanager
# context manager for timer
# context manager for temporary state
# common mistake: missing __exit__
# common mistake: wrong __exit__ return
# common mistake: no finally in contextmanager
# when to use context manager
# when not to use context manager
# context manager best practice
'''
