'''# 👉 *args and **kwargs in python :
# In this topic we will learn *args and **kwargs deeply, same notes structure as function call topic.
# *args : function me unknown number of positional arguments receive karne ke liye use hota hai.
# **kwargs : function me unknown number of keyword arguments receive karne ke liye use hota hai.
# *args extra positional arguments ko tuple me store karta hai.
# **kwargs extra keyword arguments ko dictionary me store karta hai.
#
# 👉 syntax of *args and **kwargs :
# def function_name(*args):
#     statements
#
# def function_name(**kwargs):
#     statements
#
# def function_name(*args, **kwargs):
#     statements
#
# 👉 example of *args and **kwargs by code :
def show_data(*args, **kwargs):
    print("Positional arguments:", args)
    print("Keyword arguments:", kwargs)

show_data(10, 20, 30, name="Alice", course="Python")
#
# 👉 type/use of *args and **kwargs :
# *args and **kwargs ko alag-alag situations me use kiya ja sakta hai:
# multiple positional arguments, multiple keyword arguments, normal parameters ke sath,
# default parameters ke sath, argument unpacking, dictionary unpacking, decorator wrappers,
# higher-order functions, methods, lambda, recursion, generator, async functions,
# aur common mistakes jaise wrong order, duplicate values, missing required values.


# 1.👉⭐ *args :
# *args function definition me use hota hai.
# Iska kaam unknown number of positional arguments ko receive karna hota hai.
# Function ke andar args tuple hota hai.
# example :
def show_numbers(*args):
    print(args)

show_numbers(10, 20, 30)                    # this will print (10, 20, 30)


# 2.👉⭐ args name convention :
# *args me args naam compulsory nahi hai.
# Star * important hota hai.
# Lekin Python community me convention ke liye args naam use kiya jata hai.
# example :
def show_values(*values):
    print(values)

show_values("A", "B", "C")                  # values tuple ban jayega


# 3.👉⭐ *args stores values as tuple :
# *args function ke andar tuple ke roop me data store karta hai.
# Tuple ordered hota hai aur index se access ho sakta hai.
# example :
def show_first(*args):
    print(args)
    print(type(args))
    print(args[0])

show_first("Python", "Java", "C++")


# 4.👉⭐ function without *args :
# Agar function me fixed parameters hain, to fixed number of arguments hi pass kar sakte hain.
# Extra positional argument error dega.
# example :
def add(a, b):
    print(a + b)

add(10, 20)                                  # correct
# add(10, 20, 30)                            # wrong, too many arguments


# 5.👉⭐ function with *args :
# *args function ko flexible bana deta hai.
# Caller jitne chahe positional arguments pass kar sakta hai.
# example :
def add_all(*numbers):
    total = 0
    for number in numbers:
        total = total + number
    return total

print(add_all(10, 20))                       # this will print 30
print(add_all(10, 20, 30, 40))               # this will print 100


# 6.👉⭐ empty *args :
# Agar koi positional argument pass nahi hota, to args empty tuple hota hai.
# example :
def show_args(*args):
    print(args)

show_args()                                  # this will print ()


# 7.👉⭐ looping through *args :
# *args tuple hota hai, isliye uspar loop chala sakte hain.
# example :
def greet_all(*names):
    for name in names:
        print("Hello", name)

greet_all("Alice", "Bob", "Charlie")


# 8.👉⭐ indexing *args :
# *args tuple hone ki wajah se index se value access kar sakte hain.
# Index use karte time dhyan rakho ki tuple empty na ho.
# example :
def show_student(*args):
    if len(args) > 0:
        print(args[0])

show_student("Alice", 20, "Python")


# 9.👉⭐ length of *args :
# len() function se args me kitni values aayi hain check kar sakte hain.
# example :
def count_arguments(*args):
    print(len(args))

count_arguments(1, 2, 3, 4)                  # this will print 4


# 10.👉⭐ *args with numbers :
# *args numeric values ke calculation ke liye useful hota hai.
# example :
def average(*numbers):
    if len(numbers) == 0:
        return 0
    return sum(numbers) / len(numbers)

print(average(10, 20, 30))                   # this will print 20.0


# 11.👉⭐ *args with strings :
# *args string values ko combine karne ke liye use ho sakta hai.
# example :
def join_words(*words):
    return " ".join(words)

print(join_words("Hello", "Python", "World"))


# 12.👉⭐ normal parameter with *args :
# Normal parameter first required value receive karta hai.
# Remaining positional values *args me collect hoti hain.
# example :
def show_subjects(name, *subjects):
    print("Student:", name)
    print("Subjects:", subjects)

show_subjects("Alice", "Math", "Science", "English")


# 13.👉⭐ multiple normal parameters with *args :
# Fixed parameters pehle values receive karte hain.
# Extra positional values *args me chali jati hain.
# example :
def student_marks(name, roll_no, *marks):
    print(name)
    print(roll_no)
    print(marks)

student_marks("Alice", 101, 80, 90, 85)


# 14.👉⭐ default parameter before *args :
# Default parameter *args se pehle ho sakta hai.
# Lekin positional arguments us default parameter ko fill kar sakte hain.
# example :
def show_data(name, course="Python", *skills):
    print(name)
    print(course)
    print(skills)

show_data("Alice")                           # course default Python
show_data("Bob", "Java", "Spring", "SQL")    # course Java, skills extra


# 15.👉⭐ keyword-only parameter after *args :
# *args ke baad jo named parameter aata hai, wo keyword-only ban jata hai.
# Use keyword ke sath pass karna padta hai.
# example :
def total_marks(*marks, bonus=0):
    return sum(marks) + bonus

print(total_marks(80, 70, 90))               # bonus default 0
print(total_marks(80, 70, 90, bonus=5))      # bonus keyword se pass hua


# 16.👉⭐ required keyword-only parameter after *args :
# *args ke baad parameter agar default ke bina hai to required keyword-only hota hai.
# example :
def create_report(*marks, grade):
    print(marks)
    print(grade)

create_report(80, 90, 70, grade="A")
# create_report(80, 90, 70, "A")             # wrong, grade keyword-only hai


# 17.👉⭐ **kwargs :
# **kwargs function definition me use hota hai.
# Iska kaam unknown number of keyword arguments receive karna hota hai.
# Function ke andar kwargs dictionary hota hai.
# example :
def show_details(**kwargs):
    print(kwargs)

show_details(name="Alice", age=20, course="Python")


# 18.👉⭐ kwargs name convention :
# **kwargs me kwargs naam compulsory nahi hai.
# Double star ** important hota hai.
# Convention ke liye kwargs naam use kiya jata hai.
# example :
def show_profile(**details):
    print(details)

show_profile(city="Delhi", country="India")


# 19.👉⭐ **kwargs stores values as dictionary :
# **kwargs key-value pairs ko dictionary me store karta hai.
# Key parameter/keyword name hoti hai aur value passed value hoti hai.
# example :
def print_kwargs(**kwargs):
    print(type(kwargs))
    print(kwargs)

print_kwargs(name="Alice", age=20)


# 20.👉⭐ empty **kwargs :
# Agar koi keyword argument pass nahi hota, to kwargs empty dictionary hota hai.
# example :
def show_kwargs(**kwargs):
    print(kwargs)

show_kwargs()                                # this will print {}


# 21.👉⭐ looping through **kwargs :
# kwargs dictionary hota hai, isliye items() se key-value pairs loop kar sakte hain.
# example :
def show_student_info(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

show_student_info(name="Alice", age=20, course="Python")


# 22.👉⭐ accessing value from **kwargs :
# kwargs dictionary hone ki wajah se key ke through value access kar sakte hain.
# example :
def greet_student(**kwargs):
    print("Hello", kwargs["name"])

greet_student(name="Alice")


# 23.👉⭐ using get() with **kwargs :
# kwargs.get() safer hota hai kyunki key missing hone par error nahi deta.
# Missing key par default value return kar sakta hai.
# example :
def show_city(**kwargs):
    city = kwargs.get("city", "Not given")
    print(city)

show_city(name="Alice")
show_city(name="Bob", city="Delhi")


# 24.👉⭐ normal parameter with **kwargs :
# Normal parameter required value receive karta hai.
# Extra keyword arguments **kwargs me collect hote hain.
# example :
def create_profile(name, **details):
    print("Name:", name)
    print("Details:", details)

create_profile("Alice", age=20, course="Python")


# 25.👉⭐ default parameter with **kwargs :
# Default parameter apni value receive karta hai.
# Extra unknown keyword arguments kwargs me collect hote hain.
# example :
def product(name, price=0, **extra):
    print(name)
    print(price)
    print(extra)

product("Book", author="Someone", pages=200)


# 26.👉⭐ *args and **kwargs together :
# *args positional arguments collect karta hai.
# **kwargs keyword arguments collect karta hai.
# Dono ek function me together use ho sakte hain.
# example :
def show_all(*args, **kwargs):
    print("Args:", args)
    print("Kwargs:", kwargs)

show_all(10, 20, 30, name="Alice", course="Python")


# 27.👉⭐ correct order of *args and **kwargs :
# Function definition me *args hamesha **kwargs se pehle aata hai.
# Correct: def func(*args, **kwargs):
# Wrong: def func(**kwargs, *args):
# example :
def correct_order(*args, **kwargs):
    print(args)
    print(kwargs)

correct_order(1, 2, a=10, b=20)


# 28.👉⭐ full parameter order :
# Common correct order:
# normal parameters, default parameters, *args, keyword-only parameters, **kwargs
# example :
def full_example(a, b=10, *args, c=20, **kwargs):
    print(a)
    print(b)
    print(args)
    print(c)
    print(kwargs)

full_example(1, 2, 3, 4, c=5, name="Alice")


# 29.👉⭐ positional arguments go to *args :
# Function call me normal positional values *args me tuple ke roop me collect hoti hain.
# example :
def collect_positional(*args):
    print(args)

collect_positional("A", "B", "C")


# 30.👉⭐ keyword arguments go to **kwargs :
# Function call me name=value wali values **kwargs me dictionary ke roop me collect hoti hain.
# example :
def collect_keyword(**kwargs):
    print(kwargs)

collect_keyword(name="Alice", course="Python")


# 31.👉⭐ positional and keyword together :
# Positional arguments pehle likhe jate hain.
# Keyword arguments baad me likhe jate hain.
# example :
def collect_both(*args, **kwargs):
    print(args)
    print(kwargs)

collect_both(1, 2, 3, name="Alice", age=20)


# 32.👉⭐ positional after keyword mistake :
# Keyword argument ke baad normal positional argument nahi likh sakte.
# example commented :
# def show(*args, **kwargs):
#     print(args, kwargs)
#
# show(1, name="Alice", 2)                   # wrong syntax


# 33.👉⭐ duplicate argument mistake :
# Same parameter ko positional aur keyword dono se value dene par error hota hai.
# example commented :
# def greet(name, **kwargs):
#     print(name)
#
# greet("Alice", name="Bob")                 # wrong, name got multiple values


# 34.👉⭐ unexpected keyword without **kwargs :
# Agar function me **kwargs nahi hai, to unknown keyword argument error deta hai.
# example :
def show_name(name):
    print(name)

show_name(name="Alice")                      # correct
# show_name(username="Alice")                # wrong, username unexpected keyword hai


# 35.👉⭐ **kwargs accepts unexpected keywords :
# Agar function me **kwargs hai, to unknown keyword arguments collect ho sakte hain.
# example :
def show_name_safe(name, **kwargs):
    print(name)
    print(kwargs)

show_name_safe(name="Alice", username="alice123")


# 36.👉⭐ argument unpacking using * :
# Function call me list/tuple ko * se unpack kar sakte hain.
# List/tuple ke items separate positional arguments ban jate hain.
# example :
def add(a, b, c):
    print(a + b + c)

numbers = [10, 20, 30]
add(*numbers)                                # same as add(10, 20, 30)


# 37.👉⭐ tuple unpacking using * :
# Tuple ko bhi * se unpack kar sakte hain.
# example :
def multiply(a, b):
    print(a * b)

values = (5, 4)
multiply(*values)


# 38.👉⭐ multiple unpacking using * :
# Ek function call me multiple lists/tuples unpack kar sakte hain.
# example :
def show_four(a, b, c, d):
    print(a, b, c, d)

first = [1, 2]
second = [3, 4]
show_four(*first, *second)


# 39.👉⭐ unpacking count must match :
# Agar function fixed parameters leta hai, to unpacked values ki count match honi chahiye.
# example commented :
# def add(a, b):
#     print(a + b)
#
# numbers = [10, 20, 30]
# add(*numbers)                              # wrong, 3 values for 2 parameters


# 40.👉⭐ unpacking extra values into *args :
# Agar function me *args hai, to unpacked extra values accept ho sakti hain.
# example :
def add_many(*numbers):
    print(sum(numbers))

numbers = [10, 20, 30, 40]
add_many(*numbers)


# 41.👉⭐ dictionary unpacking using ** :
# Function call me dictionary ko ** se unpack kar sakte hain.
# Dictionary ke key-value pairs keyword arguments ban jate hain.
# example :
def student(name, age):
    print(name, age)

data = {"name": "Alice", "age": 20}
student(**data)                              # same as student(name="Alice", age=20)


# 42.👉⭐ dictionary keys must match :
# Agar function me **kwargs nahi hai, to dictionary keys parameter names se match honi chahiye.
# example :
def course_info(name, course):
    print(name, course)

details = {"name": "Alice", "course": "Python"}
course_info(**details)


# 43.👉⭐ extra dictionary keys with **kwargs :
# Agar function me **kwargs hai, to extra dictionary keys collect ho sakti hain.
# example :
def course_info_safe(name, **details):
    print(name)
    print(details)

details = {"name": "Alice", "course": "Python", "city": "Delhi"}
course_info_safe(**details)


# 44.👉⭐ dictionary keys should be strings :
# ** unpacking ke liye dictionary keys strings honi chahiye.
# example :
def show_data(**kwargs):
    print(kwargs)

show_data(**{"name": "Alice", "age": 20})
# show_data(**{1: "one"})                    # wrong, key string nahi hai


# 45.👉⭐ multiple dictionary unpacking :
# Ek function call me multiple dictionaries unpack kar sakte hain.
# Duplicate keys avoid karo.
# example :
def show_profile(name, age, course):
    print(name, age, course)

basic = {"name": "Alice"}
extra = {"age": 20, "course": "Python"}
show_profile(**basic, **extra)


# 46.👉⭐ duplicate keys in dictionary unpacking mistake :
# Agar same key do jagah se aati hai, to duplicate argument error hota hai.
# example commented :
# def show_user(name):
#     print(name)
#
# first = {"name": "Alice"}
# second = {"name": "Bob"}
# show_user(**first, **second)               # wrong


# 47.👉⭐ explicit keyword with ** unpacking :
# Explicit keyword aur dictionary unpacking together use kar sakte hain.
# Duplicate key nahi honi chahiye.
# example :
def show_order(item, quantity, price):
    print(item, quantity, price)

order_data = {"quantity": 2, "price": 100}
show_order(item="Pen", **order_data)


# 48.👉⭐ explicit duplicate with ** unpacking mistake :
# Same parameter ko explicit keyword aur dictionary dono se value dena wrong hai.
# example commented :
# def show_order(item, quantity):
#     print(item, quantity)
#
# data = {"item": "Pen", "quantity": 2}
# show_order(item="Book", **data)            # wrong, item got multiple values


# 49.👉⭐ * in function definition vs * in function call :
# Function definition me *args arguments ko collect karta hai.
# Function call me * iterable ko unpack karta hai.
# Dono ka meaning place ke according change hota hai.
# example :
def collect(*args):                          # collect
    print(args)

values = [1, 2, 3]
collect(*values)                             # unpack


# 50.👉⭐ ** in function definition vs ** in function call :
# Function definition me **kwargs keyword arguments collect karta hai.
# Function call me ** dictionary ko unpack karta hai.
# example :
def collect_keywords(**kwargs):              # collect
    print(kwargs)

data = {"name": "Alice", "age": 20}
collect_keywords(**data)                     # unpack


# 51.👉⭐ *args with return value :
# *args se received values process karke return kar sakte hain.
# example :
def max_number(*numbers):
    return max(numbers)

print(max_number(10, 50, 20))


# 52.👉⭐ **kwargs with return value :
# **kwargs se received key-value data process karke return kar sakte hain.
# example :
def make_sentence(**words):
    return words["subject"] + " is learning " + words["course"]

print(make_sentence(subject="Alice", course="Python"))


# 53.👉⭐ *args with if condition :
# args empty hai ya nahi check karke condition use kar sakte hain.
# example :
def has_arguments(*args):
    return len(args) > 0

print(has_arguments())                       # this will print False
print(has_arguments(10))                     # this will print True


# 54.👉⭐ **kwargs with if condition :
# kwargs me specific key exist karti hai ya nahi check kar sakte hain.
# example :
def has_course(**kwargs):
    return "course" in kwargs

print(has_course(name="Alice"))
print(has_course(name="Alice", course="Python"))


# 55.👉⭐ *args inside loop :
# *args tuple par loop chala kar values process kar sakte hain.
# example :
def print_squares(*numbers):
    for number in numbers:
        print(number * number)

print_squares(2, 3, 4)


# 56.👉⭐ **kwargs inside loop :
# **kwargs dictionary par loop chala kar key-value pairs process kar sakte hain.
# example :
def print_details(**details):
    for key, value in details.items():
        print(key, value)

print_details(name="Alice", age=20)


# 57.👉⭐ passing *args to another function :
# Ek function ke args ko dusre function me * se forward kar sakte hain.
# example :
def add_three(a, b, c):
    return a + b + c

def call_add(*args):
    return add_three(*args)

print(call_add(10, 20, 30))


# 58.👉⭐ passing **kwargs to another function :
# Ek function ke kwargs ko dusre function me ** se forward kar sakte hain.
# example :
def create_student(name, age):
    return name + " " + str(age)

def call_create_student(**kwargs):
    return create_student(**kwargs)

print(call_create_student(name="Alice", age=20))


# 59.👉⭐ forwarding *args and **kwargs :
# Wrapper functions me *args and **kwargs dono forward karna common hai.
# example :
def original_function(a, b, name="Unknown"):
    print(a, b, name)

def wrapper_function(*args, **kwargs):
    return original_function(*args, **kwargs)

wrapper_function(10, 20, name="Alice")


# 60.👉⭐ decorator with *args and **kwargs :
# Decorator wrapper me *args and **kwargs use karna best practice hai.
# Isse decorated function different arguments accept kar sakta hai.
# example :
def logger(func):
    def wrapper(*args, **kwargs):
        print("Before function")
        result = func(*args, **kwargs)
        print("After function")
        return result
    return wrapper

@logger
def add_numbers(a, b):
    return a + b

print(add_numbers(10, b=20))


# 61.👉⭐ *args in higher-order function :
# Higher-order function me received args ko callback/function ko pass kar sakte hain.
# example :
def apply_function(func, *args):
    return func(*args)

def multiply(a, b):
    return a * b

print(apply_function(multiply, 5, 4))


# 62.👉⭐ **kwargs in higher-order function :
# Higher-order function me kwargs ko callback/function ko pass kar sakte hain.
# example :
def apply_keyword_function(func, **kwargs):
    return func(**kwargs)

def introduce(name, city):
    return name + " lives in " + city

print(apply_keyword_function(introduce, name="Alice", city="Delhi"))


# 63.👉⭐ *args in lambda call :
# Lambda function ko unpacked args ke sath call kar sakte hain.
# example :
add = lambda a, b: a + b
numbers = (10, 20)
print(add(*numbers))


# 64.👉⭐ **kwargs in lambda call :
# Lambda function ko unpacked kwargs ke sath call kar sakte hain.
# example :
greet = lambda name, message: message + ", " + name
data = {"name": "Alice", "message": "Hello"}
print(greet(**data))


# 65.👉⭐ *args in recursive function :
# Recursive function me *args optional extra data carry kar sakta hai.
# example :
def recursive_sum(*numbers):
    if len(numbers) == 0:
        return 0
    return numbers[0] + recursive_sum(*numbers[1:])

print(recursive_sum(1, 2, 3, 4))


# 66.👉⭐ **kwargs in recursive function :
# Recursive function me kwargs settings carry kar sakta hai.
# example :
def countdown(number, **settings):
    step = settings.get("step", 1)
    if number <= 0:
        return "Done"
    print(number)
    return countdown(number - step, **settings)

print(countdown(3, step=1))


# 67.👉⭐ *args in instance method :
# Instance method me self ke baad *args use kar sakte hain.
# example :
class Calculator:
    def add_all(self, *numbers):
        return sum(numbers)

calc = Calculator()
print(calc.add_all(10, 20, 30))


# 68.👉⭐ **kwargs in instance method :
# Instance method me self ke baad **kwargs use kar sakte hain.
# example :
class Profile:
    def update(self, **details):
        print(details)

profile = Profile()
profile.update(name="Alice", age=20)


# 69.👉⭐ *args and **kwargs in class method :
# Class method me cls ke baad *args and **kwargs use ho sakte hain.
# example :
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def create(cls, *args, **kwargs):
        return cls(*args, **kwargs)

student1 = Student.create("Alice", age=20)
print(student1.name, student1.age)


# 70.👉⭐ *args and **kwargs in static method :
# Static method normal function ki tarah *args and **kwargs use kar sakta hai.
# example :
class MathHelper:
    @staticmethod
    def add(*numbers, **settings):
        total = sum(numbers)
        if settings.get("double", False):
            total = total * 2
        return total

print(MathHelper.add(10, 20, double=True))


# 71.👉⭐ *args in generator function :
# Generator function me *args use karke values one by one yield kar sakte hain.
# example :
def generate_values(*values):
    for value in values:
        yield value

for value in generate_values("A", "B", "C"):
    print(value)


# 72.👉⭐ **kwargs in generator function :
# Generator function me kwargs ke key-value pairs yield kar sakte hain.
# example :
def generate_details(**details):
    for key, value in details.items():
        yield key, value

for item in generate_details(name="Alice", age=20):
    print(item)


# 73.👉⭐ *args and **kwargs in async function :
# Async function me bhi *args and **kwargs allowed hain.
# Return value lene ke liye await use hota hai.
# example :
import asyncio

async def async_show(*args, **kwargs):
    print(args)
    print(kwargs)
    return "Done"

async def main():
    result = await async_show(10, 20, name="Alice")
    print(result)

asyncio.run(main())


# 74.👉⭐ args and kwargs with type hints :
# *args and **kwargs ke type hints likh sakte hain.
# *args: int ka matlab har positional argument int expected hai.
# **kwargs: str ka matlab har keyword value str expected hai.
# example :
def typed_example(*args: int, **kwargs: str) -> None:
    print(args)
    print(kwargs)

typed_example(1, 2, 3, name="Alice", course="Python")


# 75.👉⭐ args and kwargs in real wrapper pattern :
# Real projects me wrapper/logging/timing/retry functions me *args and **kwargs ka use bahut common hota hai.
# Isse wrapper original function ki signature ko flexible tarike se support karta hai.
# example :
def retry_once(func, *args, **kwargs):
    try:
        return func(*args, **kwargs)
    except Exception:
        return func(*args, **kwargs)

def divide(a, b):
    return a / b

print(retry_once(divide, 10, b=2))


# 76.👉⭐ common mistake: using args without star :
# Agar function definition me args ke pehle * nahi lagaya,
# to args normal single parameter ban jayega.
# example commented :
# def show(args):
#     print(args)
#
# show(1, 2, 3)                              # wrong, show only one argument leta hai


# 77.👉⭐ common mistake: using kwargs without double star :
# Agar kwargs ke pehle ** nahi lagaya,
# to kwargs normal single parameter ban jayega.
# example commented :
# def show(kwargs):
#     print(kwargs)
#
# show(name="Alice")                         # wrong, kwargs keyword parameter exist nahi karta


# 78.👉⭐ common mistake: wrong order in definition :
# **kwargs function definition me last me aata hai.
# **kwargs ke baad normal parameter nahi likh sakte.
# example commented :
# def wrong(**kwargs, name):
#     print(name, kwargs)                    # wrong syntax


# 79.👉⭐ common mistake: thinking *args accepts keyword arguments :
# *args sirf positional arguments collect karta hai.
# Keyword arguments **kwargs me collect hote hain.
# example :
def only_args(*args):
    print(args)

only_args(1, 2, 3)
# only_args(name="Alice")                    # wrong, **kwargs nahi hai


# 80.👉⭐ common mistake: thinking **kwargs accepts positional arguments :
# **kwargs sirf keyword arguments collect karta hai.
# Positional arguments accept karne ke liye normal parameters ya *args chahiye.
# example :
def only_kwargs(**kwargs):
    print(kwargs)

only_kwargs(name="Alice")
# only_kwargs(10, 20)                        # wrong, positional arguments allowed nahi


# 81.👉⭐ when to use *args :
# Jab function ko variable number of positional values accept karni ho,
# jaise add_all(1, 2, 3, 4), tab *args useful hota hai.
# example :
def min_value(*numbers):
    return min(numbers)

print(min_value(10, 5, 20))


# 82.👉⭐ when to use **kwargs :
# Jab function ko optional named settings/details accept karni ho,
# jaise name, age, city, course, tab **kwargs useful hota hai.
# example :
def build_user(**details):
    return details

print(build_user(name="Alice", age=20, city="Delhi"))


# 83.👉⭐ when to use both *args and **kwargs :
# Jab wrapper/decorator/callback ko any positional and any keyword arguments forward karne ho,
# tab *args and **kwargs together useful hote hain.
# example :
def call_any_function(func, *args, **kwargs):
    return func(*args, **kwargs)

def subtract(a, b):
    return a - b

print(call_any_function(subtract, 10, b=3))


# 🔥 important notes :
# 1. *args unknown number of positional arguments collect karta hai.
# 2. **kwargs unknown number of keyword arguments collect karta hai.
# 3. *args function ke andar tuple hota hai.
# 4. **kwargs function ke andar dictionary hota hai.
# 5. args aur kwargs naam convention hain, compulsory nahi hain.
# 6. * important hai args ke liye, ** important hai kwargs ke liye.
# 7. *args sirf positional arguments collect karta hai.
# 8. **kwargs sirf keyword arguments collect karta hai.
# 9. Function definition me *args hamesha **kwargs se pehle aata hai.
# 10. Common order: normal parameters, default parameters, *args, keyword-only parameters, **kwargs.
# 11. *args ke baad named parameters keyword-only ban jate hain.
# 12. Function call me * iterable ko unpack karta hai.
# 13. Function call me ** dictionary ko unpack karta hai.
# 14. Definition me * collect karta hai, call me * unpack karta hai.
# 15. Definition me ** collect karta hai, call me ** unpack karta hai.
# 16. ** unpacking ke keys strings honi chahiye.
# 17. Dictionary keys parameter names se match honi chahiye, agar **kwargs nahi hai.
# 18. Duplicate argument values error deti hain.
# 19. Decorator wrapper me *args and **kwargs use karna common best practice hai.
# 20. Wrapper function args and kwargs ko original function me forward kar sakta hai.
# 21. *args and **kwargs functions ko flexible banate hain.
# 22. Flexibility ke chakkar me readability kharab nahi karni chahiye.
# 23. Agar fixed parameters enough hain to unnecessary *args/**kwargs use mat karo.
# 24. kwargs.get() missing key ke liye safer hota hai.
# 25. Methods, lambda, recursion, generator aur async functions me bhi *args/**kwargs use ho sakte hain.


# 👉 all topic names only :
# *args
# args name convention
# *args stores values as tuple
# function without *args
# function with *args
# empty *args
# looping through *args
# indexing *args
# length of *args
# *args with numbers
# *args with strings
# normal parameter with *args
# multiple normal parameters with *args
# default parameter before *args
# keyword-only parameter after *args
# required keyword-only parameter after *args
# **kwargs
# kwargs name convention
# **kwargs stores values as dictionary
# empty **kwargs
# looping through **kwargs
# accessing value from **kwargs
# using get() with **kwargs
# normal parameter with **kwargs
# default parameter with **kwargs
# *args and **kwargs together
# correct order of *args and **kwargs
# full parameter order
# positional arguments go to *args
# keyword arguments go to **kwargs
# positional and keyword together
# positional after keyword mistake
# duplicate argument mistake
# unexpected keyword without **kwargs
# **kwargs accepts unexpected keywords
# argument unpacking using *
# tuple unpacking using *
# multiple unpacking using *
# unpacking count must match
# unpacking extra values into *args
# dictionary unpacking using **
# dictionary keys must match
# extra dictionary keys with **kwargs
# dictionary keys should be strings
# multiple dictionary unpacking
# duplicate keys in dictionary unpacking mistake
# explicit keyword with ** unpacking
# explicit duplicate with ** unpacking mistake
# * in function definition vs * in function call
# ** in function definition vs ** in function call
# *args with return value
# **kwargs with return value
# *args with if condition
# **kwargs with if condition
# *args inside loop
# **kwargs inside loop
# passing *args to another function
# passing **kwargs to another function
# forwarding *args and **kwargs
# decorator with *args and **kwargs
# *args in higher-order function
# **kwargs in higher-order function
# *args in lambda call
# **kwargs in lambda call
# *args in recursive function
# **kwargs in recursive function
# *args in instance method
# **kwargs in instance method
# *args and **kwargs in class method
# *args and **kwargs in static method
# *args in generator function
# **kwargs in generator function
# *args and **kwargs in async function
# args and kwargs with type hints
# args and kwargs in real wrapper pattern
# common mistake: using args without star
# common mistake: using kwargs without double star
# common mistake: wrong order in definition
# common mistake: thinking *args accepts keyword arguments
# common mistake: thinking **kwargs accepts positional arguments
# when to use *args
# when to use **kwargs
# when to use both *args and **kwargs
'''
