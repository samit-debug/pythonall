'''# 👉 async function in python :
# In this topic we will learn async function deeply, same notes structure as function call topic.
# Async function asynchronous programming ke liye use hota hai.
# Async function async def se define hota hai.
# Async function call karne par coroutine object return hota hai.
# Coroutine ko execute karne ke liye await ya asyncio.run() use karte hain.
# Async programming I/O waiting tasks ke liye useful hota hai.
#
# 👉 syntax of async function :
# async def function_name():
#     await awaitable
#
# 👉 example of async function by code :
import asyncio

async def greet():
    return "Hello async"

async def main():
    result = await greet()
    print(result)

asyncio.run(main())
#
# 👉 type/use of async function :
# Async functions ko alag-alag situations me use kiya ja sakta hai:
# coroutine, await, asyncio.run, sleep, gather, create_task, return value,
# async error handling, async methods, async decorators, async generators,
# async context managers, async for, async with, and common mistakes jaise await bhoolna,
# blocking code use karna, async lambda expect karna.


# 1.👉⭐ async function :
# async def se defined function async function hota hai.
# example :
async def say_hello():
    return "Hello"


# 2.👉⭐ coroutine object :
# Async function call karne par coroutine object milta hai.
# Body immediately execute nahi hoti.
# example :
coro = say_hello()
print(coro)
coro.close()                                # warning avoid karne ke liye close


# 3.👉⭐ await keyword :
# await coroutine/awaitable ke result ka wait karta hai.
# await sirf async function ke andar use hota hai.
# example :
async def get_message():
    return "Message"

async def show_message():
    result = await get_message()
    print(result)

asyncio.run(show_message())


# 4.👉⭐ asyncio.run :
# asyncio.run() top-level async function ko run karta hai.
# example :
async def run_example():
    print("Running")

asyncio.run(run_example())


# 5.👉⭐ async return value :
# Async function value return kar sakta hai.
# Result await karne par milta hai.
# example :
async def add(a, b):
    return a + b

async def add_main():
    print(await add(10, 20))

asyncio.run(add_main())


# 6.👉⭐ asyncio.sleep :
# asyncio.sleep non-blocking delay deta hai.
# example :
async def wait_example():
    print("Before sleep")
    await asyncio.sleep(0.1)
    print("After sleep")

asyncio.run(wait_example())


# 7.👉⭐ running tasks concurrently :
# create_task se coroutine task ban sakta hai.
# example :
async def task(name):
    await asyncio.sleep(0.1)
    print(name)

async def task_main():
    task1 = asyncio.create_task(task("Task 1"))
    task2 = asyncio.create_task(task("Task 2"))
    await task1
    await task2

asyncio.run(task_main())


# 8.👉⭐ asyncio.gather :
# gather multiple awaitables ko together run karke results collect karta hai.
# example :
async def double(number):
    await asyncio.sleep(0)
    return number * 2

async def gather_main():
    results = await asyncio.gather(double(1), double(2), double(3))
    print(results)

asyncio.run(gather_main())


# 9.👉⭐ async function with parameters :
# Async function normal parameters receive kar sakta hai.
# example :
async def greet_user(name):
    return "Hello " + name

async def greet_main():
    print(await greet_user("Alice"))

asyncio.run(greet_main())


# 10.👉⭐ async function with default arguments :
# Async function default parameters use kar sakta hai.
# example :
async def async_greet(name, message="Hello"):
    return message + " " + name

async def default_main():
    print(await async_greet("Alice"))

asyncio.run(default_main())


# 11.👉⭐ async function with *args :
# Async function *args receive kar sakta hai.
# example :
async def async_total(*numbers):
    return sum(numbers)

async def args_main():
    print(await async_total(1, 2, 3))

asyncio.run(args_main())


# 12.👉⭐ async function with **kwargs :
# Async function **kwargs receive kar sakta hai.
# example :
async def async_profile(**details):
    return details

async def kwargs_main():
    print(await async_profile(name="Alice", age=20))

asyncio.run(kwargs_main())


# 13.👉⭐ async error handling :
# Async function me try/except use ho sakta hai.
# example :
async def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None

async def error_main():
    print(await safe_divide(10, 0))

asyncio.run(error_main())


# 14.👉⭐ async exception propagation :
# Async function exception raise kar sakta hai.
# await karne wale code me exception handle ho sakta hai.
# example :
async def fail():
    raise ValueError("Failed")

async def fail_main():
    try:
        await fail()
    except ValueError as error:
        print(error)

asyncio.run(fail_main())


# 15.👉⭐ async method :
# Class ke andar async method define ho sakta hai.
# example :
class DataService:
    async def get_data(self):
        return "data"

async def method_main():
    service = DataService()
    print(await service.get_data())

asyncio.run(method_main())


# 16.👉⭐ async class method :
# @classmethod ke sath async method define ho sakta hai.
# example :
class AsyncFactory:
    @classmethod
    async def create(cls):
        return cls()

async def class_main():
    obj = await AsyncFactory.create()
    print(type(obj).__name__)

asyncio.run(class_main())


# 17.👉⭐ async static method :
# @staticmethod ke sath async method define ho sakta hai.
# example :
class AsyncMath:
    @staticmethod
    async def add(a, b):
        return a + b

async def static_main():
    print(await AsyncMath.add(10, 20))

asyncio.run(static_main())


# 18.👉⭐ async decorator :
# Async function decorator me async wrapper use karo.
# example :
def async_logger(func):
    async def wrapper(*args, **kwargs):
        print("Async call")
        return await func(*args, **kwargs)

    return wrapper

@async_logger
async def async_multiply(a, b):
    return a * b

async def deco_main():
    print(await async_multiply(5, 4))

asyncio.run(deco_main())


# 19.👉⭐ async generator :
# Async generator async def me yield use karta hai.
# Isko async for se iterate karte hain.
# example :
async def async_count():
    for number in range(1, 4):
        yield number

async def gen_main():
    async for number in async_count():
        print(number)

asyncio.run(gen_main())


# 20.👉⭐ async for :
# async for async iterable/generator par loop chalata hai.
# example :
async def async_for_main():
    async for value in async_count():
        print("value", value)

asyncio.run(async_for_main())


# 21.👉⭐ async context manager :
# Async context manager __aenter__ and __aexit__ use karta hai.
# async with ke sath use hota hai.
# example :
class AsyncContext:
    async def __aenter__(self):
        print("Enter")
        return self

    async def __aexit__(self, exc_type, exc_value, traceback):
        print("Exit")

async def context_main():
    async with AsyncContext():
        print("Inside")

asyncio.run(context_main())


# 22.👉⭐ async with :
# async with asynchronous setup/cleanup ke liye use hota hai.
# example above AsyncContext me dikhaya gaya.


# 23.👉⭐ await gather results :
# gather results list order me return karta hai.
# example :
async def number(value):
    return value

async def result_main():
    results = await asyncio.gather(number(1), number(2))
    print(results)

asyncio.run(result_main())


# 24.👉⭐ task cancellation :
# Task cancel kiya ja sakta hai.
# example :
async def long_task():
    await asyncio.sleep(1)

async def cancel_main():
    task = asyncio.create_task(long_task())
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        print("Cancelled")

asyncio.run(cancel_main())


# 25.👉⭐ async type hints :
# Async function ka return hint awaited result ka type hota hai.
# example :
async def typed_async_add(a: int, b: int) -> int:
    return a + b

async def typed_main():
    print(await typed_async_add(10, 20))

asyncio.run(typed_main())


# 26.👉⭐ coroutine type hint :
# typing.Coroutine advanced type hint ke liye use ho sakta hai.
# example :
from typing import Coroutine, Any

def get_coroutine() -> Coroutine[Any, Any, int]:
    return typed_async_add(1, 2)

coro = get_coroutine()
coro.close()


# 27.👉⭐ async lambda not valid :
# Python me async lambda syntax valid nahi hai.
# Async ke liye async def use karo.
# example commented :
# async_func = async lambda x: x * 2        # wrong


# 28.👉⭐ common mistake: forgetting await :
# Async function call karne par coroutine milta hai, result nahi.
# example :
coroutine_object = typed_async_add(1, 2)
print(coroutine_object)
coroutine_object.close()


# 29.👉⭐ common mistake: blocking code in async :
# Async function me time.sleep() jaise blocking calls avoid karo.
# asyncio.sleep() use karo.
# example :
async def non_blocking():
    await asyncio.sleep(0.1)
    return "Done"

asyncio.run(non_blocking())


# 30.👉⭐ common mistake: asyncio.run inside running loop :
# Already running event loop ke andar asyncio.run use nahi karna chahiye.
# Async function ke andar await use karo.
# example :
async def nested_correct():
    await asyncio.sleep(0)
    return "correct"

asyncio.run(nested_correct())


# 31.👉⭐ when to use async :
# Network, file I/O, database, API calls jaise waiting tasks ke liye async useful hai.
# example :
async def fake_api_call():
    await asyncio.sleep(0.1)
    return "response"

asyncio.run(fake_api_call())


# 32.👉⭐ when not to use async :
# CPU-heavy tasks ke liye async automatic speedup nahi deta.
# Simple synchronous code kabhi better hota hai.
# example :
def cpu_add(a, b):
    return a + b

print(cpu_add(10, 20))


# 33.👉⭐ async best practice :
# Async functions me awaitable non-blocking operations use karo,
# result ko await karo, aur exceptions handle karo.
# example :
async def best_async():
    try:
        await asyncio.sleep(0)
        return "ok"
    except Exception as error:
        return str(error)

print(asyncio.run(best_async()))


# 🔥 important notes :
# 1. Async function async def se define hota hai.
# 2. Async function call karne par coroutine object return hota hai.
# 3. Coroutine execute karne ke liye await ya asyncio.run use hota hai.
# 4. await sirf async function ke andar use hota hai.
# 5. asyncio.sleep non-blocking delay deta hai.
# 6. asyncio.create_task task concurrently run kar sakta hai.
# 7. asyncio.gather multiple awaitables ke results collect karta hai.
# 8. Async function value return kar sakta hai.
# 9. Async function me try/except use ho sakta hai.
# 10. Async method, classmethod, staticmethod possible hain.
# 11. Async decorator me async wrapper chahiye.
# 12. Async generator async for se iterate hota hai.
# 13. Async context manager async with se use hota hai.
# 14. Python me async lambda valid nahi hai.
# 15. Await bhoolne par coroutine object milta hai, result nahi.
# 16. Async code me blocking calls avoid karo.
# 17. CPU-heavy work ke liye async automatic speedup nahi deta.
# 18. Async I/O waiting tasks ke liye useful hai.


# 👉 all topic names only :
# async function
# coroutine object
# await keyword
# asyncio.run
# async return value
# asyncio.sleep
# running tasks concurrently
# asyncio.gather
# async function with parameters
# async function with default arguments
# async function with *args
# async function with **kwargs
# async error handling
# async exception propagation
# async method
# async class method
# async static method
# async decorator
# async generator
# async for
# async context manager
# async with
# await gather results
# task cancellation
# async type hints
# coroutine type hint
# async lambda not valid
# common mistake: forgetting await
# common mistake: blocking code in async
# common mistake: asyncio.run inside running loop
# when to use async
# when not to use async
# async best practice
'''
