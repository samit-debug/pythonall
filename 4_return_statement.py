'''# 👉 return statement in python :
# In this topic we will learn return statement deeply, same notes structure as function call topic.
# Return statement : function ke andar se result/value ko function call wali jagah wapas bhejna.
# Jab function return statement par pahunchta hai, function execution stop ho jata hai.
# Jo value return hoti hai, use hum variable me store kar sakte hain, print kar sakte hain,
# expression me use kar sakte hain, condition me use kar sakte hain, ya dusre function ko pass kar sakte hain.
#
# 👉 syntax of return statement :
# def function_name(parameters):
#     return value
#
# 👉 example of return statement by code :
def add(a, b):
    return a + b                            # a + b ka result caller ko wapas jayega

result = add(10, 20)                        # return value result variable me store hui
print(result)                               # this will print 30
#
# 👉 type/use of return statement :
# Return statement ko alag-alag situations me use kiya ja sakta hai:
# single value return, multiple values return, expression return, variable return,
# early return, condition ke andar return, loop ke andar return, recursion me return,
# nested function/decorator/generator/async/class method me return,
# aur common mistakes jaise print instead of return, missing return, unreachable code.


# 1.👉⭐ return statement :
# return statement function ke andar likha jata hai.
# Jab function return statement par pahunchta hai, function execution stop ho jata hai.
# return ke baad jo value likhi hoti hai, wahi function call ka final result ban jati hai.
# example :
def greet():
    return "Hello"

message = greet()
print(message)                              # this will print Hello


# 2.👉⭐ syntax of return statement :
# syntax :
# def function_name(parameters):
#     return value
# value koi bhi ho sakti hai: number, string, list, dictionary, tuple, boolean, None,
# function, object, expression, ya kisi dusre function ka result.
# example :
def square(number):
    return number * number

print(square(5))                            # this will print 25


# 3.👉⭐ return vs print :
# print() screen par output dikhata hai.
# return value ko caller ko wapas bhejta hai.
# print ka result normally None hota hai, lekin return actual value deta hai.
# Agar hume value ko aage use karna hai to return use karna chahiye.
# example :
def add_with_print(a, b):
    print(a + b)                            # sirf screen par print karega

def add_with_return(a, b):
    return a + b                            # value wapas karega

print_result = add_with_print(5, 3)         # function print karega 8, lekin print_result me None aayega
return_result = add_with_return(5, 3)       # return_result me 8 store hoga

print(print_result)                         # this will print None
print(return_result)                        # this will print 8


# 4.👉⭐ function without return statement :
# Agar function ke andar return statement nahi hai, to Python automatically None return karta hai.
# None ka matlab hota hai no value / empty result.
# example :
def say_hello():
    print("Hello")

value = say_hello()                         # function ke andar return nahi hai
print(value)                                # this will print None


# 5.👉⭐ return without value :
# Agar return ke baad koi value nahi likhte, to bhi function None return karta hai.
# Iska use kabhi-kabhi function ko jaldi stop karne ke liye hota hai.
# example :
def stop_example():
    print("Before return")
    return                                  # yaha function stop ho jayega aur None return hoga
    print("After return")                   # ye line execute nahi hogi

answer = stop_example()
print(answer)                               # this will print None


# 6.👉⭐ returning single value :
# Function ek single value return kar sakta hai.
# Single value integer, float, string, boolean, list, dictionary kuch bhi ho sakti hai.
# example :
def get_name():
    return "Alice"

name = get_name()
print(name)                                 # this will print Alice


# 7.👉⭐ returning multiple values :
# Python me function multiple values return kar sakta hai.
# Actually Python multiple values ko tuple ke form me return karta hai.
# example :
def get_student():
    return "Alice", 20, "Python"            # ye tuple return karega

student = get_student()
print(student)                              # this will print ('Alice', 20, 'Python')
print(type(student))                        # this will print <class 'tuple'>


# 8.👉⭐ unpacking returned multiple values :
# Jab function multiple values return karta hai, to hum unhe separate variables me unpack kar sakte hain.
# Variables ki count returned values ki count ke equal honi chahiye.
# example :
def get_coordinates():
    return 10, 20

x, y = get_coordinates()
print(x)                                    # this will print 10
print(y)                                    # this will print 20
# x, y, z = get_coordinates()               # wrong, values 2 hain aur variables 3 hain


# 9.👉⭐ returning expression :
# return ke baad direct expression likh sakte hain.
# Expression pehle solve hota hai, fir uska result return hota hai.
# example :
def area_of_rectangle(length, width):
    return length * width                   # expression ka result return

print(area_of_rectangle(5, 3))              # this will print 15


# 10.👉⭐ returning variable :
# Function ke andar kisi variable me result store karke us variable ko return kar sakte hain.
# Ye readable hota hai jab calculation multiple steps me ho.
# example :
def total_marks(math, science, english):
    total = math + science + english
    return total

print(total_marks(80, 70, 90))              # this will print 240


# 11.👉⭐ returning result of another function :
# Ek function dusre function ke return value ko directly return kar sakta hai.
# Isse code reusable banta hai.
# example :
def add(a, b):
    return a + b

def average(a, b):
    return add(a, b) / 2                    # add function ka result use karke return

print(average(10, 20))                      # this will print 15.0


# 12.👉⭐ return stops function execution :
# return statement ke baad function ke andar likha code execute nahi hota.
# return function ko turant end kar deta hai.
# example :
def test_return():
    print("Line 1")
    return "Function ended"
    print("Line 2")                         # ye execute nahi hogi

print(test_return())                        # Line 1 print hogi, fir Function ended


# 13.👉⭐ unreachable code after return :
# return ke baad same block me jo code likha hota hai wo unreachable hota hai.
# Unreachable ka matlab Python us line tak kabhi nahi pahunchta.
# Aise code ko avoid karna chahiye.
# example :
def show_message():
    return "Hello"
    message = "Python"                      # unreachable code
    return message                          # unreachable code

print(show_message())                       # this will print Hello


# 14.👉⭐ early return :
# Early return ka matlab condition check karke function ko jaldi finish karna.
# Ye code ko clean banata hai aur unnecessary nesting kam karta hai.
# example :
def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"      # early return
    return a / b

print(divide(10, 2))                        # this will print 5.0
print(divide(10, 0))                        # this will print Cannot divide by zero


# 15.👉⭐ multiple return statements :
# Ek function me multiple return statements ho sakte hain.
# Lekin function call ke time sirf ek return statement execute hota hai.
# Kaunsa return execute hoga, ye condition par depend karta hai.
# example :
def check_number(number):
    if number > 0:
        return "Positive"
    if number < 0:
        return "Negative"
    return "Zero"

print(check_number(10))                     # this will print Positive
print(check_number(-5))                     # this will print Negative
print(check_number(0))                      # this will print Zero


# 16.👉⭐ return with if else :
# return ko if, elif, else ke andar use kar sakte hain.
# Condition ke according different value return ho sakti hai.
# example :
def pass_or_fail(marks):
    if marks >= 33:
        return "Pass"
    else:
        return "Fail"

print(pass_or_fail(80))                     # this will print Pass
print(pass_or_fail(20))                     # this will print Fail


# 17.👉⭐ return inside loop :
# Agar loop ke andar return execute ho gaya, to poora function stop ho jata hai.
# Sirf loop nahi, complete function end ho jata hai.
# example :
def find_first_even(numbers):
    for number in numbers:
        if number % 2 == 0:
            return number                   # first even number milte hi function stop
    return "No even number"

print(find_first_even([1, 3, 5, 8, 10]))    # this will print 8
print(find_first_even([1, 3, 5]))           # this will print No even number


# 18.👉⭐ return inside nested loop :
# Nested loop ke andar return execute hota hai to outer loop bhi stop ho jata hai,
# kyunki return poore function ko end karta hai.
# example :
def find_pair(matrix, target):
    for row in matrix:
        for value in row:
            if value == target:
                return "Found"
    return "Not found"

numbers_matrix = [[1, 2], [3, 4], [5, 6]]
print(find_pair(numbers_matrix, 4))          # this will print Found
print(find_pair(numbers_matrix, 9))          # this will print Not found


# 19.👉⭐ return vs break :
# break sirf nearest loop ko stop karta hai.
# return poore function ko stop karta hai.
# Agar function ke andar loop hai aur result milte hi function finish karna hai, return useful hai.
# example :
def using_break(numbers):
    for number in numbers:
        if number == 3:
            break
    return "Loop stopped, function still running"

def using_return(numbers):
    for number in numbers:
        if number == 3:
            return "Function stopped"
    return "Number not found"

print(using_break([1, 2, 3, 4]))             # this will print Loop stopped, function still running
print(using_return([1, 2, 3, 4]))            # this will print Function stopped


# 20.👉⭐ return vs continue :
# continue current loop iteration ko skip karta hai aur next iteration par jata hai.
# return function ko complete stop kar deta hai.
# example :
def collect_positive(numbers):
    positives = []
    for number in numbers:
        if number <= 0:
            continue                         # sirf current value skip
        positives.append(number)
    return positives

print(collect_positive([1, -2, 3, 0, 5]))    # this will print [1, 3, 5]


# 21.👉⭐ returning boolean value :
# Function True ya False return kar sakta hai.
# Boolean return tab useful hota hai jab function condition check karta hai.
# example :
def is_even(number):
    return number % 2 == 0

print(is_even(10))                           # this will print True
print(is_even(7))                            # this will print False


# 22.👉⭐ using return value in if condition :
# Function ke return value ko direct if condition me use kar sakte hain.
# Agar return value True jaisi hai to if block chalega.
# Agar return value False/None/0/empty string/empty list hai to else block chal sakta hai.
# example :
def has_items(items):
    return len(items) > 0

if has_items(["Book", "Pen"]):
    print("List has items")
else:
    print("List is empty")


# 23.👉⭐ returning None intentionally :
# Kabhi-kabhi function intentionally None return karta hai.
# Ye signal de sakta hai ki result available nahi hai.
# example :
def find_student(students, name):
    for student in students:
        if student == name:
            return student
    return None                              # student not found

found_student = find_student(["Alice", "Bob"], "Charlie")
print(found_student)                         # this will print None


# 24.👉⭐ checking returned None :
# None check karne ke liye == ki jagah is None use karna best practice hai.
# None ek singleton object hai, isliye identity check use hota hai.
# example :
def get_discount(age):
    if age < 18:
        return 50
    return None

discount = get_discount(25)
if discount is None:
    print("No discount")
else:
    print(discount)


# 25.👉⭐ returning different data types :
# Function different data types return kar sakta hai.
# Lekin readability ke liye usually ek function ka return type predictable hona chahiye.
# example :
def get_value(choice):
    if choice == "name":
        return "Alice"                       # string
    if choice == "age":
        return 20                            # integer
    return None                              # None

print(get_value("name"))                     # this will print Alice
print(get_value("age"))                      # this will print 20


# 26.👉⭐ returning list :
# Function list return kar sakta hai.
# List return tab useful hota hai jab multiple items ka collection dena ho.
# example :
def get_even_numbers(numbers):
    even_numbers = []
    for number in numbers:
        if number % 2 == 0:
            even_numbers.append(number)
    return even_numbers

print(get_even_numbers([1, 2, 3, 4, 5, 6]))  # this will print [2, 4, 6]


# 27.👉⭐ returning dictionary :
# Function dictionary return kar sakta hai.
# Dictionary tab useful hoti hai jab named data/key-value pair return karna ho.
# example :
def create_student(name, age, course):
    return {"name": name, "age": age, "course": course}

student_info = create_student("Alice", 20, "Python")
print(student_info)                          # this will print {'name': 'Alice', 'age': 20, 'course': 'Python'}


# 28.👉⭐ returning tuple :
# Tuple return tab useful hota hai jab fixed number of values return karni ho.
# Multiple return values automatically tuple ban jati hain.
# example :
def min_max(numbers):
    return min(numbers), max(numbers)

minimum, maximum = min_max([10, 5, 30, 2])
print(minimum)                               # this will print 2
print(maximum)                               # this will print 30


# 29.👉⭐ returning set :
# Function set return kar sakta hai.
# Set duplicate values ko remove kar deta hai.
# example :
def unique_items(items):
    return set(items)

print(unique_items(["a", "b", "a", "c"]))    # this will print {'a', 'b', 'c'} order change ho sakta hai


# 30.👉⭐ returning mutable object carefully :
# List aur dictionary mutable objects hain.
# Agar function internal list/dictionary return karta hai, caller us object ko change kar sakta hai.
# Isliye kabhi-kabhi copy return karna better hota hai.
# example :
def get_subjects():
    subjects = ["Math", "Science"]
    return subjects

my_subjects = get_subjects()
my_subjects.append("Python")
print(my_subjects)                           # returned list changed by caller


# 31.👉⭐ returning copy of mutable object :
# Agar original data ko protect karna hai to list/dictionary ki copy return kar sakte hain.
# copy return karne se caller original object ko directly change nahi kar pata.
# example :
subjects_data = ["Math", "Science"]

def get_subjects_copy():
    return subjects_data.copy()

subjects_copy = get_subjects_copy()
subjects_copy.append("Python")
print(subjects_copy)                         # this will print ['Math', 'Science', 'Python']
print(subjects_data)                         # original list same rahegi


# 32.👉⭐ return value stored in variable :
# Function call ka returned result variable me store kar sakte hain.
# Fir us variable ko baad me use kar sakte hain.
# example :
def multiply(a, b):
    return a * b

product = multiply(4, 5)
print(product)                               # this will print 20


# 33.👉⭐ return value directly printed :
# Agar result ko sirf show karna hai to function call ko direct print ke andar likh sakte hain.
# example :
def subtract(a, b):
    return a - b

print(subtract(10, 3))                       # this will print 7


# 34.👉⭐ return value used in expression :
# Function ke return value ko expression me use kar sakte hain.
# example :
def get_price():
    return 100

final_price = get_price() + 20
print(final_price)                           # this will print 120


# 35.👉⭐ return value used as argument :
# Ek function ki return value dusre function ke argument ke roop me pass ho sakti hai.
# example :
def get_name():
    return "Alice"

def greet(name):
    return "Hello, " + name

print(greet(get_name()))                     # this will print Hello, Alice


# 36.👉⭐ return with type hints :
# Type hint me -> ke baad expected return type likhte hain.
# Type hint readability ke liye hota hai, Python runtime par strictly force nahi karta.
# example :
def add_numbers(a: int, b: int) -> int:
    return a + b

print(add_numbers(10, 20))                   # this will print 30


# 37.👉⭐ return None with type hint :
# Agar function meaningful value return nahi karta, to -> None likh sakte hain.
# example :
def show_name(name: str) -> None:
    print(name)

show_name("Alice")


# 38.👉⭐ returning function :
# Python me function ek object hota hai.
# Isliye ek function dusre function ko return kar sakta hai.
# example :
def outer():
    def inner():
        return "Inner function result"
    return inner                             # inner function object return

my_function = outer()
print(my_function())                         # this will print Inner function result


# 39.👉⭐ returning lambda function :
# Function lambda function ko bhi return kar sakta hai.
# Lambda short anonymous function hota hai.
# example :
def get_multiplier(number):
    return lambda value: value * number

double = get_multiplier(2)
triple = get_multiplier(3)
print(double(5))                             # this will print 10
print(triple(5))                             # this will print 15


# 40.👉⭐ returning closure :
# Closure tab banta hai jab inner function outer function ke variable ko remember karta hai.
# Outer function inner function ko return karta hai.
# example :
def make_counter():
    count = 0

    def counter():
        nonlocal count
        count = count + 1
        return count

    return counter

counter1 = make_counter()
print(counter1())                            # this will print 1
print(counter1())                            # this will print 2
print(counter1())                            # this will print 3


# 41.👉⭐ return in decorator function :
# Decorator function usually wrapper function return karta hai.
# Agar decorator wrapper return nahi karega to decorated function properly callable nahi rahega.
# example :
def decorator(func):
    def wrapper():
        print("Before function")
        result = func()
        print("After function")
        return result                        # original function ka result wapas
    return wrapper                           # wrapper function return

@decorator
def say_message():
    return "Hello from decorated function"

print(say_message())                         # decorated function ka return value print hoga


# 42.👉⭐ return in recursive function :
# Recursive function me return bahut important hota hai.
# Har recursive call ka result previous call ko return hota hai.
# example :
def factorial(number):
    if number == 0:
        return 1                             # base case
    return number * factorial(number - 1)    # recursive result return

print(factorial(5))                          # this will print 120


# 43.👉⭐ missing return in recursion mistake :
# Agar recursive call ke result ko return nahi kiya, to final result None aa sakta hai.
# wrong example commented :
# def factorial_wrong(number):
#     if number == 0:
#         return 1
#     number * factorial_wrong(number - 1)    # wrong, return missing
#
# print(factorial_wrong(5))                  # this will print None


# 44.👉⭐ return in nested function :
# Inner function ka return sirf inner function ko end karta hai.
# Outer function ko result tab milega jab outer function inner function ko call karke return kare.
# example :
def outer_function():
    def inner_function():
        return "Inner result"

    return inner_function()                  # outer function inner result return kar raha hai

print(outer_function())                      # this will print Inner result


# 45.👉⭐ inner return does not automatically return from outer :
# Agar outer function inner function ko call nahi karta ya inner ka result return nahi karta,
# to outer function ka result None ho sakta hai.
# example :
def outer_without_return():
    def inner_function():
        return "Inner result"

    inner_function()                         # result use nahi kiya

print(outer_without_return())                # this will print None


# 46.👉⭐ return in try block :
# try block ke andar return use kar sakte hain.
# Agar error nahi aaya to try ka return execute ho sakta hai.
# example :
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Cannot divide by zero"

print(safe_divide(10, 2))                    # this will print 5.0
print(safe_divide(10, 0))                    # this will print Cannot divide by zero


# 47.👉⭐ return in except block :
# except block me return error handle karne ke baad result de sakta hai.
# example :
def convert_to_int(value):
    try:
        return int(value)
    except ValueError:
        return None

print(convert_to_int("10"))                  # this will print 10
print(convert_to_int("abc"))                 # this will print None


# 48.👉⭐ return in finally block warning :
# finally block hamesha execute hota hai.
# Agar finally me return likh diya, to ye try/except ke return ko override kar sakta hai.
# Isliye finally me return use karna generally avoid karna chahiye.
# warning example commented :
# def finally_return_example():
#     try:
#         return "Return from try"
#     finally:
#         return "Return from finally"       # try wale return ko override karega
#
# print(finally_return_example())            # this will print Return from finally


# 49.👉⭐ return vs raise :
# return normal result wapas bhejta hai.
# raise error/exception throw karta hai.
# Agar invalid input par program ko signal dena hai ki error hua hai, raise use hota hai.
# Agar normal "not found" type result dena hai, return None ya message use kar sakte hain.
# example :
def age_category(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    if age >= 18:
        return "Adult"
    return "Minor"

print(age_category(20))                      # this will print Adult
# print(age_category(-1))                    # wrong input, ValueError raise hoga


# 50.👉⭐ return inside with block :
# with block ke andar return karne par bhi context manager ka cleanup hota hai.
# __exit__ method return ke baad bhi call hota hai.
# example :
class DemoContext:
    def __enter__(self):
        print("Enter context")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Exit context")

def use_context():
    with DemoContext():
        return "Returned from with block"

print(use_context())                         # Enter context, Exit context, then returned value


# 51.👉⭐ return in generator function :
# Generator function me yield values one by one deta hai.
# Generator ke andar return generator ko stop kar deta hai.
# for loop normally generator ke return value ko show nahi karta.
# example :
def count_up_to_three():
    yield 1
    yield 2
    yield 3
    return                                  # generator stop

for number in count_up_to_three():
    print(number)                            # this will print 1, 2, 3


# 52.👉⭐ return value in generator function :
# Generator me return value StopIteration exception ke value attribute me store hoti hai.
# Normal for loop is value ko ignore karta hai.
# Ye advanced concept hai.
# example :
def generator_with_return_value():
    yield 1
    return "Generator finished"

gen = generator_with_return_value()
print(next(gen))                             # this will print 1
try:
    print(next(gen))
except StopIteration as error:
    print(error.value)                       # this will print Generator finished


# 53.👉⭐ return in async function :
# async function bhi value return kar sakta hai.
# Async function ke return value ko get karne ke liye await use hota hai.
# example :
import asyncio

async def async_add(a, b):
    return a + b

async def async_main():
    result = await async_add(10, 20)
    print(result)                            # this will print 30

asyncio.run(async_main())


# 54.👉⭐ returning awaited result :
# Async function kisi awaitable result ko await karke uska result return kar sakta hai.
# example :
import asyncio

async def get_number():
    return 10

async def get_double_number():
    number = await get_number()
    return number * 2

async def main_double():
    print(await get_double_number())         # this will print 20

asyncio.run(main_double())


# 55.👉⭐ return in async generator :
# Async generator me yield use hota hai.
# Async generator me value ke sath return allowed nahi hota.
# Bare return generator ko stop kar sakta hai.
# example :
async def async_counter():
    yield 1
    yield 2
    return                                  # allowed
    # return 10                             # wrong, async generator me return value allowed nahi


# 56.👉⭐ return in instance method :
# Class ke instance method me return use kar sakte hain.
# Instance method object ke data ko process karke value return kar sakta hai.
# example :
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

rectangle = Rectangle(5, 3)
print(rectangle.area())                      # this will print 15


# 57.👉⭐ return in class method :
# Class method me cls parameter hota hai.
# Class method object create karke return kar sakta hai.
# example :
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def from_string(cls, text):
        name, age = text.split(",")
        return cls(name, int(age))           # new object return

student1 = Student.from_string("Alice,20")
print(student1.name)                         # this will print Alice
print(student1.age)                          # this will print 20


# 58.👉⭐ return in static method :
# Static method me self ya cls nahi hota.
# Static method utility function ki tarah value return kar sakta hai.
# example :
class MathHelper:
    @staticmethod
    def square(number):
        return number * number

print(MathHelper.square(5))                  # this will print 25


# 59.👉⭐ __init__ method cannot return value :
# __init__ constructor method object initialize karta hai.
# __init__ ko None ke alawa koi value return nahi karni chahiye.
# Agar __init__ me value return karenge to TypeError aayega.
# example :
class Person:
    def __init__(self, name):
        self.name = name
        # return name                         # wrong, __init__ should return None only

person1 = Person("Alice")
print(person1.name)                          # this will print Alice


# 60.👉⭐ magic methods have expected return types :
# Magic methods me return type ka rule hota hai.
# __str__ ko string return karni chahiye.
# __len__ ko integer return karna chahiye.
# __bool__ ko boolean return karna chahiye.
# example :
class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

    def __str__(self):
        return self.title                     # string return

    def __len__(self):
        return self.pages                     # integer return

    def __bool__(self):
        return self.pages > 0                 # boolean return

book1 = Book("Python Book", 250)
print(str(book1))                            # this will print Python Book
print(len(book1))                            # this will print 250
print(bool(book1))                           # this will print True


# 61.👉⭐ return in lambda function :
# Lambda function me return keyword nahi likhte.
# Lambda automatically expression ka result return karta hai.
# example :
square = lambda number: number * number
print(square(5))                             # this will print 25


# 62.👉⭐ conditional return expression :
# return ke andar conditional expression use kar sakte hain.
# Ye short if-else expression hota hai.
# example :
def check_age(age):
    return "Adult" if age >= 18 else "Minor"

print(check_age(20))                         # this will print Adult
print(check_age(15))                         # this will print Minor


# 63.👉⭐ returning sorted result :
# Function data process karke sorted result return kar sakta hai.
# sorted() new list return karta hai, original list ko change nahi karta.
# example :
def sort_numbers(numbers):
    return sorted(numbers)

numbers = [5, 1, 4, 2]
print(sort_numbers(numbers))                 # this will print [1, 2, 4, 5]
print(numbers)                               # original list same rahegi


# 64.👉⭐ returning calculated summary :
# Function complex data process karke summary dictionary return kar sakta hai.
# Ye real projects me common hota hai.
# example :
def marks_summary(marks):
    return {
        "total": sum(marks),
        "highest": max(marks),
        "lowest": min(marks),
        "average": sum(marks) / len(marks),
    }

summary = marks_summary([80, 70, 90])
print(summary)                               # summary dictionary print hogi


# 65.👉⭐ returning object :
# Function class ka object create karke return kar sakta hai.
# Ye factory function pattern me common hota hai.
# example :
class Car:
    def __init__(self, brand):
        self.brand = brand

def create_car(brand):
    return Car(brand)

car1 = create_car("Toyota")
print(car1.brand)                            # this will print Toyota


# 66.👉⭐ return value should be meaningful :
# Function ka return value function ke naam ke according clear hona chahiye.
# Agar function ka naam calculate_total hai to return total hona chahiye.
# Good naming se code readable hota hai.
# example :
def calculate_total(price, tax):
    return price + tax

print(calculate_total(100, 18))              # this will print 118


# 67.👉⭐ consistent return type :
# Ek function ko usually same type ki value return karni chahiye.
# Kabhi string, kabhi list, kabhi number return karna confusion create kar sakta hai.
# Agar result nahi hai to None return karna clear option ho sakta hai.
# example :
def find_even(numbers):
    for number in numbers:
        if number % 2 == 0:
            return number                    # integer return
    return None                              # no result

print(find_even([1, 3, 8]))                  # this will print 8
print(find_even([1, 3, 5]))                  # this will print None


# 68.👉⭐ common mistake: print instead of return :
# Agar function ko value calculate karke aage use karni hai to print ki jagah return use karo.
# wrong and correct example :
def wrong_add(a, b):
    print(a + b)                             # value return nahi ho rahi

def correct_add(a, b):
    return a + b

wrong_value = wrong_add(2, 3)                # screen par 5 print hoga, variable me None
correct_value = correct_add(2, 3)            # variable me 5
print(wrong_value)                           # this will print None
print(correct_value)                         # this will print 5


# 69.👉⭐ common mistake: forgetting to store return value :
# Function return karta hai, lekin agar hum store/use nahi karte to value waste ho jati hai.
# example :
def add_bonus(salary):
    return salary + 1000

salary = 10000
add_bonus(salary)                            # return value ignore ho gayi
print(salary)                                # this will print 10000

salary = add_bonus(salary)                   # return value store ki
print(salary)                                # this will print 11000


# 70.👉⭐ common mistake: expecting return to change immutable value :
# int, float, string immutable hote hain.
# Function ke andar new value return karni padti hai aur caller ko store karna padta hai.
# example :
def increase(number):
    number = number + 1
    return number

x = 5
increase(x)                                  # return value ignore
print(x)                                     # this will print 5

x = increase(x)                              # return value store
print(x)                                     # this will print 6


# 🔥 important notes :
# 1. return function ke result ko caller ko wapas bhejta hai.
# 2. print screen par output dikhata hai, return value deta hai.
# 3. return ke baad function execution stop ho jata hai.
# 4. return ke baad same block me code unreachable hota hai.
# 5. Function me return nahi hai to Python automatically None return karta hai.
# 6. return without value bhi None return karta hai.
# 7. Function single value, multiple values, object, list, dictionary, boolean, function sab return kar sakta hai.
# 8. Multiple return values tuple ke form me return hoti hain.
# 9. Return value ko variable me store, print, expression, condition, argument me use kar sakte hain.
# 10. Early return code ko clean aur readable banata hai.
# 11. Loop ke andar return poore function ko stop karta hai.
# 12. break loop stop karta hai, return function stop karta hai.
# 13. continue current iteration skip karta hai, return function stop karta hai.
# 14. None check karne ke liye is None use karna best practice hai.
# 15. Recursive function me recursive call ka result return karna zaroori hota hai.
# 16. Decorator usually wrapper function return karta hai.
# 17. Lambda me return keyword nahi hota, expression automatically return hota hai.
# 18. Generator me yield values deta hai, return generator ko stop karta hai.
# 19. Async function return value de sakta hai, use get karne ke liye await chahiye.
# 20. __init__ method ko value return nahi karni chahiye.
# 21. Magic methods ke expected return types hote hain.
# 22. finally me return try/except ke return ko override kar sakta hai.
# 23. Mutable object return karte time copy return karna kabhi-kabhi safer hota hai.
# 24. Ek function ka return type predictable/consistent rakhna readable code ke liye important hai.
# 25. Return value ko ignore kar doge to function ka calculated result use nahi hoga.


# 👉 all topic names only :
# return statement
# 👉 syntax of return statement
# return vs print
# function without return statement
# return without value
# returning single value
# returning multiple values
# unpacking returned multiple values
# returning expression
# returning variable
# returning result of another function
# return stops function execution
# unreachable code after return
# early return
# multiple return statements
# return with if else
# return inside loop
# return inside nested loop
# return vs break
# return vs continue
# returning boolean value
# using return value in if condition
# returning None intentionally
# checking returned None
# returning different data types
# returning list
# returning dictionary
# returning tuple
# returning set
# returning mutable object carefully
# returning copy of mutable object
# return value stored in variable
# return value directly printed
# return value used in expression
# return value used as argument
# return with type hints
# return None with type hint
# returning function
# returning lambda function
# returning closure
# return in decorator function
# return in recursive function
# missing return in recursion mistake
# return in nested function
# inner return does not automatically return from outer
# return in try block
# return in except block
# return in finally block warning
# return vs raise
# return inside with block
# return in generator function
# return value in generator function
# return in async function
# returning awaited result
# return in async generator
# return in instance method
# return in class method
# return in static method
# __init__ method cannot return value
# magic methods have expected return types
# return in lambda function
# conditional return expression
# returning sorted result
# returning calculated summary
# returning object
# return value should be meaningful
# consistent return type
# common mistake: print instead of return
# common mistake: forgetting to store return value
# common mistake: expecting return to change immutable value
'''
