'''# 👉 default arguments in python :
# In this topic we will learn default arguments / default parameters deeply,
# same notes structure as function call topic.
# Default argument : function parameter ko pehle se ek value dena.
# Agar function call ke time us parameter ke liye argument pass nahi karte,
# to Python default value use karta hai.
# Agar argument pass kar dete hain, to passed value default value ko replace kar deti hai.
#
# 👉 syntax of default argument :
# def function_name(parameter=value):
#     statements
#
# 👉 example of default argument by code :
def greet(name, message="Hello"):
    print(message + ", " + name)

greet("Alice")                              # message default value Hello use karega
greet("Bob", "Good morning")                # message default value replace ho jayegi
#
# 👉 type/use of default arguments :
# Default arguments ko alag-alag situations me use kiya ja sakta hai:
# one default argument, multiple default arguments, required + default parameters,
# default with string/int/float/boolean/None/tuple, mutable default mistakes,
# None pattern, keyword-only defaults, *args/**kwargs ke sath defaults,
# lambda/method/class method/static method/async/generator ke sath defaults,
# aur common mistakes jaise wrong parameter order, mutable list/dict/set default.


# 1.👉⭐ default argument :
# Default argument wo value hoti hai jo function definition me parameter ke sath assign hoti hai.
# Isse parameter optional ban jata hai.
# example :
def student(name, course="Python"):
    print(name + " is learning " + course)

student("Alice")                            # course default Python
student("Bob", "Java")                      # course Java


# 2.👉⭐ default parameter :
# Default parameter wo parameter hota hai jiske paas default value hoti hai.
# Parameter function definition wali side hota hai.
# Argument function call wali side hota hai.
# example :
def show_city(name, city="Delhi"):          # city is default parameter
    print(name + " lives in " + city)

show_city("Alice")                          # city default Delhi


# 3.👉⭐ syntax of default argument :
# syntax :
# def function_name(parameter=value):
#     statements
# Default value assignment operator = se di jati hai.
# example :
def power(number, exponent=2):
    return number ** exponent

print(power(5))                              # this will print 25
print(power(5, 3))                           # this will print 125


# 4.👉⭐ required parameter :
# Required parameter ke liye function call ke time argument pass karna zaroori hota hai.
# Jiske paas default value nahi hoti, wo required parameter hota hai.
# example :
def add(a, b):
    return a + b

print(add(10, 20))                           # correct
# print(add(10))                             # wrong, b required argument missing


# 5.👉⭐ optional parameter :
# Optional parameter ke paas default value hoti hai.
# Agar caller value pass nahi karega, to default value use hogi.
# example :
def create_user(name, active=True):
    print(name, active)

create_user("Alice")                         # active default True
create_user("Bob", False)                    # active False


# 6.👉⭐ function with one default argument :
# Function me ek default argument ho sakta hai.
# example :
def multiply(number, factor=10):
    return number * factor

print(multiply(5))                           # this will print 50
print(multiply(5, 3))                        # this will print 15


# 7.👉⭐ function with multiple default arguments :
# Function me multiple default arguments ho sakte hain.
# Agar argument pass nahi hoga to har parameter apni default value use karega.
# example :
def make_profile(name="Unknown", age=0, city="Not given"):
    print(name, age, city)

make_profile()                               # all default values
make_profile("Alice", 20, "Delhi")           # all default values replaced


# 8.👉⭐ required and default parameters together :
# Required parameters aur default parameters ek function me together use ho sakte hain.
# Required parameters ko value dena compulsory hota hai.
# Default parameters optional hote hain.
# example :
def order_item(item, quantity=1):
    print(item + " quantity:", quantity)

order_item("Pen")                            # quantity default 1
order_item("Book", 3)                        # quantity 3


# 9.👉⭐ correct order of default parameters :
# Python me non-default/required parameter hamesha default parameter se pehle aata hai.
# Agar default parameter ke baad required parameter likhenge to SyntaxError aayega.
# correct example :
def student_info(name, age=18):
    print(name, age)

student_info("Alice")

# wrong example commented :
# def student_info(age=18, name):
#     print(name, age)


# 10.👉⭐ default argument overrides :
# Agar function call me default parameter ke liye value pass kar di,
# to default value use nahi hoti, passed value use hoti hai.
# example :
def greet(name, message="Hello"):
    print(message + ", " + name)

greet("Alice")                               # Hello, Alice
greet("Alice", "Welcome")                    # Welcome, Alice


# 11.👉⭐ passing default argument positionally :
# Default parameter ko positional argument ke roop me bhi value de sakte hain.
# Position ke according value assign hoti hai.
# example :
def introduce(name, city="Delhi"):
    print(name + " lives in " + city)

introduce("Alice", "Mumbai")                 # city Mumbai


# 12.👉⭐ passing default argument by keyword :
# Default parameter ko keyword argument se value dena readable hota hai.
# example :
def introduce(name, city="Delhi"):
    print(name + " lives in " + city)

introduce("Alice", city="Jaipur")            # city Jaipur


# 13.👉⭐ skipping default argument by keyword :
# Agar multiple default parameters hain, to keyword argument se beech wala ya last wala parameter set kar sakte hain.
# Jo parameter pass nahi hoga wo default use karega.
# example :
def booking(name, room_type="Standard", nights=1):
    print(name, room_type, nights)

booking("Alice", nights=3)                   # room_type default Standard, nights 3


# 14.👉⭐ default argument with string :
# String default value common hoti hai.
# example :
def format_name(name, prefix="Mr."):
    return prefix + " " + name

print(format_name("Sharma"))                 # this will print Mr. Sharma
print(format_name("Alice", "Ms."))           # this will print Ms. Alice


# 15.👉⭐ default argument with integer :
# Integer default value counters, limits, quantity, age etc. ke liye useful hoti hai.
# example :
def repeat_text(text, times=2):
    return text * times

print(repeat_text("Hi"))                     # this will print HiHi
print(repeat_text("Hi", 3))                  # this will print HiHiHi


# 16.👉⭐ default argument with float :
# Float default value rate, tax, discount, percentage ke liye use ho sakti hai.
# example :
def calculate_price(price, tax_rate=0.18):
    return price + (price * tax_rate)

print(calculate_price(100))                  # this will print 118.0


# 17.👉⭐ default argument with boolean :
# Boolean default value flags/settings ke liye useful hoti hai.
# example :
def send_message(message, uppercase=False):
    if uppercase:
        return message.upper()
    return message

print(send_message("hello"))                 # this will print hello
print(send_message("hello", True))           # this will print HELLO


# 18.👉⭐ default argument with None :
# None default value tab useful hoti hai jab no value ka signal dena ho.
# example :
def show_discount(price, discount=None):
    if discount is None:
        return price
    return price - discount

print(show_discount(1000))                   # this will print 1000
print(show_discount(1000, 100))              # this will print 900


# 19.👉⭐ default argument with tuple :
# Tuple immutable hota hai, isliye tuple default value generally safe hoti hai.
# example :
def show_subjects(subjects=("Math", "Science")):
    print(subjects)

show_subjects()                              # default tuple
show_subjects(("Python", "Java"))            # new tuple


# 20.👉⭐ default argument with list warning :
# List mutable hoti hai.
# Mutable default value same object ko multiple calls me reuse karti hai.
# Isliye list ko directly default value banana dangerous ho sakta hai.
# wrong example :
def add_student_wrong(name, students=[]):
    students.append(name)
    return students

print(add_student_wrong("Alice"))            # ['Alice']
print(add_student_wrong("Bob"))              # ['Alice', 'Bob'] same old list reused


# 21.👉⭐ correct way for list default argument :
# List ke liye default value None rakho.
# Function ke andar fresh list create karo.
# example :
def add_student(name, students=None):
    if students is None:
        students = []
    students.append(name)
    return students

print(add_student("Alice"))                  # ['Alice']
print(add_student("Bob"))                    # ['Bob'] fresh list


# 22.👉⭐ default argument with dictionary warning :
# Dictionary bhi mutable hoti hai.
# Direct default dictionary multiple calls me same dictionary reuse kar sakti hai.
# wrong example :
def add_marks_wrong(name, marks, record={}):
    record[name] = marks
    return record

print(add_marks_wrong("Alice", 90))          # {'Alice': 90}
print(add_marks_wrong("Bob", 80))            # {'Alice': 90, 'Bob': 80}


# 23.👉⭐ correct way for dictionary default argument :
# Dictionary ke liye default None use karo.
# Function ke andar new dictionary create karo.
# example :
def add_marks(name, marks, record=None):
    if record is None:
        record = {}
    record[name] = marks
    return record

print(add_marks("Alice", 90))                # {'Alice': 90}
print(add_marks("Bob", 80))                  # {'Bob': 80}


# 24.👉⭐ default argument with set warning :
# Set mutable hota hai.
# Direct set default value multiple calls me same set reuse karegi.
# wrong example :
def add_tag_wrong(tag, tags=set()):
    tags.add(tag)
    return tags

print(add_tag_wrong("python"))               # {'python'}
print(add_tag_wrong("function"))             # {'python', 'function'}


# 25.👉⭐ correct way for set default argument :
# Set ke liye bhi None pattern use karo.
# example :
def add_tag(tag, tags=None):
    if tags is None:
        tags = set()
    tags.add(tag)
    return tags

print(add_tag("python"))                     # {'python'}
print(add_tag("function"))                   # {'function'}


# 26.👉⭐ default values are evaluated once :
# Default value function define hote time ek baar evaluate hoti hai.
# Har function call par default value dobara create nahi hoti.
# Isi wajah se mutable default list/dict/set reuse hoti hai.
# example :
def show_default_id(items=[]):
    return id(items)

print(show_default_id())                     # same id
print(show_default_id())                     # same id


# 27.👉⭐ default value expression :
# Default value expression bhi ho sakti hai.
# Expression function define hote time evaluate hota hai.
# example :
default_limit = 10

def show_limit(limit=default_limit + 5):
    print(limit)

show_limit()                                 # this will print 15


# 28.👉⭐ changing outside variable after function definition :
# Default value define time par set hoti hai.
# Baad me outside variable change karne se existing default value change nahi hoti.
# example :
tax = 0.18

def bill_amount(price, tax_rate=tax):
    return price + (price * tax_rate)

tax = 0.50
print(bill_amount(100))                      # this will print 118.0, old tax 0.18 use hua


# 29.👉⭐ default value as function call :
# Default value function call bhi ho sakti hai.
# Lekin wo call function definition ke time ek baar execute hota hai, har call par nahi.
# example :
def create_default_code():
    print("default code created")
    return "DEFAULT"

def show_code(code=create_default_code()):    # create_default_code yahi par ek baar call hoga
    print(code)

show_code()
show_code()


# 30.👉⭐ need fresh value every call :
# Agar har call par fresh value chahiye, to default None rakho aur function ke andar value banao.
# example :
def show_fresh_code(code=None):
    if code is None:
        code = create_default_code()
    print(code)

show_fresh_code()                            # har call par fresh create ho sakta hai
show_fresh_code()


# 31.👉⭐ default argument cannot depend on another parameter directly :
# Default value me same function ke dusre parameter ko directly use nahi kar sakte.
# Kyunki default values function call se pehle, definition time par evaluate hoti hain.
# wrong example commented :
# def rectangle_area(length, width=length):
#     return length * width

# correct example :
def rectangle_area(length, width=None):
    if width is None:
        width = length
    return length * width

print(rectangle_area(5))                     # square area 25
print(rectangle_area(5, 3))                  # rectangle area 15


# 32.👉⭐ default argument with type hint :
# Default parameter ke sath type hint bhi use kar sakte hain.
# Type hint readability ke liye hota hai.
# example :
def greet_user(name: str, message: str = "Hello") -> str:
    return message + ", " + name

print(greet_user("Alice"))


# 33.👉⭐ None default with type hint :
# Agar default None hai to type hint me None ka possibility dikhana good practice hai.
# example :
def find_student(name: str, students: list[str] | None = None) -> bool:
    if students is None:
        students = []
    return name in students

print(find_student("Alice", ["Alice", "Bob"]))   # this will print True


# 34.👉⭐ default argument with positional-only parameter :
# Positional-only parameter ko default value de sakte hain.
# / ke left side wale parameters keyword se pass nahi ho sakte.
# example :
def divide(a, b=1, /):
    return a / b

print(divide(10))                            # b default 1
print(divide(10, 2))                         # b 2
# print(divide(a=10, b=2))                   # wrong, positional-only


# 35.👉⭐ default argument with keyword-only parameter :
# Keyword-only parameter ko default value de sakte hain.
# * ke baad wale parameters keyword-only hote hain.
# example :
def connect(host, *, port=3306):
    print(host, port)

connect("localhost")                         # port default 3306
connect("localhost", port=5432)              # port 5432


# 36.👉⭐ required keyword-only parameter with default parameter :
# * ke baad parameter agar default ke bina hai to required keyword-only hota hai.
# example :
def create_account(name, *, password, active=True):
    print(name, password, active)

create_account("Alice", password="abc123")   # active default True


# 37.👉⭐ default argument with *args :
# *args extra positional arguments collect karta hai.
# Default parameters *args se pehle ya keyword-only form me *args ke baad aa sakte hain.
# example :
def show_numbers(first, second=0, *others):
    print(first)
    print(second)
    print(others)

show_numbers(10)                             # second default 0, others empty tuple
show_numbers(10, 20, 30, 40)                 # second 20, others (30, 40)


# 38.👉⭐ keyword-only default after *args :
# *args ke baad jo normal named parameters hote hain wo keyword-only ban jate hain.
# Unhe default value bhi de sakte hain.
# example :
def total_marks(*marks, bonus=0):
    return sum(marks) + bonus

print(total_marks(80, 70, 90))               # bonus default 0
print(total_marks(80, 70, 90, bonus=5))      # bonus 5


# 39.👉⭐ default argument with **kwargs :
# **kwargs extra keyword arguments collect karta hai.
# Default parameters **kwargs se pehle hone chahiye.
# example :
def show_profile(name, age=18, **details):
    print(name)
    print(age)
    print(details)

show_profile("Alice", city="Delhi", course="Python")


# 40.👉⭐ correct full parameter order with defaults :
# Common correct order:
# positional-only, normal required, normal default, *args, keyword-only required,
# keyword-only default, **kwargs
# example :
def full_example(a, b, /, c, d=10, *args, e, f=20, **kwargs):
    print(a, b, c, d, args, e, f, kwargs)

full_example(1, 2, 3, 4, 5, 6, e=7, f=8, name="Alice")


# 41.👉⭐ default arguments improve readability :
# Default arguments function call ko short aur readable banate hain.
# Common value har call me repeat karne ki zaroorat nahi hoti.
# example :
def log_message(message, level="INFO"):
    print("[" + level + "] " + message)

log_message("Application started")           # default INFO
log_message("Something failed", "ERROR")     # ERROR


# 42.👉⭐ default arguments for configuration :
# Default arguments small settings/configuration ke liye useful hote hain.
# example :
def download_file(url, retries=3, timeout=10):
    print(url, retries, timeout)

download_file("example.com/file.txt")        # default retries and timeout
download_file("example.com/file.txt", timeout=20)


# 43.👉⭐ default argument as flag :
# Boolean default flag function behavior control kar sakta hai.
# example :
def format_text(text, title_case=False):
    if title_case:
        return text.title()
    return text.lower()

print(format_text("HELLO PYTHON"))           # this will print hello python
print(format_text("hello python", True))     # this will print Hello Python


# 44.👉⭐ avoid unclear boolean positional arguments :
# Boolean default argument ko keyword se pass karna zyada readable hota hai.
# example :
def save_file(filename, overwrite=False):
    print(filename, overwrite)

save_file("data.txt", overwrite=True)        # readable
# save_file("data.txt", True)                # chalega, lekin less readable


# 45.👉⭐ using None when zero is valid :
# Agar 0 valid value hai, to default None rakhna better hota hai.
# Warna 0 aur not provided me confusion ho sakta hai.
# example :
def apply_discount(price, discount=None):
    if discount is None:
        discount = 10
    return price - discount

print(apply_discount(100))                   # default discount 10
print(apply_discount(100, 0))                # discount 0 valid hai


# 46.👉⭐ using sentinel object for default argument :
# Kabhi-kabhi None bhi valid value ho sakta hai.
# Aise case me custom sentinel object use kar sakte hain.
# example :
not_given = object()

def set_nickname(name, nickname=not_given):
    if nickname is not_given:
        return name + " has no nickname"
    if nickname is None:
        return name + " nickname is intentionally empty"
    return name + " nickname is " + nickname

print(set_nickname("Alice"))                 # not provided
print(set_nickname("Alice", None))           # None intentionally passed
print(set_nickname("Alice", "Ally"))         # nickname passed


# 47.👉⭐ default argument and function documentation :
# Default arguments function signature me visible hote hain.
# Signature dekhkar user ko pata chal jata hai kaunsi value optional hai.
# example :
def search(query, limit=10, case_sensitive=False):
    return query, limit, case_sensitive

print(search("python"))


# 48.👉⭐ function __defaults__ :
# Python function ke positional/default values ko __defaults__ attribute me store karta hai.
# Ye tuple hota hai.
# example :
def example_defaults(a, b=10, c=20):
    return a + b + c

print(example_defaults.__defaults__)         # this will print (10, 20)


# 49.👉⭐ function __kwdefaults__ :
# Keyword-only default values __kwdefaults__ attribute me store hoti hain.
# Ye dictionary hoti hai.
# example :
def example_keyword_defaults(*, limit=10, active=True):
    print(limit, active)

print(example_keyword_defaults.__kwdefaults__)   # {'limit': 10, 'active': True}


# 50.👉⭐ changing __defaults__ manually :
# Function ki __defaults__ manually change ki ja sakti hai, lekin normal coding me avoid karna chahiye.
# Ye advanced behavior hai.
# example :
def add_values(a, b=10):
    return a + b

print(add_values(5))                         # this will print 15
add_values.__defaults__ = (20,)
print(add_values(5))                         # this will print 25


# 51.👉⭐ default argument and lambda :
# Lambda function me bhi default arguments use kar sakte hain.
# example :
add_tax = lambda price, tax=0.18: price + (price * tax)
print(add_tax(100))                          # this will print 118.0
print(add_tax(100, 0.05))                    # this will print 105.0


# 52.👉⭐ lambda default captures current value :
# Lambda default value definition time par value capture kar sakti hai.
# Ye loop ke andar common use case hai.
# example :
functions = []
for number in range(3):
    functions.append(lambda number=number: number)

print(functions[0]())                         # this will print 0
print(functions[1]())                         # this will print 1
print(functions[2]())                         # this will print 2


# 53.👉⭐ default argument in nested function :
# Nested function me bhi default arguments use kar sakte hain.
# example :
def outer(prefix):
    def inner(name, message=prefix):
        return message + " " + name
    return inner

hello_greet = outer("Hello")
print(hello_greet("Alice"))                  # this will print Hello Alice


# 54.👉⭐ default argument in decorator wrapper :
# Decorator wrapper me bhi default arguments ho sakte hain.
# example :
def simple_decorator(func):
    def wrapper(prefix="Result:"):
        return prefix + " " + str(func())
    return wrapper

@simple_decorator
def get_number():
    return 100

print(get_number())                          # this will print Result: 100
print(get_number("Value:"))                  # this will print Value: 100


# 55.👉⭐ default argument in recursive function :
# Recursive function me default argument use ho sakta hai,
# lekin mutable default avoid karna chahiye.
# example :
def countdown(number, step=1):
    if number <= 0:
        return "Done"
    print(number)
    return countdown(number - step, step)

print(countdown(3))                          # 3, 2, 1, Done


# 56.👉⭐ default argument in method :
# Class methods/instance methods me default arguments use ho sakte hain.
# example :
class Calculator:
    def add(self, a, b=0):
        return a + b

calc = Calculator()
print(calc.add(10))                          # this will print 10
print(calc.add(10, 5))                       # this will print 15


# 57.👉⭐ default argument in class method :
# Class method me bhi default parameter ho sakta hai.
# example :
class Person:
    def __init__(self, name, role):
        self.name = name
        self.role = role

    @classmethod
    def create(cls, name, role="Student"):
        return cls(name, role)

person1 = Person.create("Alice")
print(person1.name, person1.role)            # this will print Alice Student


# 58.👉⭐ default argument in static method :
# Static method utility function ki tarah default arguments use kar sakta hai.
# example :
class TextHelper:
    @staticmethod
    def surround(text, left="[", right="]"):
        return left + text + right

print(TextHelper.surround("Python"))         # this will print [Python]


# 59.👉⭐ default argument in async function :
# Async function me bhi default arguments allowed hain.
# example :
import asyncio

async def async_greet(name, message="Hello"):
    return message + ", " + name

async def main():
    print(await async_greet("Alice"))
    print(await async_greet("Bob", "Welcome"))

asyncio.run(main())


# 60.👉⭐ default argument in generator function :
# Generator function me default arguments use ho sakte hain.
# example :
def count_up_to(limit=3):
    count = 1
    while count <= limit:
        yield count
        count = count + 1

for value in count_up_to():
    print(value)                             # this will print 1, 2, 3


# 61.👉⭐ default argument with range limit :
# Default argument loops ke limit ko control kar sakta hai.
# example :
def multiplication_table(number, upto=10):
    for i in range(1, upto + 1):
        print(number, "x", i, "=", number * i)

multiplication_table(2, upto=3)


# 62.👉⭐ default argument and unpacking with * :
# List/tuple unpacking se default parameter ko value mil sakti hai.
# example :
def show(a, b=10, c=20):
    print(a, b, c)

values = [1, 2]
show(*values)                                # a=1, b=2, c default 20


# 63.👉⭐ default argument and unpacking with ** :
# Dictionary unpacking se default parameter ko keyword value mil sakti hai.
# example :
def show_student(name, age=18, course="Python"):
    print(name, age, course)

details = {"name": "Alice", "course": "Java"}
show_student(**details)                      # age default 18


# 64.👉⭐ extra dictionary key with default arguments :
# Agar dictionary me extra key ho aur function me **kwargs nahi hai, to error aayega.
# Agar **kwargs hai to extra keys collect ho sakti hain.
# example :
def show_student_safe(name, age=18, **extra):
    print(name, age, extra)

details = {"name": "Alice", "course": "Python"}
show_student_safe(**details)                 # course extra me jayega


# 65.👉⭐ duplicate argument mistake with default parameter :
# Agar same parameter ko positional aur keyword dono se value mil jaye to error hota hai.
# example :
def display(name, message="Hello"):
    print(message, name)

display("Alice", message="Welcome")          # correct
# display("Alice", "Hi", message="Welcome")  # wrong, message ko do values mil gayi


# 66.👉⭐ too many arguments with default parameter :
# Default parameter optional hota hai, unlimited arguments accept nahi karta.
# Agar *args nahi hai to extra positional argument error dega.
# example :
def add_two(a, b=0):
    return a + b

print(add_two(10))                           # correct
# print(add_two(10, 20, 30))                 # wrong, too many positional arguments


# 67.👉⭐ missing required argument with default parameter :
# Default parameter hone ka matlab ye nahi ki sab parameters optional ho gaye.
# Required parameter ke liye value zaroori hai.
# example :
def send_email(to, subject="No subject"):
    print(to, subject)

send_email("user@example.com")               # correct
# send_email()                               # wrong, to required hai


# 68.👉⭐ default argument should not hide important input :
# Jo value function ke kaam ke liye essential hai use required parameter banana better hota hai.
# Default sirf common/optional values ke liye use karo.
# example :
def calculate_area(length, width=1):
    return length * width

print(calculate_area(5))                     # width default 1
print(calculate_area(5, 3))                  # width 3


# 69.👉⭐ default argument should be simple :
# Default value usually simple and predictable honi chahiye.
# Complex changing object ko default banana confusion create kar sakta hai.
# example :
def create_title(name, prefix="Student"):
    return prefix + ": " + name

print(create_title("Alice"))


# 70.👉⭐ default arguments make backward compatible changes :
# Agar old function me new optional parameter default value ke sath add karte hain,
# to old function calls break nahi hote.
# example :
def old_greet(name):
    return "Hello " + name

def new_greet(name, punctuation="!"):
    return "Hello " + name + punctuation

print(old_greet("Alice"))                    # old style
print(new_greet("Alice"))                    # old call still works
print(new_greet("Alice", "."))               # new option


# 🔥 important notes :
# 1. Default argument parameter ko optional banata hai.
# 2. Agar argument pass nahi hota to default value use hoti hai.
# 3. Agar argument pass hota hai to passed value default value ko replace kar deti hai.
# 4. Required parameters hamesha default parameters se pehle likhne chahiye.
# 5. Default values function define hote time ek baar evaluate hoti hain.
# 6. Mutable default values like list, dictionary, set avoid karni chahiye.
# 7. Mutable defaults ke liye None pattern use karo.
# 8. Tuple/string/number/boolean jaise immutable defaults generally safe hote hain.
# 9. None use karte time is None se check karna best practice hai.
# 10. Agar None valid value ho to sentinel object use kar sakte hain.
# 11. Default argument ko positional ya keyword dono tarah se pass kar sakte hain.
# 12. Keyword se default arguments pass karna zyada readable hota hai.
# 13. Positional-only default parameters keyword se pass nahi ho sakte.
# 14. Keyword-only default parameters ko keyword se hi pass karna hota hai.
# 15. *args ke baad named default parameters keyword-only ban jate hain.
# 16. **kwargs se pehle default parameters likhe jate hain.
# 17. Function ke defaults __defaults__ me store hote hain.
# 18. Keyword-only defaults __kwdefaults__ me store hote hain.
# 19. Lambda, method, async function, generator function me bhi default arguments use ho sakte hain.
# 20. Default arguments function calls ko short, readable aur flexible banate hain.
# 21. Boolean default flags ko keyword se pass karna readable hota hai.
# 22. Default value dusre parameter par directly depend nahi kar sakti.
# 23. Har call par fresh value chahiye to default None rakho aur function ke andar value create karo.
# 24. Default arguments backward compatible changes ke liye useful hote hain.
# 25. Important/required input ko default ke peeche hide nahi karna chahiye.


# 👉 all topic names only :
# default argument
# default parameter
# 👉 syntax of default argument
# required parameter
# optional parameter
# function with one default argument
# function with multiple default arguments
# required and default parameters together
# correct order of default parameters
# default argument overrides
# passing default argument positionally
# passing default argument by keyword
# skipping default argument by keyword
# default argument with string
# default argument with integer
# default argument with float
# default argument with boolean
# default argument with None
# default argument with tuple
# default argument with list warning
# correct way for list default argument
# default argument with dictionary warning
# correct way for dictionary default argument
# default argument with set warning
# correct way for set default argument
# default values are evaluated once
# default value expression
# changing outside variable after function definition
# default value as function call
# need fresh value every call
# default argument cannot depend on another parameter directly
# default argument with type hint
# None default with type hint
# default argument with positional-only parameter
# default argument with keyword-only parameter
# required keyword-only parameter with default parameter
# default argument with *args
# keyword-only default after *args
# default argument with **kwargs
# correct full parameter order with defaults
# default arguments improve readability
# default arguments for configuration
# default argument as flag
# avoid unclear boolean positional arguments
# using None when zero is valid
# using sentinel object for default argument
# default argument and function documentation
# function __defaults__
# function __kwdefaults__
# changing __defaults__ manually
# default argument and lambda
# lambda default captures current value
# default argument in nested function
# default argument in decorator wrapper
# default argument in recursive function
# default argument in method
# default argument in class method
# default argument in static method
# default argument in async function
# default argument in generator function
# default argument with range limit
# default argument and unpacking with *
# default argument and unpacking with **
# extra dictionary key with default arguments
# duplicate argument mistake with default parameter
# too many arguments with default parameter
# missing required argument with default parameter
# default argument should not hide important input
# default argument should be simple
# default arguments make backward compatible changes
'''
