'''# 👉 method types in python :
# In this topic we will learn method types deeply, same notes structure as function call topic.
# Method wo function hota hai jo class ke andar define hota hai.
# Python me common method types hain:
# instance method, class method, static method, magic/dunder method, property method.
# Method function jaisa hi hota hai, lekin class/object ke context me kaam karta hai.
#
# 👉 syntax of method types :
# class ClassName:
#     def instance_method(self):
#         statements
#
#     @classmethod
#     def class_method(cls):
#         statements
#
#     @staticmethod
#     def static_method():
#         statements
#
# 👉 example of method types by code :
class Student:
    school = "ABC School"

    def __init__(self, name):
        self.name = name

    def show_name(self):
        return self.name

    @classmethod
    def show_school(cls):
        return cls.school

    @staticmethod
    def show_message():
        return "Learning Python"

student = Student("Alice")
print(student.show_name())
print(Student.show_school())
print(Student.show_message())
#
# 👉 type/use of method types :
# Method types ko alag-alag situations me use kiya ja sakta hai:
# instance data access, class data access, utility logic, alternative constructors,
# validation, factory methods, magic behavior, operator overloading, properties,
# inheritance, super(), overriding, decorators, aur common mistakes jaise self/cls missing.


# 1.👉⭐ method :
# Class ke andar define function method hota hai.
# example :
class Greeter:
    def greet(self):
        return "Hello"

greeter = Greeter()
print(greeter.greet())


# 2.👉⭐ instance method :
# Instance method object/instance ke data ke sath kaam karta hai.
# Iska first parameter self hota hai.
# example :
class Person:
    def __init__(self, name):
        self.name = name

    def show_name(self):
        return self.name

person = Person("Alice")
print(person.show_name())


# 3.👉⭐ self parameter :
# self current object ko refer karta hai.
# self ke through instance attributes access hote hain.
# example :
class Counter:
    def __init__(self):
        self.count = 0

    def increase(self):
        self.count = self.count + 1
        return self.count

counter = Counter()
print(counter.increase())


# 4.👉⭐ bound method :
# Object ke through method access karne par bound method milta hai.
# self automatically bind hota hai.
# example :
class Demo:
    def show(self):
        return "Demo"

demo = Demo()
method = demo.show
print(method())


# 5.👉⭐ unbound-like function from class :
# Class ke through instance method access karne par function object milta hai,
# jise self manually pass karna hota hai.
# example :
class Tool:
    def show(self):
        return "Tool"

tool = Tool()
print(Tool.show(tool))


# 6.👉⭐ class method :
# Class method class ke data ke sath kaam karta hai.
# Iska first parameter cls hota hai.
# @classmethod decorator use hota hai.
# example :
class School:
    name = "ABC"

    @classmethod
    def show_name(cls):
        return cls.name

print(School.show_name())


# 7.👉⭐ cls parameter :
# cls current class ko refer karta hai.
# cls ka use class attributes ya alternative constructors ke liye hota hai.
# example :
class User:
    default_role = "Student"

    @classmethod
    def show_role(cls):
        return cls.default_role

print(User.show_role())


# 8.👉⭐ class method as factory :
# Class method alternative constructor/factory method bana sakta hai.
# example :
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def from_string(cls, text):
        name, age = text.split(",")
        return cls(name, int(age))

student = Student.from_string("Alice,20")
print(student.name, student.age)


# 9.👉⭐ static method :
# Static method class ke andar utility function hota hai.
# Isme self ya cls automatically pass nahi hota.
# @staticmethod decorator use hota hai.
# example :
class MathHelper:
    @staticmethod
    def square(number):
        return number * number

print(MathHelper.square(5))


# 10.👉⭐ static method as utility :
# Jab method ko instance/class data ki zaroorat nahi hoti, static method use ho sakta hai.
# example :
class Validator:
    @staticmethod
    def is_adult(age):
        return age >= 18

print(Validator.is_adult(20))


# 11.👉⭐ instance method vs class method :
# Instance method self object data access karta hai.
# Class method cls class data access karta hai.
# example :
class Example:
    category = "Demo"

    def instance_info(self):
        return "instance method"

    @classmethod
    def class_info(cls):
        return cls.category

example = Example()
print(example.instance_info())
print(Example.class_info())


# 12.👉⭐ class method vs static method :
# Class method cls receive karta hai.
# Static method self/cls receive nahi karta.
# example :
class Compare:
    value = 10

    @classmethod
    def class_value(cls):
        return cls.value

    @staticmethod
    def static_value():
        return 20

print(Compare.class_value())
print(Compare.static_value())


# 13.👉⭐ calling method from object :
# Instance methods object ke through call hote hain.
# example :
class Message:
    def show(self):
        print("Hello")

msg = Message()
msg.show()


# 14.👉⭐ calling method from class :
# Class method aur static method class ke through call ho sakte hain.
# example :
class Info:
    @staticmethod
    def show():
        return "Info"

print(Info.show())


# 15.👉⭐ __init__ method :
# __init__ object initialize karta hai.
# Ye constructor-like method hai.
# example :
class Product:
    def __init__(self, name):
        self.name = name

product = Product("Book")
print(product.name)


# 16.👉⭐ __str__ method :
# __str__ object ka readable string representation return karta hai.
# example :
class Book:
    def __init__(self, title):
        self.title = title

    def __str__(self):
        return self.title

book = Book("Python Book")
print(book)


# 17.👉⭐ __repr__ method :
# __repr__ developer-friendly representation return karta hai.
# example :
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Point({self.x}, {self.y})"

print(repr(Point(2, 3)))


# 18.👉⭐ __len__ method :
# __len__ len(object) ke behavior ko define karta hai.
# example :
class Bag:
    def __init__(self, items):
        self.items = items

    def __len__(self):
        return len(self.items)

bag = Bag(["Pen", "Book"])
print(len(bag))


# 19.👉⭐ __call__ method :
# __call__ object ko callable banata hai.
# example :
class Doubler:
    def __call__(self, number):
        return number * 2

doubler = Doubler()
print(doubler(5))


# 20.👉⭐ __add__ method :
# __add__ + operator ka behavior define kar sakta hai.
# example :
class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return Number(self.value + other.value)

result = Number(10) + Number(20)
print(result.value)


# 21.👉⭐ property method :
# @property method ko attribute ki tarah access karne deta hai.
# example :
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    @property
    def area(self):
        return self.length * self.width

rectangle = Rectangle(5, 3)
print(rectangle.area)


# 22.👉⭐ property setter :
# @property_name.setter attribute assignment control karta hai.
# example :
class User:
    def __init__(self):
        self._name = ""

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value.title()

user = User()
user.name = "alice"
print(user.name)


# 23.👉⭐ method overriding :
# Child class parent method ko same naam se redefine kar sakti hai.
# example :
class Parent:
    def greet(self):
        return "Hello from Parent"

class Child(Parent):
    def greet(self):
        return "Hello from Child"

child = Child()
print(child.greet())


# 24.👉⭐ super function :
# super() parent class ka method call karne ke liye use hota hai.
# example :
class Base:
    def greet(self):
        return "Base"

class Derived(Base):
    def greet(self):
        return super().greet() + " Derived"

print(Derived().greet())


# 25.👉⭐ private helper method convention :
# Single underscore method internal/helper method indicate karta hai.
# example :
class Text:
    def _clean(self, value):
        return value.strip().title()

    def format(self, value):
        return self._clean(value)

print(Text().format(" alice "))


# 26.👉⭐ method with *args :
# Method *args receive kar sakta hai.
# example :
class Total:
    def add_all(self, *numbers):
        return sum(numbers)

print(Total().add_all(1, 2, 3))


# 27.👉⭐ method with **kwargs :
# Method **kwargs receive kar sakta hai.
# example :
class Profile:
    def create(self, **details):
        return details

print(Profile().create(name="Alice", age=20))


# 28.👉⭐ async method :
# Class method async bhi ho sakta hai.
# example :
import asyncio

class AsyncTool:
    async def get_data(self):
        return "data"

async def main():
    tool = AsyncTool()
    print(await tool.get_data())

asyncio.run(main())


# 29.👉⭐ generator method :
# Method generator bhi ho sakta hai.
# example :
class Counter:
    def count_up_to(self, limit):
        for number in range(1, limit + 1):
            yield number

print(list(Counter().count_up_to(3)))


# 30.👉⭐ method docstring :
# Methods me docstrings use kar sakte hain.
# example :
class DocDemo:
    def show(self):
        """Return demo text."""
        return "demo"

print(DocDemo().show.__doc__)


# 31.👉⭐ method type hints :
# Methods me parameter aur return type hints use ho sakte hain.
# example :
class TypedCalculator:
    def add(self, a: int, b: int) -> int:
        return a + b

print(TypedCalculator().add(10, 20))


# 32.👉⭐ common mistake: missing self :
# Instance method me self first parameter hona chahiye.
# example commented :
# class Wrong:
#     def show():
#         return "wrong"
# Wrong().show()                             # TypeError


# 33.👉⭐ common mistake: using self in static method :
# Static method self automatically receive nahi karta.
# example :
class StaticDemo:
    @staticmethod
    def show():
        return "static"

print(StaticDemo.show())


# 34.👉⭐ common mistake: modifying class attribute via self :
# self.attribute assignment instance attribute create kar sakta hai.
# Class attribute modify karna ho to cls/class name use karo.
# example :
class Demo:
    value = 10

    def change(self):
        self.value = 20

demo = Demo()
demo.change()
print(demo.value)
print(Demo.value)


# 35.👉⭐ when to use instance method :
# Jab object/instance data use karna ho, instance method use karo.
# example :
class Account:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount
        return self.balance

print(Account(100).deposit(50))


# 36.👉⭐ when to use class method :
# Jab class data ya alternative constructor chahiye ho, class method use karo.
# example :
class Config:
    default_name = "Default"

    @classmethod
    def create_default(cls):
        return cls.default_name

print(Config.create_default())


# 37.👉⭐ when to use static method :
# Jab logic class se related hai but self/cls data ki zaroorat nahi, static method use karo.
# example :
class NumberTool:
    @staticmethod
    def is_positive(number):
        return number > 0

print(NumberTool.is_positive(10))


# 38.👉⭐ method best practice :
# Instance data ke liye self, class data ke liye cls,
# utility logic ke liye staticmethod use karo.
# example :
class BestPractice:
    category = "example"

    def instance(self):
        return "instance"

    @classmethod
    def class_based(cls):
        return cls.category

    @staticmethod
    def utility():
        return "utility"

print(BestPractice().instance())
print(BestPractice.class_based())
print(BestPractice.utility())


# 🔥 important notes :
# 1. Class ke andar function method hota hai.
# 2. Instance method self receive karta hai.
# 3. self current object ko refer karta hai.
# 4. Class method cls receive karta hai.
# 5. @classmethod class method banata hai.
# 6. Static method self/cls receive nahi karta.
# 7. @staticmethod static method banata hai.
# 8. __init__ object initialize karta hai.
# 9. Magic methods double underscore wale special methods hote hain.
# 10. @property method ko attribute ki tarah access karne deta hai.
# 11. super() parent method call karta hai.
# 12. Method overriding child class behavior change karta hai.
# 13. Missing self common error hai.
# 14. Instance method object data ke liye use hota hai.
# 15. Class method class data/factory ke liye use hota hai.
# 16. Static method utility logic ke liye use hota hai.


# 👉 all topic names only :
# method
# instance method
# self parameter
# bound method
# unbound-like function from class
# class method
# cls parameter
# class method as factory
# static method
# static method as utility
# instance method vs class method
# class method vs static method
# calling method from object
# calling method from class
# __init__ method
# __str__ method
# __repr__ method
# __len__ method
# __call__ method
# __add__ method
# property method
# property setter
# method overriding
# super function
# private helper method convention
# method with *args
# method with **kwargs
# async method
# generator method
# method docstring
# method type hints
# common mistake: missing self
# common mistake: using self in static method
# common mistake: modifying class attribute via self
# when to use instance method
# when to use class method
# when to use static method
# method best practice
'''
