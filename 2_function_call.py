'''# function defined and calling : in this topic we will see how to call a function and how to pass arguments to a function
   # function call : to call a function we need to use the function name followed by parentheses () and
   if the function has parameters then we need to pass the arguments(input) inside the parentheses
    # example :
   def greet(name):      # function definition with a parameter 'name'
       print("Hello, " + name + "!") # function body that uses the parameter 'name' to print a greeting message


   greet("Alice") # function call with the argument "Alice", this will print "Hello, Alice!"
   greet("Bob")   # function call with the argument "Bob", this will print "Hello, Bob!"



```
# type of function call : there are different types of function calls in python, we will see some of them in this topic
# 1.👉simple calling : in this type of function call we simply use the function name followed by parentheses, without any arguments.
def greet():
    print("Hello, World!") # function body that prints a greeting message
greet()                    # simple function call, this will print "Hello, World!"

#2.👉calling with arguments : in this type of function call we pass arguments to the function,
# the arguments can be of any data type like string, integer, list, etc.

def greet(name):                   # function definition with a parameter 'name'
    print("Hello, " + name + "!")  # function body that uses the parameter 'name' to print a greeting message

greet("Alice")                     # function call with the argument "Alice", this will print "Hello, Alice!"
greet("Bob")                       # function call with the argument "Bob", this will print "Hello, Bob!"

#3.👉calling with multiple arguments : in this type of function call we can pass multiple arguments to the function, the arguments are separated by commas.

def greet(name, age):               # function definition with parameters 'name' and 'age'
    print("Hello, " + name + "! You are " + str(age) + " years old.")  # function body that uses the parameters

greet("Alice", 30)                  # function call with the arguments "Alice" and 30
greet("Bob", 25)                    # function call with the arguments "Bob" and 25

#4.👉calling with keyword arguments : in this type of function call we can pass arguments to the function using the parameter names, this is called keyword arguments
def greet(name, age):
    print("Hello, " + name + "! You are " + str(age) + " years old.")

greet(age=30, name="Alice")  # function call with keyword arguments
greet(age=25, name="Bob")    # function call with keyword arguments



#5.👉calling with default arguments : in this type of function call
# we can define default values for the parameters in the function definition,
# if we do not pass any argument for that parameter then the default value will be used.
def greet(name, age=18):               # function definition with a default value for 'age'
    print("Hello, " + name + "! You are " + str(age) + " years old.")

greet("Alice")                          # function call with only the 'name' argument
greet("Bob", 25)                        # function call with both arguments


#6.👉calling with variable-length arguments : in this type of function call
# we can pass a variable number of arguments to the function,
# this is done using  by to types of variable-length arguments in python,
# 1.▶⭐⭐ *args for non-keyword arguments and take multiple positional arguments as a tuple⭐⭐
# 2.▶⭐⭐ **kwargs for keyword arguments and take multiple keyword arguments as a dictionary⭐⭐

#examle 1.▶⭐ using *args for non-keyword variable-length arguments⭐
def greet(*names):                     # function definition with variable-length arguments
    for name in names:                  # loop through the variable-length arguments
        print("Hello, " + name + "!")   # print a greeting message for each name

greet("Alice", "Bob", "Charlie")       # function call with multiple arguments
#example 2.▶⭐ using **kwargs for keyword variable-length arguments⭐
def greet(**kwargs):                    # function definition with variable-length keyword arguments
    for key, value in kwargs.items():     # loop through the variable-length keyword arguments
        print("Hello, " + value + "!")   # print a greeting message for each value
greet(name1="Alice", name2="Bob", name3="Charlie")  # function call with multiple keyword arguments
'''
#6.👉calling with lambda function : in this type of function call we can use lambda functions to create anonymous functions,
# these functions are defined without a name and can be used for short-term purposes .
#example :
greet = lambda name: print("Hello, " + name + "!")  # lambda function that takes a parameter 'name' and prints a greeting message
greet("Alice")  # function call with the argument "Alice", this will print "Hello, Alice!"
greet("Bob")    # function call with the argument "Bob", this will print "Hello, Bob!"
#7.👉calling with recursive function : in this type of function call a function calls itself, this is called recursion
# example :
def factorial(n):                      # function definition for calculating factorial
    if n == 0:                          # base case for recursion
        return 1
    else:
        return n * factorial(n - 1)     # recursive call to the function
