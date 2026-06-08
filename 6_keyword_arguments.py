'''# 👉 keyword arguments in python :
# In this topic we will learn keyword arguments deeply, same notes structure as function call topic.
# Keyword argument : function call ke time value ko parameter name ke sath pass karna.
# Keyword argument ka syntax hota hai parameter_name=value.
# Parameter name left side hota hai aur actual value right side hoti hai.
# Isse code readable banta hai, kyunki function call dekhkar samajh aa jata hai
# ki kaunsi value kis parameter ko ja rahi hai.
#
# 👉 syntax of keyword argument :
# function_name(parameter_name=value)
#
# 👉 example of keyword argument by code :
def keyword_example(name, age):
    print(name + " is " + str(age) + " years old")

keyword_example(name="Alice", age=20)        # name and age keyword arguments hain
#
# 👉 type/use of keyword arguments :
# Keyword arguments ko alag-alag situations me use kiya ja sakta hai:
# simple keyword argument, changed order keyword argument, default parameter ke sath,
# positional arguments ke sath, **kwargs ke sath, dictionary unpacking ke sath,
# keyword-only parameters ke sath, class/method/lambda/async/generator ke sath,
# aur common mistakes/error handling ke sath.


# 1.👉⭐ keyword argument :
# Keyword argument function call wali side hota hai.
# Isme argument ko parameter name ke sath pass karte hain.
# example :
def student(name, age):
    print(name + " is " + str(age) + " years old")

student(name="Alice", age=20)                # keyword arguments


# 2.👉⭐ syntax of keyword argument :
# syntax :
# function_name(parameter_name=value)
# Keyword argument me left side parameter ka naam hota hai.
# Right side actual value hoti hai.
# example :
def show_course(course):
    print("Course:", course)

show_course(course="Python")


# 3.👉⭐ parameter name must match :
# Keyword argument ka naam function definition ke parameter name se match hona chahiye.
# Agar naam match nahi karega aur function me **kwargs nahi hai, to error aayega.
# example :
def show_name(name):
    print(name)

show_name(name="Alice")                      # correct
# show_name(username="Alice")                # wrong, username parameter exist nahi karta


# 4.👉⭐ positional argument :
# Positional argument order ke according parameter ko value deta hai.
# example :
def introduce(name, city):
    print(name + " lives in " + city)

introduce("Alice", "Delhi")                  # name=Alice, city=Delhi


# 5.👉⭐ keyword argument vs positional argument :
# Positional argument order par depend karta hai.
# Keyword argument parameter name par depend karta hai.
# Keyword argument me order less important hota hai.
# example :
def introduce(name, city):
    print(name + " lives in " + city)

introduce("Alice", "Delhi")                  # positional
introduce(city="Delhi", name="Alice")        # keyword, order changed but result same


# 6.👉⭐ order does not matter in keyword arguments :
# Jab sab arguments keyword ke roop me pass hote hain,
# to order change karne se output ka meaning change nahi hota.
# example :
def student_details(name, age, course):
    print(name, age, course)

student_details(course="Python", name="Alice", age=20)
student_details(age=20, course="Python", name="Alice")


# 7.👉⭐ keyword arguments improve readability :
# Jab function me multiple values same type ki hoti hain, keyword arguments code ko clear banate hain.
# example :
def create_rectangle(length, width):
    return length * width

print(create_rectangle(length=10, width=5))  # readable


# 8.👉⭐ keyword arguments with multiple parameters :
# Multiple parameters ko keyword ke through value de sakte hain.
# example :
def employee(name, department, salary):
    print(name, department, salary)

employee(name="Alice", department="IT", salary=50000)


# 9.👉⭐ keyword arguments with default parameters :
# Default parameter ko keyword argument se replace kar sakte hain.
# example :
def greet(name, message="Hello"):
    print(message + ", " + name)

greet(name="Alice")                          # message default Hello
greet(name="Bob", message="Good morning")    # message replaced


# 10.👉⭐ skipping default parameters using keyword argument :
# Agar multiple default parameters hain, to keyword se specific parameter set kar sakte hain.
# Beech wale defaults ko skip karna possible hota hai.
# example :
def booking(name, room_type="Standard", nights=1, breakfast=False):
    print(name, room_type, nights, breakfast)

booking(name="Alice", breakfast=True)        # room_type and nights default
booking("Bob", nights=3)                     # room_type default, nights 3


# 11.👉⭐ mixing positional and keyword arguments :
# Same function call me positional aur keyword arguments dono use kar sakte hain.
# Positional arguments pehle likhne chahiye.
# example :
def student(name, age, course):
    print(name, age, course)

student("Alice", age=20, course="Python")    # name positional, age/course keyword


# 12.👉⭐ positional arguments must come before keyword arguments :
# Python me keyword argument ke baad positional argument nahi likh sakte.
# Agar ek baar keyword argument start ho gaya, uske baad normal positional argument error dega.
# correct example :
def show(a, b, c):
    print(a, b, c)

show(1, b=2, c=3)
# show(a=1, 2, c=3)                         # wrong, positional argument after keyword argument


# 13.👉⭐ keyword argument after positional argument :
# Positional arguments ke baad keyword arguments allowed hain.
# example :
def full_name(first, middle, last):
    print(first, middle, last)

full_name("Alice", middle="K", last="Sharma")


# 14.👉⭐ all arguments as keywords :
# Function call me sab arguments keywords ke roop me pass kar sakte hain.
# example :
def calculate_total(price, tax, discount):
    return price + tax - discount

print(calculate_total(price=100, tax=18, discount=10))


# 15.👉⭐ duplicate argument mistake :
# Agar same parameter ko positional aur keyword dono se value milti hai,
# to Python error deta hai.
# example :
def display(name, message):
    print(message, name)

display("Alice", message="Hello")            # correct
# display("Alice", name="Bob")               # wrong, name ko two values mil gayi


# 16.👉⭐ unexpected keyword argument mistake :
# Agar function me parameter nahi hai aur **kwargs bhi nahi hai,
# to unknown keyword argument error deta hai.
# example :
def show_age(age):
    print(age)

show_age(age=20)                             # correct
# show_age(years=20)                         # wrong, unexpected keyword argument


# 17.👉⭐ missing required keyword argument :
# Keyword argument readable hota hai, lekin required parameter ke liye value dena zaroori hai.
# Agar required parameter missing hai to error aayega.
# example :
def login(username, password):
    print(username, password)

login(username="alice", password="abc123")   # correct
# login(username="alice")                    # wrong, password missing


# 18.👉⭐ keyword name is not a string in normal call :
# Normal function call me keyword name ko quotes me nahi likhte.
# Left side identifier/parameter name hota hai.
# example :
def show_city(city):
    print(city)

show_city(city="Delhi")                      # correct
# show_city("city"="Delhi")                  # wrong syntax


# 19.👉⭐ variable as keyword argument value :
# Keyword argument ke right side variable bhi ho sakta hai.
# Left side parameter name hota hai, right side variable ki value hoti hai.
# example :
def greet(name):
    print("Hello", name)

username = "Alice"
greet(name=username)                         # parameter name=name, value=username variable se


# 20.👉⭐ expression as keyword argument value :
# Keyword argument ki value expression bhi ho sakti hai.
# Expression pehle evaluate hota hai, fir value function ko milti hai.
# example :
def show_result(result):
    print(result)

show_result(result=10 + 20)                  # this will print 30


# 21.👉⭐ keyword argument value evaluated before function call :
# Function call hone se pehle keyword values evaluate hoti hain.
# example :
def double(number):
    return number * 2

def print_value(value):
    print(value)

print_value(value=double(5))                 # double(5) pehle chalega, fir print_value call hoga


# 22.👉⭐ keyword arguments with return value :
# Function keyword arguments receive karke result return kar sakta hai.
# example :
def add(a, b):
    return a + b

result = add(a=10, b=20)
print(result)                                # this will print 30


# 23.👉⭐ keyword arguments in condition :
# Function ke return value ko condition me use kar sakte hain,
# aur function call me keyword arguments pass kar sakte hain.
# example :
def is_adult(age):
    return age >= 18

if is_adult(age=20):
    print("Adult")
else:
    print("Minor")


# 24.👉⭐ keyword arguments inside loop :
# Loop ke andar function ko keyword arguments ke sath call kar sakte hain.
# example :
def print_student(name, course):
    print(name, course)

students = ["Alice", "Bob", "Charlie"]
for student_name in students:
    print_student(name=student_name, course="Python")


# 25.👉⭐ keyword argument with boolean flag :
# Boolean flag ko keyword ke sath pass karna readable hota hai.
# example :
def format_text(text, uppercase=False):
    if uppercase:
        return text.upper()
    return text.lower()

print(format_text("Hello Python", uppercase=True))
print(format_text("Hello Python", uppercase=False))


# 26.👉⭐ avoid unclear boolean positional argument :
# Boolean value ko positional form me pass karne se call unclear lag sakti hai.
# Keyword form zyada readable hoti hai.
# example :
def save_file(filename, overwrite=False):
    print(filename, overwrite)

save_file("data.txt", overwrite=True)        # clear
# save_file("data.txt", True)                # chalega, lekin less readable


# 27.👉⭐ keyword arguments and None :
# None ko keyword value ke roop me pass kar sakte hain.
# None ka matlab usually no value hota hai.
# example :
def set_nickname(name, nickname=None):
    if nickname is None:
        print(name + " has no nickname")
    else:
        print(name + " nickname is " + nickname)

set_nickname(name="Alice")
set_nickname(name="Bob", nickname="Bobby")


# 28.👉⭐ keyword argument with list value :
# Keyword argument ki value list ho sakti hai.
# example :
def show_items(items):
    for item in items:
        print(item)

show_items(items=["Pen", "Book", "Pencil"])


# 29.👉⭐ keyword argument with dictionary value :
# Keyword argument ki value dictionary ho sakti hai.
# example :
def show_student(data):
    print(data["name"])
    print(data["age"])

show_student(data={"name": "Alice", "age": 20})


# 30.👉⭐ keyword argument with object value :
# Keyword argument ki value object bhi ho sakti hai.
# example :
class Student:
    def __init__(self, name):
        self.name = name

def show_student_name(student):
    print(student.name)

student1 = Student("Alice")
show_student_name(student=student1)


# 31.👉⭐ **kwargs parameter :
# **kwargs ka use unknown number of keyword arguments collect karne ke liye hota hai.
# **kwargs extra keyword arguments ko dictionary me store karta hai.
# example :
def show_details(**kwargs):
    print(kwargs)

show_details(name="Alice", age=20, course="Python")


# 32.👉⭐ kwargs name convention :
# **kwargs me kwargs name compulsory nahi hai.
# Lekin convention ke liye kwargs use karte hain.
# example :
def show_details(**details):
    print(details)

show_details(name="Alice", city="Delhi")


# 33.👉⭐ **kwargs is dictionary :
# Function ke andar kwargs dictionary hoti hai.
# Isliye items(), keys(), values() jaise dictionary methods use kar sakte hain.
# example :
def print_details(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

print_details(name="Alice", age=20)


# 34.👉⭐ empty **kwargs :
# Agar extra keyword argument pass nahi kiya gaya,
# to **kwargs empty dictionary ban jata hai.
# example :
def show_extra(name, **kwargs):
    print(name)
    print(kwargs)

show_extra("Alice")                          # kwargs empty {}


# 35.👉⭐ normal parameters with **kwargs :
# Normal parameters required values receive karte hain.
# Extra keyword arguments **kwargs me collect hote hain.
# example :
def create_profile(name, **details):
    print("Name:", name)
    print("Details:", details)

create_profile("Alice", age=20, course="Python")


# 36.👉⭐ default parameters with **kwargs :
# Default parameter apni normal value receive karta hai.
# Extra unknown keywords **kwargs me chale jate hain.
# example :
def product(name, price=0, **extra):
    print(name, price, extra)

product("Book", author="Someone", pages=200)


# 37.👉⭐ *args and **kwargs together :
# *args positional arguments collect karta hai.
# **kwargs keyword arguments collect karta hai.
# Function definition me *args hamesha **kwargs se pehle aata hai.
# example :
def show_all(*args, **kwargs):
    print("Positional:", args)
    print("Keyword:", kwargs)

show_all(10, 20, name="Alice", course="Python")


# 38.👉⭐ correct order with normal, *args, keyword-only and **kwargs :
# Correct common order:
# normal parameters, *args, keyword-only parameters, **kwargs
# example :
def full_example(name, *scores, grade="A", **details):
    print(name)
    print(scores)
    print(grade)
    print(details)

full_example("Alice", 80, 90, grade="A+", city="Delhi")


# 39.👉⭐ dictionary unpacking using ** :
# Function call me dictionary ko ** se unpack kar sakte hain.
# Dictionary ke key-value pairs keyword arguments ban jate hain.
# example :
def student(name, age):
    print(name, age)

data = {"name": "Alice", "age": 20}
student(**data)                              # same as student(name="Alice", age=20)


# 40.👉⭐ dictionary keys must match parameters :
# Agar function me **kwargs nahi hai, to dictionary keys parameter names se match honi chahiye.
# example :
def course_info(name, course):
    print(name, course)

details = {"name": "Alice", "course": "Python"}
course_info(**details)                       # correct
# wrong_details = {"student_name": "Alice", "course": "Python"}
# course_info(**wrong_details)               # wrong, student_name parameter nahi hai


# 41.👉⭐ dictionary keys must be strings for ** unpacking :
# ** unpacking me keys strings honi chahiye.
# Non-string key se TypeError aa sakta hai.
# example :
def show_keyword_data(**kwargs):
    print(kwargs)

show_keyword_data(**{"name": "Alice", "age": 20})
# show_keyword_data(**{1: "one"})            # wrong, keyword keys string honi chahiye


# 42.👉⭐ extra dictionary keys collected by **kwargs :
# Agar function me **kwargs hai to extra dictionary keys collect ho sakti hain.
# example :
def student_safe(name, **details):
    print(name)
    print(details)

data = {"name": "Alice", "age": 20, "course": "Python"}
student_safe(**data)


# 43.👉⭐ multiple dictionary unpacking :
# Ek function call me multiple dictionaries ko ** se unpack kar sakte hain.
# Keys duplicate nahi honi chahiye.
# example :
def show_profile(name, age, course):
    print(name, age, course)

basic = {"name": "Alice"}
extra = {"age": 20, "course": "Python"}
show_profile(**basic, **extra)


# 44.👉⭐ duplicate keys while unpacking mistake :
# Agar same parameter ko multiple dictionaries se value milti hai,
# to duplicate argument error aayega.
# example commented :
# def show_user(name):
#     print(name)
#
# first = {"name": "Alice"}
# second = {"name": "Bob"}
# show_user(**first, **second)               # wrong, name got multiple values


# 45.👉⭐ explicit keyword with dictionary unpacking :
# Explicit keyword arguments aur **dictionary unpacking together use kar sakte hain.
# Dhyan rahe duplicate key na ho.
# example :
def show_order(item, quantity, price):
    print(item, quantity, price)

order_data = {"quantity": 2, "price": 100}
show_order(item="Pen", **order_data)


# 46.👉⭐ duplicate explicit keyword with ** unpacking mistake :
# Same parameter ko explicit keyword aur dictionary dono se value dena error hai.
# example commented :
# def show_order(item, quantity):
#     print(item, quantity)
#
# data = {"item": "Pen", "quantity": 2}
# show_order(item="Book", **data)            # wrong, item got multiple values


# 47.👉⭐ keyword-only arguments :
# Keyword-only arguments wo parameters hote hain jinko sirf keyword ke roop me pass karna hota hai.
# Function definition me * ke baad wale parameters keyword-only hote hain.
# example :
def create_account(username, *, password):
    print(username, password)

create_account("alice", password="abc123")   # correct
# create_account("alice", "abc123")          # wrong, password keyword-only hai


# 48.👉⭐ required keyword-only argument :
# Keyword-only parameter ke paas default value nahi hai to wo required hota hai.
# Use keyword ke sath pass karna compulsory hai.
# example :
def payment(amount, *, pin):
    print(amount, pin)

payment(500, pin=1234)


# 49.👉⭐ default keyword-only argument :
# Keyword-only parameter ke paas default value ho sakti hai.
# Agar value pass nahi karenge to default use hoga.
# example :
def search(query, *, limit=10):
    print(query, limit)

search("python")                             # limit default 10
search("python", limit=5)                    # limit 5


# 50.👉⭐ multiple keyword-only arguments :
# * ke baad multiple keyword-only parameters likh sakte hain.
# example :
def filter_products(category, *, min_price=0, max_price=1000, in_stock=True):
    print(category, min_price, max_price, in_stock)

filter_products("Books", max_price=500, in_stock=False)


# 51.👉⭐ *args makes following parameters keyword-only :
# *args ke baad normal named parameters keyword-only ban jate hain.
# example :
def total_marks(*marks, bonus=0):
    return sum(marks) + bonus

print(total_marks(80, 90, bonus=5))
# print(total_marks(80, 90, 5))              # ye 5 marks me chala jayega, bonus me nahi


# 52.👉⭐ positional-only parameters reject keyword arguments :
# Function definition me / ke left side wale parameters positional-only hote hain.
# Unhe keyword se pass nahi kar sakte.
# example :
def divide(a, b, /):
    return a / b

print(divide(10, 2))                         # correct
# print(divide(a=10, b=2))                   # wrong, a and b positional-only hain


# 53.👉⭐ combining positional-only and keyword-only :
# / aur * dono use karke function call ko controlled bana sakte hain.
# / ke left wale positional-only, * ke baad wale keyword-only hote hain.
# example :
def make_student(name, /, age, *, course="Python"):
    print(name, age, course)

make_student("Alice", age=20, course="Python")


# 54.👉⭐ keyword arguments with built-in print :
# print function me sep aur end keyword arguments common hain.
# sep values ke beech separator set karta hai.
# end line ke end me kya print hoga wo set karta hai.
# example :
print("Hello", "Python", sep="-", end="\n")


# 55.👉⭐ keyword arguments with sorted :
# sorted() me key aur reverse keyword arguments useful hote hain.
# key sorting ka rule batata hai.
# reverse=True descending order me sort karta hai.
# example :
students = [("Alice", 20), ("Bob", 18), ("Charlie", 22)]
sorted_students = sorted(students, key=lambda student: student[1], reverse=True)
print(sorted_students)


# 56.👉⭐ keyword arguments with max and min :
# max/min me default keyword argument empty iterable ke liye fallback value de sakta hai.
# example :
numbers = []
print(max(numbers, default=0))               # empty list par 0 return hoga
print(min(numbers, default=0))               # empty list par 0 return hoga


# 57.👉⭐ keyword arguments in constructor :
# Class object banate time __init__ ke parameters ko keyword arguments se pass kar sakte hain.
# example :
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

person1 = Person(name="Alice", age=20)
print(person1.name, person1.age)


# 58.👉⭐ keyword arguments in instance method :
# Instance method call me normal parameters ko keyword se pass kar sakte hain.
# self automatically object se pass hota hai.
# example :
class Calculator:
    def add(self, a, b):
        return a + b

calc = Calculator()
print(calc.add(a=10, b=20))


# 59.👉⭐ keyword arguments in class method :
# Class method me cls automatically class se pass hota hai.
# Baaki parameters ko keyword se pass kar sakte hain.
# example :
class User:
    def __init__(self, name, role):
        self.name = name
        self.role = role

    @classmethod
    def create(cls, name, role="Student"):
        return cls(name=name, role=role)

user1 = User.create(name="Alice", role="Admin")
print(user1.name, user1.role)


# 60.👉⭐ keyword arguments in static method :
# Static method normal function ki tarah behave karta hai.
# Usme keyword arguments use kar sakte hain.
# example :
class MathHelper:
    @staticmethod
    def power(base, exponent=2):
        return base ** exponent

print(MathHelper.power(base=5, exponent=3))


# 61.👉⭐ keyword arguments in lambda function :
# Lambda function ko bhi keyword arguments se call kar sakte hain.
# example :
add = lambda a, b: a + b
print(add(a=10, b=20))


# 62.👉⭐ lambda with default keyword argument :
# Lambda me default parameter ho sakta hai aur use keyword se override kar sakte hain.
# example :
multiply = lambda number, factor=2: number * factor
print(multiply(number=5))
print(multiply(number=5, factor=3))


# 63.👉⭐ passing function with keyword arguments :
# Higher-order function ke andar function ko keyword arguments ke sath call kar sakte hain.
# example :
def apply_function(func, value):
    return func(number=value)

def square(number):
    return number * number

print(apply_function(square, 5))


# 64.👉⭐ callback with keyword arguments :
# Callback function ko keyword arguments ke sath call kiya ja sakta hai.
# example :
def download_file(callback):
    callback(status="complete", filename="data.txt")

def show_status(status, filename):
    print(filename, status)

download_file(show_status)


# 65.👉⭐ decorator wrapper with *args and **kwargs :
# Decorator banate time wrapper me *args aur **kwargs use karna common hai.
# Isse original function positional aur keyword dono arguments receive kar sakta hai.
# example :
def logger(func):
    def wrapper(*args, **kwargs):
        print("Function called")
        return func(*args, **kwargs)
    return wrapper

@logger
def add_numbers(a, b):
    return a + b

print(add_numbers(a=10, b=20))


# 66.👉⭐ keyword arguments in recursive function :
# Recursive function me bhi keyword arguments pass ho sakte hain.
# example :
def factorial(number, result=1):
    if number == 0:
        return result
    return factorial(number=number - 1, result=result * number)

print(factorial(number=5))


# 67.👉⭐ keyword arguments in generator function :
# Generator function ko keyword arguments ke sath call kar sakte hain.
# example :
def count_up_to(limit=3):
    count = 1
    while count <= limit:
        yield count
        count = count + 1

for value in count_up_to(limit=3):
    print(value)


# 68.👉⭐ keyword arguments in async function :
# Async function me keyword arguments allowed hain.
# Return value lene ke liye await use hota hai.
# example :
import asyncio

async def async_greet(name, message="Hello"):
    return message + ", " + name

async def main():
    result = await async_greet(name="Alice", message="Welcome")
    print(result)

asyncio.run(main())


# 69.👉⭐ keyword arguments with type hints :
# Type hints ke sath keyword arguments normal tarah se kaam karte hain.
# Type hints readability aur editor help ke liye hote hain.
# example :
def calculate_price(price: float, tax_rate: float = 0.18) -> float:
    return price + (price * tax_rate)

print(calculate_price(price=100, tax_rate=0.18))


# 70.👉⭐ keyword-only parameters for safer function calls :
# Jab function me multiple optional settings hain, keyword-only parameters mistakes kam karte hain.
# Caller ko important options naam ke sath pass karne padte hain.
# example :
def send_email(to, *, subject="No subject", urgent=False):
    print(to, subject, urgent)

send_email("user@example.com", subject="Meeting", urgent=True)


# 71.👉⭐ keyword argument names should be meaningful :
# Parameter names meaningful honge to keyword arguments readable honge.
# name, age, course jaise names clear hote hain.
# x, y, z har jagah use karna readability kam kar sakta hai.
# example :
def calculate_area(length, width):
    return length * width

print(calculate_area(length=5, width=3))


# 72.👉⭐ keyword arguments and API compatibility :
# Function me new optional keyword parameter add karne se old calls break nahi hoti,
# agar us parameter ke paas default value ho.
# example :
def greet_user(name, punctuation="!"):
    return "Hello " + name + punctuation

print(greet_user("Alice"))                   # old style call still works
print(greet_user("Alice", punctuation="."))  # new keyword option


# 73.👉⭐ common mistake: keyword spelling error :
# Keyword argument ka spelling parameter name se exactly match hona chahiye.
# example :
def create_student(name, course):
    print(name, course)

create_student(name="Alice", course="Python")
# create_student(name="Alice", courze="Python")  # wrong spelling


# 74.👉⭐ common mistake: using reserved keyword as parameter name :
# Python reserved keywords like class, for, if ko parameter name nahi bana sakte.
# Aise case me class_ jaise name use kar sakte hain.
# example :
def show_class(class_):
    print(class_)

show_class(class_="10th")
# def show_class(class):
#     print(class)                           # wrong, class reserved keyword hai


# 75.👉⭐ common mistake: expecting keyword argument order in **kwargs for meaning :
# Python dictionaries insertion order maintain karti hain,
# lekin function logic ko kwargs order par depend nahi karna chahiye.
# Key names par depend karna better hota hai.
# example :
def show_settings(**settings):
    print(settings.get("theme"))
    print(settings.get("language"))

show_settings(language="Hindi", theme="Dark")


# 🔥 important notes :
# 1. Keyword argument ka syntax parameter_name=value hota hai.
# 2. Keyword argument function call wali side hota hai.
# 3. Keyword argument parameter name ke according value assign karta hai.
# 4. Keyword arguments me order generally matter nahi karta.
# 5. Positional arguments order ke according assign hote hain.
# 6. Positional arguments keyword arguments se pehle aane chahiye.
# 7. Keyword argument ke baad normal positional argument nahi likh sakte.
# 8. Same parameter ko do values dene se duplicate argument error aata hai.
# 9. Wrong keyword name se unexpected keyword argument error aa sakta hai.
# 10. Required parameter ke liye value pass karna zaroori hota hai.
# 11. Default parameters ko keyword se easily override kar sakte hain.
# 12. Keyword arguments readability improve karte hain.
# 13. Boolean flags ko keyword form me pass karna better hota hai.
# 14. **kwargs unknown keyword arguments ko dictionary me collect karta hai.
# 15. ** unpacking dictionary ko keyword arguments me convert karta hai.
# 16. ** unpacking ke keys strings honi chahiye.
# 17. ** unpacking keys parameter names se match honi chahiye, agar **kwargs nahi hai.
# 18. Extra keys **kwargs me collect ho sakti hain.
# 19. Keyword-only parameters * ke baad likhe jate hain.
# 20. Keyword-only parameters ko keyword se hi pass karna hota hai.
# 21. Positional-only parameters / ke left side hote hain aur keyword se pass nahi ho sakte.
# 22. *args ke baad named parameters keyword-only ban jate hain.
# 23. Decorator wrapper me *args, **kwargs use karna flexible hota hai.
# 24. Lambda, methods, async functions, generator functions me keyword arguments use ho sakte hain.
# 25. Meaningful parameter names keyword arguments ko aur useful banate hain.


# 👉 all topic names only :
# keyword argument
# 👉 syntax of keyword argument
# parameter name must match
# positional argument
# keyword argument vs positional argument
# order does not matter in keyword arguments
# keyword arguments improve readability
# keyword arguments with multiple parameters
# keyword arguments with default parameters
# skipping default parameters using keyword argument
# mixing positional and keyword arguments
# positional arguments must come before keyword arguments
# keyword argument after positional argument
# all arguments as keywords
# duplicate argument mistake
# unexpected keyword argument mistake
# missing required keyword argument
# keyword name is not a string in normal call
# variable as keyword argument value
# expression as keyword argument value
# keyword argument value evaluated before function call
# keyword arguments with return value
# keyword arguments in condition
# keyword arguments inside loop
# keyword argument with boolean flag
# avoid unclear boolean positional argument
# keyword arguments and None
# keyword argument with list value
# keyword argument with dictionary value
# keyword argument with object value
# **kwargs parameter
# kwargs name convention
# **kwargs is dictionary
# empty **kwargs
# normal parameters with **kwargs
# default parameters with **kwargs
# *args and **kwargs together
# correct order with normal, *args, keyword-only and **kwargs
# dictionary unpacking using **
# dictionary keys must match parameters
# dictionary keys must be strings for ** unpacking
# extra dictionary keys collected by **kwargs
# multiple dictionary unpacking
# duplicate keys while unpacking mistake
# explicit keyword with dictionary unpacking
# duplicate explicit keyword with ** unpacking mistake
# keyword-only arguments
# required keyword-only argument
# default keyword-only argument
# multiple keyword-only arguments
# *args makes following parameters keyword-only
# positional-only parameters reject keyword arguments
# combining positional-only and keyword-only
# keyword arguments with built-in print
# keyword arguments with sorted
# keyword arguments with max and min
# keyword arguments in constructor
# keyword arguments in instance method
# keyword arguments in class method
# keyword arguments in static method
# keyword arguments in lambda function
# lambda with default keyword argument
# passing function with keyword arguments
# callback with keyword arguments
# decorator wrapper with *args and **kwargs
# keyword arguments in recursive function
# keyword arguments in generator function
# keyword arguments in async function
# keyword arguments with type hints
# keyword-only parameters for safer function calls
# keyword argument names should be meaningful
# keyword arguments and API compatibility
# common mistake: keyword spelling error
# common mistake: using reserved keyword as parameter name
# common mistake: expecting keyword argument order in **kwargs for meaning
'''
