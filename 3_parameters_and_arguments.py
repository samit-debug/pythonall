# parameters and arguments in python :
# In this topic we will learn what are parameters and arguments in functions.
# Parameters are written inside function definition.
# Arguments are passed during function call.

# basic example :
def greet(name):                           # name is a parameter
    print("Hello, " + name + "!")

greet("Alice")                            # "Alice" is an argument


# 1.👉parameter :
# Parameter is a variable name written inside the parentheses of function definition.
# Parameter receives the value when the function is called.
# Parameter ko formal parameter bhi bolte hain, kyunki ye function definition wali side hota hai.
# Parameter actual value ko store karne ke liye placeholder ki tarah kaam karta hai.
# Function call hone se pehle parameter ke paas value nahi hoti, call ke time argument se value milti hai.
# example :
def student(name):                         # name is parameter
    print(name)

student("Bob")                             # Bob is argument


# 2.👉argument :
# Argument is the actual value passed to a function during function call.
# Argument ko actual argument bhi bolte hain, kyunki ye real value hoti hai.
# Argument directly value bhi ho sakta hai, variable bhi ho sakta hai, ya expression bhi ho sakta hai.
# Function call ke time argument ki value parameter me assign hoti hai.
# example :
def add(a, b):                              # a and b are parameters
    print(a + b)

add(10, 20)                                 # 10 and 20 are arguments


# 3.👉function without parameter and without argument :
# In this type, function definition has no parameter and function call has no argument.
# example :
def greet():
    print("Hello, World!")

greet()                                     # function call without argument


# 4.👉function with one parameter and one argument :
# In this type, function takes one value during function call.
# example :
def square(number):                         # one parameter
    print(number * number)

square(5)                                   # one argument


# 5.👉function with multiple parameters and multiple arguments :
# In this type, function takes more than one value.
# example :
def student(name, age, course):             # multiple parameters
    print(name + " is " + str(age) + " years old and learning " + course)

student("Alice", 20, "Python")              # multiple arguments


# 6.👉positional arguments :
# Positional arguments are matched according to their position.
# First argument goes to first parameter, second argument goes to second parameter.
# Positional arguments me order bahut important hota hai.
# Agar order galat ho gaya to output ka meaning bhi galat ho sakta hai.
# example :
def introduce(name, city):
    print(name + " lives in " + city)

introduce("Alice", "Delhi")                 # name = Alice, city = Delhi
# introduce("Delhi", "Alice")               # output wrong meaning dega


# 7.👉keyword arguments :
# Keyword arguments are passed using parameter names.
# In keyword arguments, order does not matter.
# Keyword arguments readable hote hain, kyunki call dekhkar pata chal jata hai kaunsi value kis parameter me ja rahi hai.
# Keyword arguments me parameter name exactly same hona chahiye.
# example :
def introduce(name, city):
    print(name + " lives in " + city)

introduce(city="Delhi", name="Alice")        # order changed but output is correct


# 8.👉default parameters :
# Default parameter means giving a default value to a parameter in function definition.
# If argument is not passed, default value will be used.
# Default parameter ko optional parameter bhi bol sakte hain.
# Required parameter hamesha default parameter se pehle likhna chahiye.
# Default value function define hote time create hoti hai, har call par new create nahi hoti.
# example :
def greet(name, message="Good morning"):
    print(message + ", " + name)

greet("Alice")                               # default message will be used
greet("Bob", "Good evening")                 # new message will replace default value
# def greet(message="Hello", name):          # wrong, default parameter ke baad required parameter nahi likh sakte


# 9.👉required parameters :
# Required parameters are those parameters for which arguments must be passed.
# If required argument is missing, Python gives error.
# example :
def add(a, b):                               # a and b are required parameters
    print(a + b)

add(5, 3)                                    # correct function call
# add(5)                                     # wrong, b argument is missing


# 10.👉optional parameters :
# Optional parameters have default values.
# If value is not passed, default value is used.
# example :
def student(name, course="Python"):          # course is optional parameter
    print(name + " is learning " + course)

student("Alice")                             # course default value Python
student("Bob", "Java")                       # course value Java