print(factorial(5))  # function call to calculate factorial of 5, this will print 120
#8.👉calling with higher-order function : in this type of function call we can pass a function as an argument to another function, this is called higher-order function
def greet(name):                       # function definition for greeting
    return "Hello, " + name + "!"      # return a greeting message
def call_function(func, name):         # function definition for calling another function
    return func(name)                 # call the passed function with the name argument
print(call_function(greet, "Alice"))  # function call to call_function with greet as
# the function argument and "Alice" as the name argument, this will print "Hello, Alice!"

#9.👉calling with anonymous function : in this type of function call
# we can use anonymous functions to create functions without a name,
# these functions are defined using the lambda keyword and can be used for short-term purposes
# example :
greet = lambda name: print("Hello, " + name + "!")  # anonymous function that takes a parameter 'name' and prints a greeting message
greet("Alice")  # function call with the argument "Alice", this will print "Hello, Alice!"
greet("Bob")    # function call with the argument "Bob", this will print "Hello, Bob!"

#10.👉calling with method : in this type of function call we can call a method of a class, a method is a function that is defined inside a class and can be called on an instance of the clas
class Person:                           # class definition for Person
    def __init__(self, name):          # constructor method to initialize the name attribute
        self.name = name
    def greet(self):                   # method definition for greeting
        print("Hello, " + self.name + "!")  # print a greeting message using the name attribute
person1 = Person("Alice")             # create an instance of the Person class with the name "Alice"
person1.greet()                       # method call on the person1 instance, this will print "Hello, Alice!"

#11.👉calling with class method : in this type of function call we can call a class method, a class method is a method that is defined with the @classmethod decorator and can be called on the class itself rather than on an instance of the class
class Person:                           # class definition for Person
    name = "Unknown"                    # class attribute for name
    @classmethod                        # decorator to define a class method
    def greet(cls):                     # class method definition for greeting
        print("Hello, " + cls.name + "!")  # print a greeting message using the class attribute name
Person.greet()                       # class method call on the Person class, this will print "Hello, Unknown!"

    #12.👉calling with static method : in this type of function call we can call a static method, a static method is a method that is defined with the @staticmethod decorator and does not take any parameters, it can be called on the class itself rather than on an instance of the clas
class Person:                           # class definition for Person
    @staticmethod                        # decorator to define a static method
    def greet():                         # static method definition for greeting
        print("Hello, World!")           # print a greeting message
Person.greet()                       # static method call on the Person class, this will print "Hello, World!"
        #13.👉calling with instance method : in this type of function call we can call an instance method, an instance method is a method that is defined without any decorators and can be called on an instance of the clas
class Person:                           # class definition for Person
    def __init__(self, name):          # constructor method to initialize the name attribute
        self.name = name
    def greet(self):                   # instance method definition for greeting
        print("Hello, " + self.name + "!")  # print a greeting message using the name attribute
person1 = Person("Alice")             # create an instance of the Person class with the name "Alice"
person1.greet()                       # instance method call on the person1 instance, this will print "Hello, Alice!"

    #14.👉calling with class instantiation : in this type of function call we can call a class by creating an instance of the class, this is called class instantiation
class Person:                           # class definition for Person
    def __init__(self, name):          # constructor method to initialize the name attribute
        self.name = name
    def greet(self):                   # method definition for greeting
        print("Hello, " + self.name + "!")  # print a greeting message using the name attribute
        # class instantiation by creating an instance of the Person class with the name "Alice"
