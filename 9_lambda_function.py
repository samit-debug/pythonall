'''# 👉 lambda function in python :
# In this topic we will learn lambda function deeply, same notes structure as function call topic.
# Lambda function ek small anonymous function hota hai.
# Anonymous ka matlab function ka normal def wala naam nahi hota.
# Lambda function ko lambda keyword se banaya jata hai.
# Lambda function me sirf ek expression hota hai, statements nahi hote.
# Lambda expression ka result automatically return hota hai.
#
# 👉 syntax of lambda function :
# lambda arguments: expression
#
# 👉 example of lambda function by code :
square = lambda number: number * number
print(square(5))                            # this will print 25
#
# 👉 type/use of lambda function :
# Lambda function ko alag-alag situations me use kiya ja sakta hai:
# no argument lambda, one argument lambda, multiple arguments lambda, default arguments,
# keyword arguments, *args, **kwargs, conditional expression, map, filter, reduce,
# sorted key, min/max key, callback function, higher-order function, returning lambda,
# closure, loop late-binding fix, nested data sorting, class/method places,
# aur common mistakes jaise multiple statements, assignment, return keyword, async lambda.


# 1.👉⭐ lambda function :
# Lambda function ek short function hota hai jo lambda keyword se create hota hai.
# Iska use mostly small one-line operations ke liye hota hai.
# example :
square = lambda number: number * number
print(square(5))


# 2.👉⭐ anonymous function :
# Anonymous function ka matlab function without normal def name.
# Lambda expression ko variable me store kar sakte hain, lekin internally ye lambda function hi hota hai.
# example :
greet = lambda name: "Hello " + name
print(greet("Alice"))


# 3.👉⭐ syntax of lambda :
# syntax :
# lambda arguments: expression
# arguments colon ke left side hote hain.
# expression colon ke right side hota hai.
# example :
add = lambda a, b: a + b
print(add(10, 20))


# 4.👉⭐ lambda with no argument :
# Lambda function bina argument ke bhi ban sakta hai.
# example :
say_hello = lambda: "Hello Python"
print(say_hello())


# 5.👉⭐ lambda with one argument :
# Lambda ek argument le sakta hai.
# example :
double = lambda number: number * 2
print(double(10))


# 6.👉⭐ lambda with multiple arguments :
# Lambda multiple arguments le sakta hai.
# Arguments comma se separate hote hain.
# example :
multiply = lambda a, b, c: a * b * c
print(multiply(2, 3, 4))


# 7.👉⭐ lambda automatically returns value :
# Lambda me return keyword nahi likhte.
# Colon ke baad wali expression ka result automatically return hota hai.
# example :
cube = lambda number: number ** 3
result = cube(3)
print(result)


# 8.👉⭐ lambda vs def :
# def normal multi-line function banata hai.
# lambda short one-expression function banata hai.
# def me statements, loops, return, docstring sab use ho sakte hain.
# lambda me sirf expression hota hai.
# example :
def square_def(number):
    return number * number

square_lambda = lambda number: number * number
print(square_def(5))
print(square_lambda(5))


# 9.👉⭐ lambda stored in variable :
# Lambda expression ko variable me store karke function ki tarah call kar sakte hain.
# example :
subtract = lambda a, b: a - b
print(subtract(20, 5))


# 10.👉⭐ lambda directly called :
# Lambda ko create karte hi directly call bhi kar sakte hain.
# Isko immediately invoked lambda bol sakte hain.
# example :
print((lambda a, b: a + b)(10, 20))


# 11.👉⭐ lambda with positional arguments :
# Lambda normal positional arguments accept kar sakta hai.
# example :
divide = lambda a, b: a / b
print(divide(10, 2))


# 12.👉⭐ lambda with keyword arguments :
# Lambda ko keyword arguments ke sath call kar sakte hain.
# example :
power = lambda base, exponent: base ** exponent
print(power(base=2, exponent=3))


# 13.👉⭐ lambda with default argument :
# Lambda parameters me default values de sakte hain.
# example :
greet = lambda name, message="Hello": message + ", " + name
print(greet("Alice"))
print(greet("Bob", "Welcome"))


# 14.👉⭐ lambda with keyword-only argument :
# Lambda me * ke baad keyword-only parameters bana sakte hain.
# example :
format_name = lambda name, *, title="Mr.": title + " " + name
print(format_name("Sharma"))
print(format_name("Alice", title="Ms."))


# 15.👉⭐ lambda with *args :
# Lambda unknown number of positional arguments receive kar sakta hai using *args.
# example :
total = lambda *numbers: sum(numbers)
print(total(10, 20, 30, 40))


# 16.👉⭐ lambda with **kwargs :
# Lambda unknown number of keyword arguments receive kar sakta hai using **kwargs.
# example :
show_keys = lambda **details: list(details.keys())
print(show_keys(name="Alice", age=20, course="Python"))


# 17.👉⭐ lambda with *args and **kwargs :
# Lambda me *args and **kwargs together use ho sakte hain.
# example :
show_counts = lambda *args, **kwargs: (len(args), len(kwargs))
print(show_counts(10, 20, name="Alice", course="Python"))


# 18.👉⭐ lambda returning string :
# Lambda string return kar sakta hai.
# example :
welcome = lambda name: "Welcome " + name
print(welcome("Alice"))


# 19.👉⭐ lambda returning number :
# Lambda numeric calculation return kar sakta hai.
# example :
area = lambda length, width: length * width
print(area(5, 3))


# 20.👉⭐ lambda returning boolean :
# Lambda True/False return kar sakta hai.
# example :
is_even = lambda number: number % 2 == 0
print(is_even(10))
print(is_even(7))


# 21.👉⭐ lambda returning list :
# Lambda list return kar sakta hai.
# example :
make_list = lambda a, b, c: [a, b, c]
print(make_list(1, 2, 3))


# 22.👉⭐ lambda returning tuple :
# Lambda tuple return kar sakta hai.
# Multiple values comma se dene par tuple ban jata hai.
# example :
student = lambda name, age: (name, age)
print(student("Alice", 20))


# 23.👉⭐ lambda returning dictionary :
# Lambda dictionary return kar sakta hai.
# example :
make_student = lambda name, age: {"name": name, "age": age}
print(make_student("Alice", 20))


# 24.👉⭐ lambda returning set :
# Lambda set return kar sakta hai.
# example :
unique = lambda items: set(items)
print(unique([1, 2, 2, 3]))


# 25.👉⭐ lambda with conditional expression :
# Lambda me if-else statement nahi hota, lekin conditional expression use hota hai.
# syntax :
# value_if_true if condition else value_if_false
# example :
check_age = lambda age: "Adult" if age >= 18 else "Minor"
print(check_age(20))
print(check_age(15))


# 26.👉⭐ lambda with nested conditional expression :
# Multiple conditions lambda me possible hain, lekin readability kam ho sakti hai.
# example :
check_number = lambda number: "Positive" if number > 0 else "Negative" if number < 0 else "Zero"
print(check_number(10))
print(check_number(-5))
print(check_number(0))


# 27.👉⭐ lambda with logical operators :
# Lambda me and, or, not operators use ho sakte hain.
# example :
is_valid_age = lambda age: age >= 0 and age <= 120
print(is_valid_age(25))
print(is_valid_age(150))


# 28.👉⭐ lambda with comparison operators :
# Lambda comparisons return kar sakta hai.
# example :
is_greater = lambda a, b: a > b
print(is_greater(10, 5))


# 29.👉⭐ lambda with membership operator :
# Lambda in operator use kar sakta hai.
# example :
has_python = lambda subjects: "Python" in subjects
print(has_python(["Math", "Python"]))


# 30.👉⭐ lambda with string methods :
# Lambda string methods call kar sakta hai.
# example :
clean_text = lambda text: text.strip().title()
print(clean_text("  hello python  "))


# 31.👉⭐ lambda with list indexing :
# Lambda list/tuple indexing use kar sakta hai.
# example :
get_first = lambda items: items[0]
print(get_first(["Python", "Java", "C++"]))


# 32.👉⭐ lambda with dictionary access :
# Lambda dictionary key access kar sakta hai.
# example :
get_name = lambda student: student["name"]
print(get_name({"name": "Alice", "age": 20}))


# 33.👉⭐ lambda as function argument :
# Lambda ko directly kisi function me argument ke roop me pass kar sakte hain.
# example :
def apply_function(func, value):
    return func(value)

print(apply_function(lambda number: number * number, 5))


# 34.👉⭐ lambda in higher-order function :
# Higher-order function function ko argument ke roop me receive karta hai.
# Lambda short function pass karne ke liye useful hota hai.
# example :
def calculate(a, b, operation):
    return operation(a, b)

print(calculate(10, 20, lambda x, y: x + y))
print(calculate(10, 20, lambda x, y: x * y))


# 35.👉⭐ lambda returned from function :
# Function lambda ko return kar sakta hai.
# example :
def get_multiplier(factor):
    return lambda number: number * factor

double = get_multiplier(2)
triple = get_multiplier(3)
print(double(5))
print(triple(5))


# 36.👉⭐ lambda closure :
# Lambda outer function ke variable ko remember kar sakta hai.
# Ye closure ka example hai.
# example :
def make_power(exponent):
    return lambda base: base ** exponent

square = make_power(2)
cube = make_power(3)
print(square(5))
print(cube(5))


# 37.👉⭐ lambda and global variable :
# Lambda global variable ko read kar sakta hai.
# example :
tax_rate = 0.18
add_tax = lambda price: price + (price * tax_rate)
print(add_tax(100))


# 38.👉⭐ lambda and local variable :
# Lambda enclosing/local variable ko read kar sakta hai.
# example :
def outer():
    message = "Hello"
    return lambda name: message + " " + name

greet = outer()
print(greet("Alice"))


# 39.👉⭐ lambda late binding mistake in loop :
# Loop me lambda outer variable ko reference se capture karta hai.
# Isliye baad me sab lambdas last value use kar sakte hain.
# wrong example :
functions = []
for number in range(3):
    functions.append(lambda: number)

print(functions[0]())                       # often 2
print(functions[1]())                       # often 2
print(functions[2]())                       # often 2


# 40.👉⭐ fixing lambda late binding with default argument :
# Loop variable ko default argument me capture karne se current value store ho jati hai.
# example :
functions = []
for number in range(3):
    functions.append(lambda number=number: number)

print(functions[0]())                       # 0
print(functions[1]())                       # 1
print(functions[2]())                       # 2


# 41.👉⭐ lambda with map :
# map() function ek function ko iterable ke har item par apply karta hai.
# Lambda map ke sath commonly use hota hai.
# example :
numbers = [1, 2, 3, 4]
squares = list(map(lambda number: number * number, numbers))
print(squares)


# 42.👉⭐ lambda with filter :
# filter() function iterable me se condition ke according items filter karta hai.
# Lambda condition function ke roop me use hota hai.
# example :
numbers = [1, 2, 3, 4, 5, 6]
even_numbers = list(filter(lambda number: number % 2 == 0, numbers))
print(even_numbers)


# 43.👉⭐ lambda with reduce :
# reduce() iterable ke items ko combine karke single value banata hai.
# reduce functools module me hota hai.
# example :
from functools import reduce

numbers = [1, 2, 3, 4]
total = reduce(lambda a, b: a + b, numbers)
print(total)


# 44.👉⭐ lambda with sorted key :
# sorted() me key parameter ke andar lambda pass kar sakte hain.
# example :
students = [("Alice", 20), ("Bob", 18), ("Charlie", 22)]
sorted_students = sorted(students, key=lambda student: student[1])
print(sorted_students)


# 45.👉⭐ lambda with sort method :
# list.sort() me bhi key parameter ke andar lambda use ho sakta hai.
# example :
students = [("Alice", 20), ("Bob", 18), ("Charlie", 22)]
students.sort(key=lambda student: student[1])
print(students)


# 46.👉⭐ lambda with reverse sorting :
# sorted() ke reverse=True ke sath lambda key use kar sakte hain.
# example :
students = [("Alice", 20), ("Bob", 18), ("Charlie", 22)]
sorted_students = sorted(students, key=lambda student: student[1], reverse=True)
print(sorted_students)


# 47.👉⭐ lambda sorting list of dictionaries :
# List of dictionaries ko kisi key ke basis par sort karne ke liye lambda useful hota hai.
# example :
students = [
    {"name": "Alice", "age": 20},
    {"name": "Bob", "age": 18},
    {"name": "Charlie", "age": 22},
]
sorted_students = sorted(students, key=lambda student: student["age"])
print(sorted_students)


# 48.👉⭐ lambda sorting by multiple keys :
# Lambda tuple return karke multiple keys ke basis par sorting kar sakta hai.
# example :
students = [("Alice", 20), ("Bob", 18), ("Alice", 18)]
sorted_students = sorted(students, key=lambda student: (student[0], student[1]))
print(sorted_students)


# 49.👉⭐ lambda with min key :
# min() me key lambda use karke custom minimum find kar sakte hain.
# example :
students = [("Alice", 20), ("Bob", 18), ("Charlie", 22)]
youngest = min(students, key=lambda student: student[1])
print(youngest)


# 50.👉⭐ lambda with max key :
# max() me key lambda use karke custom maximum find kar sakte hain.
# example :
students = [("Alice", 20), ("Bob", 18), ("Charlie", 22)]
oldest = max(students, key=lambda student: student[1])
print(oldest)


# 51.👉⭐ lambda with any :
# any() ke sath generator expression aur lambda style condition use kar sakte hain.
# example :
numbers = [1, 3, 5, 8]
is_even = lambda number: number % 2 == 0
print(any(is_even(number) for number in numbers))


# 52.👉⭐ lambda with all :
# all() ke sath lambda condition use kar sakte hain.
# example :
numbers = [2, 4, 6]
is_even = lambda number: number % 2 == 0
print(all(is_even(number) for number in numbers))


# 53.👉⭐ lambda with list comprehension :
# List comprehension me direct expression usually lambda se cleaner hota hai.
# Lambda ko function variable ke roop me use kar sakte hain.
# example :
square = lambda number: number * number
squares = [square(number) for number in range(5)]
print(squares)


# 54.👉⭐ lambda with dictionary comprehension :
# Lambda dictionary comprehension ke expression me use ho sakta hai.
# example :
square = lambda number: number * number
square_dict = {number: square(number) for number in range(4)}
print(square_dict)


# 55.👉⭐ lambda as callback :
# Callback function wo function hota hai jo dusre function me pass hota hai aur baad me call hota hai.
# Lambda short callback ke liye useful ho sakta hai.
# example :
def download_file(on_complete):
    print("Downloading...")
    on_complete()

download_file(lambda: print("Download complete"))


# 56.👉⭐ lambda callback with argument :
# Callback lambda arguments receive kar sakta hai.
# example :
def process_value(value, callback):
    return callback(value)

print(process_value(10, lambda number: number * 2))


# 57.👉⭐ lambda in dictionary of operations :
# Dictionary me lambda functions store karke operation choose kar sakte hain.
# example :
operations = {
    "add": lambda a, b: a + b,
    "subtract": lambda a, b: a - b,
    "multiply": lambda a, b: a * b,
}
print(operations["add"](10, 5))
print(operations["multiply"](10, 5))


# 58.👉⭐ lambda in list of functions :
# List me multiple lambda functions store kar sakte hain.
# example :
functions = [
    lambda number: number + 1,
    lambda number: number * 2,
    lambda number: number ** 2,
]
for func in functions:
    print(func(5))


# 59.👉⭐ lambda with nested lambda :
# Lambda another lambda return kar sakta hai.
# Ye possible hai, lekin readability ke liye def better ho sakta hai.
# example :
add = lambda a: lambda b: a + b
add_five = add(5)
print(add_five(10))


# 60.👉⭐ lambda for partial behavior :
# Lambda kisi function ke kuch arguments fix karke new function bana sakta hai.
# functools.partial bhi iske liye use hota hai.
# example :
def power(base, exponent):
    return base ** exponent

square = lambda number: power(number, 2)
print(square(5))


# 61.👉⭐ lambda with functools partial alternative :
# partial function argument fix karne ke liye clean alternative ho sakta hai.
# example :
from functools import partial

def power(base, exponent):
    return base ** exponent

square = partial(power, exponent=2)
print(square(5))


# 62.👉⭐ lambda in class attribute :
# Class attribute ke roop me lambda store kar sakte hain.
# Lekin methods ke liye normally def better hota hai.
# example :
class MathTool:
    square = staticmethod(lambda number: number * number)

print(MathTool.square(5))


# 63.👉⭐ lambda as instance attribute :
# Object ke attribute me lambda store kar sakte hain.
# example :
class Calculator:
    def __init__(self):
        self.double = lambda number: number * 2

calc = Calculator()
print(calc.double(10))


# 64.👉⭐ lambda and self :
# Lambda me self manually parameter ke roop me use kar sakte hain,
# lekin class methods ke liye def zyada readable hota hai.
# example :
class Demo:
    show_name = lambda self: self.name

demo = Demo()
demo.name = "Alice"
print(demo.show_name())


# 65.👉⭐ lambda with recursion :
# Lambda recursion possible hai agar lambda variable name se khud ko call kare.
# Lekin recursion ke liye def better aur readable hota hai.
# example :
factorial = lambda number: 1 if number == 0 else number * factorial(number - 1)
print(factorial(5))


# 66.👉⭐ lambda recursion warning :
# Recursive lambda confusing ho sakta hai.
# Base case missing hone par infinite recursion ho sakta hai.
# example commented :
# factorial = lambda number: number * factorial(number - 1)   # wrong, base case missing


# 67.👉⭐ lambda cannot contain return statement :
# Lambda me return keyword allowed nahi hota.
# Expression ka result automatically return hota hai.
# wrong example commented :
# square = lambda number: return number * number


# 68.👉⭐ lambda cannot contain multiple statements :
# Lambda body me sirf ek expression allowed hota hai.
# Multiple statements like assignment, loop, print then return allowed nahi hote.
# wrong example commented :
# func = lambda x: print(x); x * 2


# 69.👉⭐ lambda cannot contain assignment statement :
# Normal assignment statement lambda me allowed nahi hota.
# wrong example commented :
# func = lambda x: y = x + 1


# 70.👉⭐ lambda with walrus expression :
# Assignment expression := lambda me use ho sakta hai, lekin beginners ke liye avoid karna better hai.
# example :
calculate = lambda number: (result := number * 2)
print(calculate(5))


# 71.👉⭐ lambda cannot contain for loop statement :
# Lambda me for loop statement directly allowed nahi hota.
# Lekin comprehension expression use ho sakta hai.
# wrong example commented :
# func = lambda items: for item in items: print(item)

# correct expression example :
double_list = lambda items: [item * 2 for item in items]
print(double_list([1, 2, 3]))


# 72.👉⭐ lambda cannot contain while loop :
# Lambda me while statement allowed nahi hota.
# Loop chahiye to def function use karo.
# wrong example commented :
# func = lambda n: while n > 0: n = n - 1


# 73.👉⭐ lambda cannot contain try except :
# Lambda me try/except statement allowed nahi hota.
# Error handling chahiye to def function use karo.
# wrong example commented :
# safe_int = lambda value: try: int(value) except: None


# 74.👉⭐ lambda cannot have docstring :
# Normal def function me docstring hoti hai.
# Lambda function me docstring define karna practical nahi hota.
# example :
def add_def(a, b):
    "Add two numbers"
    return a + b

add_lambda = lambda a, b: a + b
print(add_def.__doc__)
print(add_lambda.__doc__)


# 75.👉⭐ lambda name in traceback :
# Lambda ka __name__ usually <lambda> hota hai.
# Isliye debugging me def function zyada clear hota hai.
# example :
func = lambda number: number * 2
print(func.__name__)                        # this will print <lambda>


# 76.👉⭐ lambda readability :
# Lambda tab use karo jab expression simple ho.
# Agar logic complex hai to def function use karo.
# example :
simple = lambda number: number + 10
print(simple(5))


# 77.👉⭐ when to use lambda :
# Lambda useful hai jab short temporary function chahiye.
# Common places: map, filter, sorted key, callback, small operation.
# example :
names = ["alice", "bob", "charlie"]
capitalized = list(map(lambda name: name.title(), names))
print(capitalized)


# 78.👉⭐ when not to use lambda :
# Jab function ka logic long, multi-step, reusable, documented, ya debug-important ho,
# tab def function better hota hai.
# example :
def calculate_final_price(price, tax, discount):
    total = price + (price * tax)
    return total - discount

print(calculate_final_price(100, 0.18, 10))


# 79.👉⭐ lambda and type hints :
# Lambda parameters me normal def jaisi type annotations directly nahi likhte.
# Agar type hints important hain to def function better hai.
# wrong example commented :
# add = lambda a: int, b: int: a + b

# correct with def :
def add_numbers(a: int, b: int) -> int:
    return a + b

print(add_numbers(10, 20))


# 80.👉⭐ async lambda is not valid in python :
# Python me async lambda syntax available nahi hai.
# Async function ke liye async def use karte hain.
# wrong example commented :
# async_add = async lambda a, b: a + b

# correct :
import asyncio

async def async_add(a, b):
    return a + b

async def main():
    print(await async_add(10, 20))

asyncio.run(main())


# 81.👉⭐ lambda with operator module alternative :
# Kabhi-kabhi operator module lambda se zyada readable ho sakta hai.
# example :
from operator import itemgetter

students = [("Alice", 20), ("Bob", 18)]
print(sorted(students, key=itemgetter(1)))


# 82.👉⭐ lambda with attrgetter alternative :
# Object attributes ke basis par sorting ke liye operator.attrgetter useful ho sakta hai.
# example :
from operator import attrgetter

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

students = [Student("Alice", 20), Student("Bob", 18)]
sorted_students = sorted(students, key=attrgetter("age"))
for student in sorted_students:
    print(student.name, student.age)


# 83.👉⭐ lambda with key function for length :
# String length ke basis par sorting ke liye lambda use kar sakte hain.
# Lekin built-in len directly pass karna zyada simple hai.
# example :
names = ["Charlie", "Bob", "Alice"]
print(sorted(names, key=lambda name: len(name)))
print(sorted(names, key=len))


# 84.👉⭐ lambda with custom transformation :
# Agar key me custom transformation chahiye to lambda useful hota hai.
# example :
names = ["alice", "Bob", "charlie"]
print(sorted(names, key=lambda name: name.lower()))


# 85.👉⭐ lambda best practice :
# Lambda ko short, clear, and one-purpose rakho.
# Agar lambda expression samajhne me time lag raha hai to def function use karo.
# example :
is_positive = lambda number: number > 0
print(is_positive(10))


# 🔥 important notes :
# 1. Lambda function lambda keyword se create hota hai.
# 2. Lambda anonymous/small function hota hai.
# 3. Lambda syntax: lambda arguments: expression
# 4. Lambda me sirf ek expression hota hai.
# 5. Lambda expression ka result automatically return hota hai.
# 6. Lambda me return keyword nahi likhte.
# 7. Lambda no argument, one argument, multiple arguments accept kar sakta hai.
# 8. Lambda default arguments, keyword arguments, *args, **kwargs accept kar sakta hai.
# 9. Lambda conditional expression use kar sakta hai.
# 10. Lambda normal statements like assignment, for, while, try/except contain nahi kar sakta.
# 11. Lambda map, filter, reduce, sorted key, min/max key ke sath commonly use hota hai.
# 12. Lambda ko function argument ke roop me pass kar sakte hain.
# 13. Lambda ko function se return bhi kar sakte hain.
# 14. Lambda closure bana sakta hai aur outer variables remember kar sakta hai.
# 15. Loop me lambda late-binding issue create kar sakta hai.
# 16. Late-binding fix ke liye default argument capture use kar sakte hain.
# 17. Complex logic ke liye def function lambda se better hota hai.
# 18. Lambda ka __name__ usually <lambda> hota hai, debugging me less clear hota hai.
# 19. Python me async lambda valid nahi hai, async def use karo.
# 20. Type hints important hain to def function zyada clear hota hai.
# 21. Built-in functions like len ya operator.itemgetter kabhi lambda se zyada readable hote hain.
# 22. Lambda ko short temporary function ke liye use karna best practice hai.
# 23. Reusable/documented function ke liye def use karo.
# 24. Lambda expression ko variable me store karna allowed hai, lekin def often more readable hota hai.
# 25. Lambda code ko concise banata hai, lekin overuse readability kharab kar sakta hai.


# 👉 all topic names only :
# lambda function
# anonymous function
# syntax of lambda
# lambda with no argument
# lambda with one argument
# lambda with multiple arguments
# lambda automatically returns value
# lambda vs def
# lambda stored in variable
# lambda directly called
# lambda with positional arguments
# lambda with keyword arguments
# lambda with default argument
# lambda with keyword-only argument
# lambda with *args
# lambda with **kwargs
# lambda with *args and **kwargs
# lambda returning string
# lambda returning number
# lambda returning boolean
# lambda returning list
# lambda returning tuple
# lambda returning dictionary
# lambda returning set
# lambda with conditional expression
# lambda with nested conditional expression
# lambda with logical operators
# lambda with comparison operators
# lambda with membership operator
# lambda with string methods
# lambda with list indexing
# lambda with dictionary access
# lambda as function argument
# lambda in higher-order function
# lambda returned from function
# lambda closure
# lambda and global variable
# lambda and local variable
# lambda late binding mistake in loop
# fixing lambda late binding with default argument
# lambda with map
# lambda with filter
# lambda with reduce
# lambda with sorted key
# lambda with sort method
# lambda with reverse sorting
# lambda sorting list of dictionaries
# lambda sorting by multiple keys
# lambda with min key
# lambda with max key
# lambda with any
# lambda with all
# lambda with list comprehension
# lambda with dictionary comprehension
# lambda as callback
# lambda callback with argument
# lambda in dictionary of operations
# lambda in list of functions
# lambda with nested lambda
# lambda for partial behavior
# lambda with functools partial alternative
# lambda in class attribute
# lambda as instance attribute
# lambda and self
# lambda with recursion
# lambda recursion warning
# lambda cannot contain return statement
# lambda cannot contain multiple statements
# lambda cannot contain assignment statement
# lambda with walrus expression
# lambda cannot contain for loop statement
# lambda cannot contain while loop
# lambda cannot contain try except
# lambda cannot have docstring
# lambda name in traceback
# lambda readability
# when to use lambda
# when not to use lambda
# lambda and type hints
# async lambda is not valid in python
# lambda with operator module alternative
# lambda with attrgetter alternative
# lambda with key function for length
# lambda with custom transformation
# lambda best practice
# lambda question types overview
# theory questions on lambda
# syntax questions on lambda
# def to lambda conversion questions
# lambda to def conversion questions
# output based questions on lambda
# tricky output questions on lambda
# error finding questions on lambda
# fill in the blanks questions
# true false questions
# MCQ questions on lambda
# map filter reduce practice questions
# sorting lambda practice questions
# conditional lambda practice questions
# closure and late-binding practice questions
# interview questions on lambda
# coding questions on lambda
# real life lambda mini tasks
# lambda revision test


# 86.👉⭐ lambda question types overview :
# Lambda topic padhne ke baad students ko sirf definition nahi,
# balki har type ka question practice karna chahiye.
# Important question types:
# theory, syntax, output-based, error-finding, fill in the blanks,
# true/false, MCQ, def-to-lambda conversion, lambda-to-def conversion,
# map/filter/reduce, sorting key, closure/late-binding, interview,
# aur real-life mini coding tasks.


# 87.👉⭐ theory questions on lambda :
# Q1. Lambda function kya hota hai?
# Ans. Lambda ek small anonymous function hota hai jo lambda keyword se banta hai.
#
# Q2. Lambda me kitne expressions allowed hote hain?
# Ans. Sirf ek expression allowed hota hai.
#
# Q3. Lambda me return keyword kyu nahi likhte?
# Ans. Lambda expression ka result automatically return hota hai.
#
# Q4. Lambda aur def me main difference kya hai?
# Ans. def normal named multi-line function banata hai, lambda short one-expression function banata hai.
#
# Q5. Lambda ko anonymous function kyu bolte hain?
# Ans. Kyunki lambda expression ka normal def jaisa naam nahi hota.


# 88.👉⭐ syntax questions on lambda :
# Q1. Correct syntax likho:
# lambda arguments: expression
#
# Q2. One argument lambda banao jo number ka square return kare.
square = lambda number: number * number
print(square(6))
#
# Q3. Multiple arguments lambda banao jo three numbers add kare.
add_three = lambda a, b, c: a + b + c
print(add_three(10, 20, 30))
#
# Q4. No argument lambda banao jo "done" return kare.
done = lambda: "done"
print(done())


# 89.👉⭐ def to lambda conversion questions :
# Q1. Is def function ko lambda me convert karo:
# def double(number):
#     return number * 2
double = lambda number: number * 2
print(double(5))
#
# Q2. Is def function ko lambda me convert karo:
# def full_name(first, last):
#     return first + " " + last
full_name = lambda first, last: first + " " + last
print(full_name("Amit", "Sharma"))
#
# Q3. Is def function ko lambda me convert karo:
# def is_even(number):
#     return number % 2 == 0
is_even = lambda number: number % 2 == 0
print(is_even(8))


# 90.👉⭐ lambda to def conversion questions :
# Q1. Is lambda ko def function me convert karo:
# cube = lambda number: number ** 3
def cube(number):
    return number ** 3

print(cube(3))
#
# Q2. Is lambda ko def function me convert karo:
# maximum = lambda a, b: a if a > b else b
def maximum(a, b):
    return a if a > b else b

print(maximum(10, 7))


# 91.👉⭐ output based questions on lambda :
# Q1. Output kya hoga?
add = lambda a, b: a + b
print(add(3, 4))                            # 7
#
# Q2. Output kya hoga?
text = lambda word: word.upper()
print(text("python"))                       # PYTHON
#
# Q3. Output kya hoga?
check = lambda number: "even" if number % 2 == 0 else "odd"
print(check(9))                             # odd
#
# Q4. Output kya hoga?
numbers = [1, 2, 3]
print(list(map(lambda number: number * 10, numbers)))  # [10, 20, 30]
#
# Q5. Output kya hoga?
names = ["Ravi", "Anu", "Mohit"]
print(sorted(names, key=lambda name: len(name)))       # ['Anu', 'Ravi', 'Mohit']


# 92.👉⭐ tricky output questions on lambda :
# Q1. Output kya hoga?
funcs = []
for number in range(3):
    funcs.append(lambda: number)

print(funcs[0]())                          # 2, late-binding ki wajah se
print(funcs[1]())                          # 2
print(funcs[2]())                          # 2
#
# Q2. Fix ke baad output kya hoga?
fixed_funcs = []
for number in range(3):
    fixed_funcs.append(lambda number=number: number)

print(fixed_funcs[0]())                    # 0
print(fixed_funcs[1]())                    # 1
print(fixed_funcs[2]())                    # 2


# 93.👉⭐ error finding questions on lambda :
# Q1. Error find karo:
# wrong = lambda number: return number * 2
# Ans. Lambda me return keyword allowed nahi hota.
#
# Q2. Error find karo:
# wrong = lambda number: total = number + 10
# Ans. Lambda me normal assignment statement allowed nahi hota.
#
# Q3. Error find karo:
# wrong = lambda number: if number > 0: number
# Ans. Lambda me if statement allowed nahi hota; conditional expression use hoti hai.
#
# Correct:
right = lambda number: number if number > 0 else 0
print(right(-5))
#
# Q4. Error find karo:
# wrong = lambda: for number in range(3): print(number)
# Ans. Lambda me for loop statement allowed nahi hota.


# 94.👉⭐ fill in the blanks questions :
# Q1. Blank fill karo: lambda ___: x * x
# Ans. x
square = lambda x: x * x
print(square(4))
#
# Q2. Blank fill karo: lambda a, b: ___
# Ans. a + b
add = lambda a, b: a + b
print(add(2, 8))
#
# Q3. Blank fill karo: sorted(names, key=lambda name: ___)
# Ans. len(name)
names = ["Raj", "Amit", "Om"]
print(sorted(names, key=lambda name: len(name)))
#
# Q4. Blank fill karo: filter(lambda n: n % 2 == ___, numbers)
# Ans. 0
numbers = [1, 2, 3, 4]
print(list(filter(lambda n: n % 2 == 0, numbers)))


# 95.👉⭐ true false questions :
# Q1. Lambda function multiple expressions contain kar sakta hai. False
# Q2. Lambda ka result automatically return hota hai. True
# Q3. Lambda me return keyword likhna zaroori hota hai. False
# Q4. Lambda ko map/filter/sorted ke sath use kar sakte hain. True
# Q5. Lambda complex multi-line logic ke liye best hota hai. False
# Q6. Lambda normal function ki tarah call ho sakta hai. True
# Q7. Lambda ka __name__ usually <lambda> hota hai. True
# Q8. Python me async lambda valid hota hai. False


# 96.👉⭐ MCQ questions on lambda :
# Q1. Lambda function banane ke liye kaunsa keyword use hota hai?
# A. def
# B. lambda
# C. function
# D. return
# Ans. B
#
# Q2. Lambda me kya allowed hota hai?
# A. Multiple statements
# B. for statement
# C. Single expression
# D. try/except statement
# Ans. C
#
# Q3. Lambda ka common use kaha hota hai?
# A. Short key functions
# B. Large class design
# C. Long algorithms
# D. Module creation
# Ans. A
#
# Q4. Complex reusable logic ke liye kya better hai?
# A. lambda
# B. def
# C. comment
# D. print
# Ans. B


# 97.👉⭐ map filter reduce practice questions :
# Q1. Lambda use karke list ke numbers double karo.
numbers = [1, 2, 3, 4]
doubled = list(map(lambda number: number * 2, numbers))
print(doubled)
#
# Q2. Lambda use karke even numbers filter karo.
numbers = [1, 2, 3, 4, 5, 6]
evens = list(filter(lambda number: number % 2 == 0, numbers))
print(evens)
#
# Q3. Lambda use karke all numbers ka product nikalo.
from functools import reduce

numbers = [2, 3, 4]
product = reduce(lambda a, b: a * b, numbers)
print(product)


# 98.👉⭐ sorting lambda practice questions :
# Q1. Names ko length ke basis par sort karo.
names = ["Aman", "Ravi", "Om", "Bhavesh"]
print(sorted(names, key=lambda name: len(name)))
#
# Q2. Students ko marks ke basis par sort karo.
students = [
    {"name": "Aman", "marks": 75},
    {"name": "Ravi", "marks": 90},
    {"name": "Om", "marks": 60},
]
print(sorted(students, key=lambda student: student["marks"]))
#
# Q3. Students ko marks descending order me sort karo.
print(sorted(students, key=lambda student: student["marks"], reverse=True))
#
# Q4. Tuple list ko second value ke basis par sort karo.
pairs = [("a", 3), ("b", 1), ("c", 2)]
print(sorted(pairs, key=lambda pair: pair[1]))


# 99.👉⭐ conditional lambda practice questions :
# Q1. Number positive hai ya negative check karo.
check_number = lambda number: "positive" if number > 0 else "negative"
print(check_number(10))
#
# Q2. Number even hai ya odd check karo.
even_odd = lambda number: "even" if number % 2 == 0 else "odd"
print(even_odd(11))
#
# Q3. Three values me bigger value find karo.
biggest = lambda a, b, c: a if a >= b and a >= c else b if b >= c else c
print(biggest(10, 30, 20))


# 100.👉⭐ closure and late-binding practice questions :
# Q1. Multiplier lambda return karo.
def make_multiplier(factor):
    return lambda number: number * factor

double = make_multiplier(2)
triple = make_multiplier(3)
print(double(10))
print(triple(10))
#
# Q2. Loop late-binding bug fix karo.
functions = []
for value in range(1, 4):
    functions.append(lambda value=value: value * 10)

for function in functions:
    print(function())


# 101.👉⭐ interview questions on lambda :
# Q1. Lambda function kya hai?
# Ans. Lambda ek anonymous one-expression function hai.
#
# Q2. Lambda kab use karna chahiye?
# Ans. Jab short temporary function chahiye, jaise sorted key, map, filter.
#
# Q3. Lambda kab avoid karna chahiye?
# Ans. Jab logic complex, multi-line, reusable, ya documented ho.
#
# Q4. Lambda me statements kyu allowed nahi hain?
# Ans. Lambda expression syntax ka part hai, statement block ka nahi.
#
# Q5. Lambda closure bana sakta hai kya?
# Ans. Haan, lambda outer variables ko capture/read kar sakta hai.
#
# Q6. Loop me lambda ka late-binding issue kya hota hai?
# Ans. Lambda variable ki final value read kar sakta hai, har iteration ki value nahi.
#
# Q7. Late-binding ka common fix kya hai?
# Ans. Default argument me current value capture karna: lambda x=x: x


# 102.👉⭐ coding questions on lambda :
# Q1. Lambda banao jo string ka first character return kare.
first_char = lambda text: text[0]
print(first_char("Python"))
#
# Q2. Lambda banao jo dictionary se name return kare.
get_name = lambda person: person["name"]
print(get_name({"name": "Neha", "age": 22}))
#
# Q3. Lambda banao jo list ka last item return kare.
last_item = lambda items: items[-1]
print(last_item([10, 20, 30]))
#
# Q4. Lambda banao jo price par 18 percent GST add kare.
add_gst = lambda price: price + (price * 18 / 100)
print(add_gst(1000))
#
# Q5. Lambda banao jo password length valid kare.
valid_password = lambda password: len(password) >= 8
print(valid_password("python123"))


# 103.👉⭐ real life lambda mini tasks :
# Task 1. Product list ko price ke basis par sort karo.
products = [
    {"name": "pen", "price": 10},
    {"name": "bag", "price": 600},
    {"name": "book", "price": 80},
]
print(sorted(products, key=lambda product: product["price"]))
#
# Task 2. Users me sirf active users filter karo.
users = [
    {"name": "Aman", "active": True},
    {"name": "Ravi", "active": False},
    {"name": "Neha", "active": True},
]
print(list(filter(lambda user: user["active"], users)))
#
# Task 3. Cart items ka total price nikalo.
cart = [
    {"item": "pen", "price": 10, "qty": 3},
    {"item": "book", "price": 80, "qty": 2},
]
total = sum(map(lambda item: item["price"] * item["qty"], cart))
print(total)


# 104.👉⭐ lambda revision test :
# 1. Lambda ki syntax likho.
# 2. Lambda me return keyword kyu nahi likhte?
# 3. Lambda vs def difference batao.
# 4. No argument lambda ka example likho.
# 5. Default argument lambda ka example likho.
# 6. *args lambda ka example likho.
# 7. **kwargs lambda ka example likho.
# 8. Conditional lambda ka example likho.
# 9. map ke sath lambda use karo.
# 10. filter ke sath lambda use karo.
# 11. reduce ke sath lambda use karo.
# 12. sorted key ke sath lambda use karo.
# 13. max key ke sath lambda use karo.
# 14. min key ke sath lambda use karo.
# 15. Lambda closure ka example likho.
# 16. Loop late-binding problem explain karo.
# 17. Late-binding fix likho.
# 18. Lambda me return statement ka error explain karo.
# 19. Lambda me assignment statement ka issue explain karo.
# 20. Complex logic ke liye lambda avoid kyu karte hain?
'''