# 11.👉*args parameter :
# *args is used when we do not know how many positional arguments will be passed.
# It stores extra positional arguments as a tuple.
# *args me args name compulsory nahi hai, lekin convention ke liye args use karte hain.
# *args sirf positional arguments collect karta hai, keyword arguments collect nahi karta.
# Function call me jitne bhi extra positional values aati hain, sab tuple me store ho jati hain.
# example :
def total_marks(*marks):                     # marks is a tuple
    total = 0
    for mark in marks:
        total = total + mark
    print(total)

total_marks(80, 70, 90)                      # this will print 240
total_marks(10, 20, 30, 40)                  # this will print 100


# 12.👉**kwargs parameter :
# **kwargs is used when we do not know how many keyword arguments will be passed.
# It stores extra keyword arguments as a dictionary.
# **kwargs me kwargs name compulsory nahi hai, lekin convention ke liye kwargs use karte hain.
# **kwargs sirf keyword arguments collect karta hai.
# Function ke andar kwargs dictionary hoti hai, isliye key-value pair ke form me data milta hai.
# example :
def student_info(**details):                 # details is a dictionary
    for key, value in details.items():
        print(key, ":", value)

student_info(name="Alice", age=20, course="Python")


# 13.👉normal parameter with *args :
# We can use normal parameter and *args together.
# First normal parameter gets first argument, remaining positional arguments go inside *args.
# example :
def show_subjects(name, *subjects):
    print("Student:", name)
    print("Subjects:", subjects)

show_subjects("Alice", "Math", "Science", "English")


# 14.👉normal parameter with **kwargs :
# We can use normal parameter and **kwargs together.
# Normal parameter gets normal argument and extra keyword arguments go inside **kwargs.
# example :
def show_details(name, **details):
    print("Name:", name)
    print("Details:", details)

show_details("Alice", age=20, course="Python")


# 15.👉*args and **kwargs together :
# We can use *args and **kwargs together in one function.
# *args collects positional arguments and **kwargs collects keyword arguments.
# Jab dono ek sath use karte hain to *args hamesha **kwargs se pehle aata hai.
# Function call me normal positional values args me jati hain aur name=value wali values kwargs me jati hain.
# example :
def show_data(*args, **kwargs):
    print("Positional arguments:", args)
    print("Keyword arguments:", kwargs)

show_data(10, 20, 30, name="Alice", course="Python")


# 16.👉correct order of parameters :
# Correct order is:
# normal parameters, default parameters, *args, keyword-only parameters, **kwargs
# Agar ye order follow nahi karenge to syntax error aa sakta hai.
# Function call ka common order bhi yaad rakho:
# positional arguments, keyword arguments, **dictionary unpacking
# example :
def example(a, b=10, *args, c=20, **kwargs):
    print(a)
    print(b)
    print(args)
    print(c)
    print(kwargs)

example(1, 2, 3, 4, c=5, name="Alice")


# 17.👉arguments unpacking using * :
# We can unpack list or tuple using * during function call.
# * unpacking ka matlab list/tuple ke items ko alag-alag argument bana kar pass karna.
# List/tuple me values ki count function parameters ke count ke according honi chahiye.
# Ek function call me multiple lists/tuples ko bhi * se unpack kar sakte hain.
# example :
def add(a, b, c):
    print(a + b + c)

numbers = [10, 20, 30]
add(*numbers)                               # same as add(10, 20, 30)


# 18.👉arguments unpacking using ** :
# We can unpack dictionary using ** during function call.
# Dictionary keys must match parameter names.
# ** unpacking ka matlab dictionary ke key-value pairs ko keyword arguments bana kar pass karna.
# Dictionary me required keys missing nahi honi chahiye.
# Agar extra key ho aur function me **kwargs nahi hai, to error aayega.
# example :
def student(name, age):
    print(name + " is " + str(age) + " years old.")

details = {"name": "Alice", "age": 20}
student(**details)                          # same as student(name="Alice", age=20)


# 19.👉positional-only parameters :
# Positional-only parameters can be passed only by position.
# In function definition, / is used for positional-only parameters.
# / ke left side wale parameters positional-only hote hain.
# Iska use tab hota hai jab hum nahi chahte ki user parameter name se value pass kare.
# example :
def student(name, age, /):
    print(name + " is " + str(age) + " years old.")

student("Alice", 20)                        # correct
# student(name="Alice", age=20)             # wrong, keyword argument not allowed