person1 = Person("Alice")
person1.greet()                       # method call on the person1 instance, this will print "Hello, Alice!"
#15.👉calling with function composition : in this type of function call we can call a function inside another function, this is called function compositio

def greet(name):                       # function definition for greeting
    return "Hello, " + name + "!"      # return a greeting message
def call_function(func, name):         # function definition for calling another function
    return func(name)                 # call the passed function with the name argument
print(call_function(greet, "Alice"))  # function call to call_function with greet as the function argument and "Alice" as the name argument, this will print "Hello, Alice!"
        #16.👉calling with function chaining : in this type of function call we can call multiple functions in a chain, this is called function chaining
def greet(name):                       # function definition for greeting
    return "Hello, " + name + "!"      # return a greeting message
def call_function(func, name):         # function definition for calling another function
    return func(name)                 # call the passed function with the name argument
print(call_function(greet, "Alice").upper())  # function call to call_function
#with greet as the function argument and "Alice" as the name argument,
# this will print "HELLO, ALICE!" by chaining the upper() method to convert the greeting message to uppercase

#17.👉calling with function decorator : in this type of function call we can use function decorators to modify the behavior of a function, a function decorator is a function that takes another function as an argument and returns a modified version of that function
def decorator(func):                    # function definition for a decorator
    def wrapper(name):                   # inner function that will modify the behavior of the original function
        print("Before calling the function")  # code to execute before calling the original function
        func(name)                       # call the original function with the name argument
        print("After calling the function")   # code to execute after calling the original function
    return wrapper                       # return the modified function
@decorator                             # use the decorator to modify the behavior of the greet function
def greet(name):                       # function definition for greeting
    print("Hello, " + name + "!")      # print a greeting message using the name argument
greet("Alice")  # function call to greet with the argument "Alice", this will print:
# Before calling the function
# Hello, Alice!
# After calling the function
#18.👉calling with function return value : in this type of function call we can call a function and use its return value, a function can return a value using the return statement, we can use this return value in another part of our code
def greet(name):                       # function definition for greeting
    return "Hello, " + name + "!"      # return a greeting message using the name argument
greeting_message = greet("Alice")  # function call to greet with the argument "Alice" and store the return value in a variable
print(greeting_message)  # print the greeting message, this will print "Hello, Alice!"
        #19.👉calling with function arguments unpacking : in this type of function call we can unpack the arguments from a list or a dictionary and pass them to a function, this is called function arguments unpacking
def greet(name, age):               # function definition for greeting
    print("Hello, " + name + "! You are " + str(age) + " years old.")  # print a greeting message using the name and age arguments
args = ["Alice", 30]              # create a list of arguments
greet(*args)                     # unpack the arguments from the list and pass them to the greet function, this will print "Hello, Alice! You are 30 years old."
kwargs = {"name": "Bob", "age": 25}  # create a dictionary of arguments
greet(**kwargs)                    # unpack the arguments from the dictionary and pass them to the greet function, this will print "Hello, Bob! You are 25 years old."

#20.👉calling with function as an argument : in this type of function call we can pass a function as an argument to another function, this is called higher-order function
def greet(name):                       # function definition for greeting
    return "Hello, " + name + "!"      # return a greeting message using the name argument
def call_function(func, name):         # function definition for calling another function
    return func(name)                 # call the passed function with the name argument
print(call_function(greet, "Alice"))  # function call to call_function with greet as the function argument and "Alice" as the name argument, this will print "Hello, Alice!"
        #21.👉calling with function as a return value : in this type of function call we can return a function from another function, this is called higher-order functio   n
def greet(name):                       # function definition for greeting
    return "Hello, " + name + "!"      # return a greeting message using the name argument
def get_greet_function():              # function definition for getting a greet function
    return greet                       # return the greet function
greet_function = get_greet_function()  # function call to get_greet_function and store the returned function in a variable
print(greet_function("Alice"))  # function call to the returned greet function with the argument "Alice", this will print "Hello, Alice!"
        #22.👉calling with function as a lambda function : in this type of function call we can use lambda functions to create anonymous functions and pass them as arguments to other functions
def call_function(func, name):         # function definition for calling another function
    return func(name)                # call the passed function with the name argument
print(call_function(lambda name: "Hello, " + name + "!", "Alice"))  # lambda function ko direct argument ke roop me pass kiya

#23.👉calling with built-in function : in this type of function call we call functions that are already provided by Python.
# example :
numbers = [10, 20, 30, 40]                 # create a list of numbers
print(len(numbers))                        # len() function call, this will print 4
print(sum(numbers))                        # sum() function call, this will print 100
print(max(numbers))                        # max() function call, this will print 40
print(min(numbers))                        # min() function call, this will print 10

#24.👉calling with nested function : in this type of function call a function is defined inside another function.
# inner function ko outer function ke andar call kiya jata hai.
# example :
def outer_function():                      # outer function definition
    print("This is outer function")        # outer function body

    def inner_function():                  # inner function definition
        print("This is inner function")    # inner function body

    inner_function()                       # inner function call inside outer function

outer_function()                           # outer function call

#25.👉calling with closure function : in this type of function call inner function outer function ke variable ko remember karta hai.
# closure tab banta hai jab outer function inner function ko return karta hai.
# example :
def multiplier(number):                    # outer function
    def multiply(value):                   # inner function
        return number * value              # outer function ke variable number ka use
    return multiply                        # inner function return

double = multiplier(2)                     # function call, double me inner function store hoga
print(double(5))                           # this will print 10

#26.👉calling with generator function : in this type of function call generator function values ko one by one return karta hai.
# generator function me return ki jagah yield keyword ka use hota hai.
# example :
def count_up_to(n):                        # generator function definition
    count = 1
    while count <= n:
        yield count                        # one by one value generate karega
        count = count + 1

for number in count_up_to(5):              # generator function call
    print(number)                          # this will print 1 to 5

#27.👉calling with map function : map() function ek function ko iterable ke har item par apply karta hai.
# example :
numbers = [1, 2, 3, 4]                     # list of numbers
squares = list(map(lambda n: n * n, numbers))  # map() call with lambda function
print(squares)                             # this will print [1, 4, 9, 16]

#28.👉calling with filter function : filter() function iterable me se condition ke according items ko filter karta hai.
# example :
numbers = [1, 2, 3, 4, 5, 6]               # list of numbers
even_numbers = list(filter(lambda n: n % 2 == 0, numbers))  # filter only even numbers
print(even_numbers)                        # this will print [2, 4, 6]

#29.👉calling with reduce function : reduce() function iterable ke values ko reduce karke single value banata hai.
# reduce() function functools module me hota hai.
# example :
from functools import reduce               # import reduce function

numbers = [1, 2, 3, 4]                     # list of numbers
total = reduce(lambda a, b: a + b, numbers)  # reduce function call
print(total)                               # this will print 10

#30.👉calling with partial function : partial() function kisi function ke kuch arguments ko fix karke new function banata hai.
# partial() function functools module me hota hai.
# example :
from functools import partial              # import partial function

def power(base, exponent):                 # function definition
    return base ** exponent

square = partial(power, exponent=2)        # exponent ko fix karke square function banaya
print(square(5))                           # this will print 25

#31.👉calling with callable object : agar kisi class me __call__ method define ho to us class ka object function ki tarah call ho sakta hai.
# example :
class Greeter:                             # class definition
    def __call__(self, name):              # __call__ method
        print("Hello, " + name + "!")

greet = Greeter()                          # create object
greet("Alice")                             # object ko function ki tarah call kiya