# 20.👉keyword-only parameters :
# Keyword-only parameters must be passed using keyword name.
# In function definition, * is used before keyword-only parameters.
# * ke baad wale parameters keyword-only hote hain.
# Isse function call clear ho jata hai, kyunki important values name ke sath pass hoti hain.
# example :
def student(name, *, course):
    print(name + " is learning " + course)

student("Alice", course="Python")           # correct
# student("Alice", "Python")                # wrong, course must be keyword argument


# 21.👉positional and keyword arguments together :
# Positional arguments should come before keyword arguments.
# Ek baar keyword argument start ho gaya to uske baad positional argument nahi likh sakte.
# Positional + keyword mix karna useful hota hai jab kuch values obvious ho aur kuch values ko name ke sath clear karna ho.
# example :
def student(name, age, course):
    print(name + " " + str(age) + " " + course)

student("Alice", 20, course="Python")       # correct
# student(name="Alice", 20, course="Python") # wrong, positional argument after keyword argument


# 22.👉duplicate argument mistake :
# If same parameter gets value two times, Python gives error.
# Ye tab hota hai jab ek hi parameter ko positional se bhi value mil jaye aur keyword se bhi value mil jaye.
# example :
def greet(name):
    print("Hello, " + name)

greet("Alice")                              # correct
# greet("Alice", name="Bob")                # wrong, name gets value two times


# 23.👉too many arguments mistake :
# If we pass more arguments than parameters, Python gives error.
# Jab function me *args nahi hota, tab extra positional arguments allowed nahi hote.
# example :
def add(a, b):
    print(a + b)

add(10, 20)                                 # correct
# add(10, 20, 30)                           # wrong, too many arguments


# 24.👉too few arguments mistake :
# If we pass fewer arguments than required parameters, Python gives error.
# Required parameter ke liye value pass karna zaroori hota hai.
# Default parameter ke liye value pass na karein to bhi chalega.
# example :
def add(a, b):
    print(a + b)

add(10, 20)                                 # correct
# add(10)                                   # wrong, b argument missing


# 25.👉mutable argument :
# If we pass a list or dictionary to a function, function can change the original object.
# Python me object ka reference pass hota hai.
# Agar mutable object ke andar change karenge, jaise append/update, to original object change ho sakta hai.
# example :
def add_item(items):
    items.append("Python")

subjects = ["Math", "Science"]
add_item(subjects)
print(subjects)                             # original list changed


# 26.👉mutable default parameter mistake :
# We should not use mutable default values like list or dictionary directly.
# Because same object is reused in multiple function calls.
# Default value function define hote time ek baar create hoti hai.
# Isliye list/dictionary default me dene se purani values next call me bhi reh sakti hain.
# wrong example :
def add_student_wrong(name, students=[]):
    students.append(name)
    return students

print(add_student_wrong("Alice"))
print(add_student_wrong("Bob"))             # Bob will be added in same old list


# 27.👉correct way for mutable default parameter :
# Use None as default value and create list inside function.
# None ek signal ki tarah use hota hai ki user ne list pass nahi ki.
# Fir function ke andar fresh/new list create karte hain.
# example :
def add_student(name, students=None):
    if students is None:
        students = []
    students.append(name)
    return students

print(add_student("Alice"))
print(add_student("Bob"))                   # new list will be created


# 28.👉parameter scope :
# Parameters are local variables of a function.
# They can be used only inside that function.
# Agar parameter ka naam outside variable jaisa ho, to function ke andar parameter ko priority milti hai.
# Function ke andar parameter ko new value dene se outside variable directly change nahi hota.
# example :
def show_name(name):
    print(name)                             # name can be used inside function

show_name("Alice")
# print(name)                               # wrong, name is not available outside function


# 29.👉argument value does not change immutable object :
# Immutable objects like int, float, string cannot be changed directly inside function.
# Agar function ke andar number/string ko new value assign karte hain, to local parameter change hota hai.
# Outside wala original variable same rehta hai.
# example :
def change_number(number):
    number = number + 10
    print("Inside function:", number)

x = 5
change_number(x)
print("Outside function:", x)               # original x will remain 5


# 30.👉argument value can change mutable object :
# Mutable objects like list and dictionary can be changed inside function.
# Mutable object me in-place change hota hai, jaise append(), remove(), update().
# Isliye function call ke baad outside object me bhi change dikh sakta hai.
# example :
def change_list(items):
    items.append(100)