#32.👉calling with callback function : callback function wo function hota hai jo kisi dusre function me argument ke roop me pass hota hai
# aur baad me us function ke andar call hota hai.
# example :
def download_file(callback):               # callback ko parameter ke roop me liya
    print("File downloaded")
    callback()                             # callback function call

def show_message():                        # callback function definition
    print("Download complete")

download_file(show_message)                # show_message function ko callback ke roop me pass kiya

#33.👉calling with async function : async function ko normally direct execute nahi karte,
# isko run karne ke liye await ya asyncio.run() ka use hota hai.
# example :
import asyncio                             # import asyncio module

async def greet():                         # async function definition
    print("Hello from async function")

asyncio.run(greet())                       # async function call, this will print "Hello from async function"

#34.👉calling with async function return value : async function bhi return value de sakta hai.
# return value ko get karne ke liye await ka use hota hai.
# example :
import asyncio                             # import asyncio module

async def add(a, b):                       # async function definition
    return a + b                           # return value

async def main():                          # main async function
    result = await add(10, 20)             # async function call with await
    print(result)                          # this will print 30

asyncio.run(main())                        # main function call

#35.👉calling with method chaining : method chaining me ek method ke result par dusra method call kiya jata hai.
# example :
message = " hello python "
print(message.strip().title().replace("Python", "World"))  # this will print "Hello World"

#36.👉calling with sorted function and key function : sorted() me key parameter ke andar function pass kar sakte hain.
# example :
students = [("Alice", 25), ("Bob", 20), ("Charlie", 23)]  # list of tuples
sorted_students = sorted(students, key=lambda student: student[1])  # sort by age
print(sorted_students)  # this will print [('Bob', 20), ('Charlie', 23), ('Alice', 25)]

#37.👉calling with function stored in variable : Python me function ko variable me store karke bhi call kar sakte hain.
# example :
def greet(name):                           # function definition
    return "Hello, " + name + "!"

my_function = greet                        # function ko variable me store kiya
print(my_function("Alice"))                # variable ke through function call

# important notes :
# 1. function call karne ke liye function_name() likhte hain.
# 2. function definition me jo names likhe hote hain unhe parameters kehte hain.
# 3. function call ke time jo values pass karte hain unhe arguments kehte hain.
# 4. positional arguments order ke according pass hote hain.
# 5. keyword arguments parameter name ke according pass hote hain.
# 6. *args multiple positional arguments ko tuple me store karta hai.
# 7. **kwargs multiple keyword arguments ko dictionary me store karta hai.
# 8. function ek value return kar sakta hai.
# 9. function ko dusre function ke andar argument ke roop me pass kar sakte hain.
# 10. function dusre function ko return bhi kar sakta hai.

#38.👉calling with positional-only arguments : is type ke function call me arguments ko sirf position se pass kar sakte hain,
# keyword arguments ke roop me pass nahi kar sakte. Iske liye function definition me / ka use hota hai.
# example :
def student(name, age, /):                 # name aur age positional-only parameters hain
    print(name + " is " + str(age) + " years old.")

student("Alice", 20)                       # correct function call, this will print "Alice is 20 years old."
# student(name="Alice", age=20)            # wrong function call, positional-only me keyword use nahi kar sakte

#39.👉calling with keyword-only arguments : is type ke function call me kuch arguments ko sirf keyword ke roop me pass karna hota hai.
# Iske liye function definition me * ka use hota hai.
# example :
def student(name, *, course):              # course keyword-only parameter hai
    print(name + " is learning " + course)

student("Alice", course="Python")          # correct function call, this will print "Alice is learning Python"
# student("Alice", "Python")               # wrong function call, course ko keyword se pass karna hoga

#40.👉calling with mixed arguments : is type ke function call me positional arguments aur keyword arguments dono ka use hota hai.
# example :
def student(name, age, course):            # function definition with three parameters
    print(name + " is " + str(age) + " years old and learning " + course)

student("Alice", 20, course="Python")      # mixed function call, name and age positional hain, course keyword hai

#41.👉calling with module function : is type ke function call me kisi module ke function ko module name ke sath call karte hain.
# example :
import math                                # math module import kiya

print(math.sqrt(25))                       # sqrt() function call from math module, this will print 5.0
print(math.pow(2, 3))                      # pow() function call from math module, this will print 8.0

#42.👉calling with imported function : is type ke function call me module se function ko direct import karke call karte hain.
# example :
from math import factorial                 # factorial function direct import kiya

print(factorial(5))                        # imported function call, this will print 120

#43.👉calling with function inside loop : is type ke function call me same function ko loop ke andar bar-bar call karte hain.
# example :
def greet(name):                           # function definition
    print("Hello, " + name + "!")

names = ["Alice", "Bob", "Charlie"]        # list of names
for name in names:
    greet(name)                            # function call inside loop

#44.👉calling with function inside condition : is type ke function call me function ke return value ko condition me use karte hain.
# example :
def is_even(number):                       # function definition
    return number % 2 == 0                 # return True or False

if is_even(10):                            # function call inside if condition
    print("Even number")
else:
    print("Odd number")

#45.👉calling parent class function using super() : is type ke function call me child class ke andar parent class ka method call karte hain.
# super() parent class ke method ko call karne ke liye use hota hai.
# example :
class Parent:                              # parent class
    def greet(self):                       # parent class method
        print("Hello from Parent")

class Child(Parent):                       # child class
    def greet(self):                       # child class method
        super().greet()                    # parent class function call using super()
        print("Hello from Child")

child1 = Child()                           # child class ka object banaya
child1.greet()                             # method call, parent aur child dono ka message print hoga

#46.👉calling magic method indirectly : magic method ko normally direct call nahi karte,
# Python internally us method ko call karta hai jab hum built-in function ya operator use karte hain.
# example :
class Book:                                # class definition
    def __init__(self, pages):             # constructor method
        self.pages = pages

    def __len__(self):                     # magic method
        return self.pages

book1 = Book(250)                          # create object
print(len(book1))                          # len() call karega __len__ method ko, this will print 250

#47.👉calling function with user input : is type ke function call me user se input lekar function me argument ke roop me pass karte hain.
# example :
def greet(name):                           # function definition
    print("Hello, " + name + "!")

# user_name = input("Enter your name: ")   # user se input lene ke liye
# greet(user_name)                         # function call with user input

#48.👉calling function from another function with return value : is type ke function call me ek function dusre function ko call karta hai
# aur uske return value ko use karta hai.
# example :
def add(a, b):                             # first function
    return a + b

def average(a, b):                         # second function
    total = add(a, b)                      # add function call inside average function
    return total / 2

print(average(10, 20))                     # average function call, this will print 15.0

# all topic names only :
# simple calling
# calling with arguments
# calling with multiple arguments
# calling with keyword arguments
# calling with default arguments
# calling with variable-length arguments
# calling with lambda function
# calling with recursive function
# calling with higher-order function
# calling with anonymous function
# calling with method
# calling with class method
# calling with static method
# calling with instance method
# calling with class instantiation
# calling with function composition
# calling with function chaining
# calling with function decorator
# calling with function return value
# calling with function arguments unpacking
# calling with function as an argument
# calling with function as a return value
# calling with function as a lambda function
# calling with built-in function
# calling with nested function
# calling with closure function
# calling with generator function
# calling with map function
# calling with filter function
# calling with reduce function
# calling with partial function
# calling with callable object
# calling with callback function
# calling with async function
# calling with async function return value
# calling with method chaining
# calling with sorted function and key function
# calling with function stored in variable
# calling with positional-only arguments
# calling with keyword-only arguments
# calling with mixed arguments
# calling with module function
# calling with imported function
# calling with function inside loop
# calling with function inside condition
# calling parent class function using super()
# calling magic method indirectly
# calling function with user input
# calling function from another function with return value