numbers = [10, 20]
change_list(numbers)
print(numbers)                              # original list changed


# 31.👉type hints in parameters :
# Type hints show what type of argument should be passed.
# Type hints are for readability, Python does not force them strictly.
# Type hints code ko readable banate hain aur editor ko help karte hain.
# Example: a: int ka matlab expected argument integer hai.
# example :
def add(a: int, b: int) -> int:
    return a + b

print(add(10, 20))


# 32.👉default argument with type hint :
# We can use default values with type hints also.
# example :
def greet(name: str, message: str = "Hello") -> str:
    return message + ", " + name

print(greet("Alice"))


# 33.👉parameter name should be meaningful :
# Parameter name should explain what value it stores.
# example :
def calculate_area(length, width):
    return length * width

print(calculate_area(5, 3))


# 34.👉using return with arguments :
# Function can receive arguments, process them, and return a result.
# example :
def multiply(a, b):
    return a * b

result = multiply(5, 4)
print(result)


# 35.👉passing function as argument :
# A function can also be passed as an argument to another function.
# example :
def square(number):
    return number * number

def apply_function(func, value):
    return func(value)

print(apply_function(square, 5))


# 36.👉lambda as argument :
# Lambda function can be passed as an argument directly.
# example :
def apply_function(func, value):
    return func(value)

print(apply_function(lambda n: n + 10, 5))


# 37.👉list as argument :
# We can pass list as an argument to a function.
# example :
def show_items(items):
    for item in items:
        print(item)

show_items(["Pen", "Book", "Pencil"])


# 38.👉dictionary as argument :
# We can pass dictionary as an argument to a function.
# example :
def show_student(student):
    print(student["name"])
    print(student["age"])

student_data = {"name": "Alice", "age": 20}
show_student(student_data)


# 39.👉object as argument :
# We can pass object as an argument to a function.
# example :
class Student:
    def __init__(self, name):
        self.name = name

def show_student_name(student):
    print(student.name)

student1 = Student("Alice")
show_student_name(student1)


# 40.👉argument evaluation before function call :
# Arguments are evaluated first, then function is called.
# Agar argument me expression hai jaise 5 + 10, to pehle expression solve hoga.
# Uske baad result function ke parameter me jayega.
# example :
def show_result(value):
    print(value)

show_result(5 + 10)                         # first 5 + 10 becomes 15, then function is called


# important notes :
# 1. Parameters are written in function definition.
# 2. Arguments are passed during function call.
# 3. Positional arguments depend on order.
# 4. Keyword arguments depend on parameter name.
# 5. Default parameter gives a default value.
# 6. *args stores extra positional arguments as tuple.
# 7. **kwargs stores extra keyword arguments as dictionary.
# 8. Use * to unpack list or tuple during function call.
# 9. Use ** to unpack dictionary during function call.
# 10. Positional arguments should come before keyword arguments.
# 11. Avoid mutable default values like list and dictionary.
# 12. Parameters are local variables inside function.
# 13. Default values are created only once when function is defined.
# 14. Use None when default value should be a new list or dictionary every time.
# 15. / makes parameters positional-only.
# 16. * makes parameters keyword-only.
# 17. Dictionary unpacking keys must match parameter names.
# 18. Function arguments are evaluated before function call.
# 19. Python passes object references as arguments.


# all topic names only :
# parameter
# argument
# function without parameter and without argument
# function with one parameter and one argument
# function with multiple parameters and multiple arguments
# positional arguments
# keyword arguments
# default parameters
# required parameters
# optional parameters
# *args parameter
# **kwargs parameter
# normal parameter with *args
# normal parameter with **kwargs
# *args and **kwargs together
# correct order of parameters
# arguments unpacking using *
# arguments unpacking using **
# positional-only parameters
# keyword-only parameters
# positional and keyword arguments together
# duplicate argument mistake
# too many arguments mistake
# too few arguments mistake
# mutable argument
# mutable default parameter mistake
# correct way for mutable default parameter
# parameter scope
# immutable object as argument
# mutable object as argument
# type hints in parameters
# default argument with type hint
# meaningful parameter name
# using return with arguments
# passing function as argument
# lambda as argument
# list as argument
# dictionary as argument
# object as argument
# argument evaluation before function call
