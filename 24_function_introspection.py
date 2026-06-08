'''# 👉 function introspection in python :
# In this topic we will learn function introspection deeply, same notes structure as function call topic.
# Introspection ka matlab hota hai runtime par kisi object/function ke baare me information nikalna.
# Python me function bhi object hota hai, isliye function ke attributes, signature,
# annotations, defaults, docstring, closure, code object, module, name sab inspect kar sakte hain.
#
# 👉 syntax/example idea of function introspection :
# function.__name__
# function.__doc__
# function.__annotations__
# inspect.signature(function)
#
# 👉 example of function introspection by code :
import inspect

def add(a: int, b: int = 0) -> int:
    """Return sum of two numbers."""
    return a + b

print(add.__name__)
print(add.__doc__)
print(add.__annotations__)
print(inspect.signature(add))
#
# 👉 type/use of function introspection :
# Function introspection ko alag-alag situations me use kiya ja sakta hai:
# function name, docstring, annotations, defaults, keyword defaults,
# signature, parameters, return annotation, module, qualname, code object,
# closure, globals, dict attributes, source code, decorators metadata,
# callable check, help, dir, vars, aur common mistakes.


# 1.👉⭐ function introspection :
# Function introspection runtime par function ke baare me information nikalna hai.
# example :
def greet(name):
    return "Hello " + name

print(greet.__name__)


# 2.👉⭐ function object :
# Python me function object hota hai.
# Object hone ki wajah se function ke attributes hote hain.
# example :
print(type(greet))


# 3.👉⭐ __name__ attribute :
# __name__ function ka simple name batata hai.
# example :
def show():
    pass

print(show.__name__)


# 4.👉⭐ __doc__ attribute :
# __doc__ function docstring store karta hai.
# example :
def documented():
    """This function has a docstring."""
    return None

print(documented.__doc__)


# 5.👉⭐ __annotations__ attribute :
# __annotations__ type hints dictionary store karta hai.
# example :
def typed(a: int, b: str) -> str:
    return b * a

print(typed.__annotations__)


# 6.👉⭐ __defaults__ attribute :
# __defaults__ positional/default parameter values tuple me store karta hai.
# example :
def default_example(a, b=10, c=20):
    return a + b + c

print(default_example.__defaults__)


# 7.👉⭐ __kwdefaults__ attribute :
# __kwdefaults__ keyword-only defaults dictionary me store karta hai.
# example :
def keyword_default_example(*, limit=10, active=True):
    return limit, active

print(keyword_default_example.__kwdefaults__)


# 8.👉⭐ __module__ attribute :
# __module__ batata hai function kis module me define hua hai.
# example :
print(greet.__module__)


# 9.👉⭐ __qualname__ attribute :
# __qualname__ qualified name batata hai, nested functions/classes me useful hai.
# example :
def outer():
    def inner():
        pass
    return inner

inner_func = outer()
print(inner_func.__qualname__)


# 10.👉⭐ __dict__ attribute :
# Function custom attributes __dict__ me store kar sakta hai.
# example :
def hello():
    return "Hello"

hello.language = "English"
print(hello.__dict__)


# 11.👉⭐ dir function :
# dir(function) function ke available attributes/methods ki list show karta hai.
# example :
print("__name__" in dir(hello))


# 12.👉⭐ vars function :
# vars(function) function ka __dict__ return karta hai.
# example :
print(vars(hello))


# 13.👉⭐ callable function :
# callable() check karta hai function/callable object call ho sakta hai ya nahi.
# example :
print(callable(hello))
print(callable(10))


# 14.👉⭐ inspect module :
# inspect module introspection ke liye powerful tools provide karta hai.
# example :
print(inspect.isfunction(hello))


# 15.👉⭐ inspect.signature :
# inspect.signature(function) function signature return karta hai.
# example :
def create_user(name, age=18, *, active=True):
    return name, age, active

signature = inspect.signature(create_user)
print(signature)


# 16.👉⭐ signature parameters :
# Signature object se parameters inspect kar sakte hain.
# example :
for name, parameter in signature.parameters.items():
    print(name, parameter.kind, parameter.default)


# 17.👉⭐ return annotation from signature :
# Signature return_annotation function ka return type hint dikha sakta hai.
# example :
def add_typed(a: int, b: int) -> int:
    return a + b

sig = inspect.signature(add_typed)
print(sig.return_annotation)


# 18.👉⭐ parameter kind :
# Parameter kind positional, keyword-only, varargs, kwargs etc. batata hai.
# example :
def kind_example(a, /, b, *args, c, **kwargs):
    pass

for name, param in inspect.signature(kind_example).parameters.items():
    print(name, param.kind)


# 19.👉⭐ bind arguments :
# signature.bind arguments ko parameters se bind kar sakta hai.
# example :
sig = inspect.signature(create_user)
bound = sig.bind("Alice", active=False)
print(bound.arguments)


# 20.👉⭐ apply defaults :
# Bound arguments me defaults apply kar sakte hain.
# example :
bound.apply_defaults()
print(bound.arguments)


# 21.👉⭐ inspect.getdoc :
# inspect.getdoc cleaned docstring return karta hai.
# example :
def doc_example():
    """
    Cleaned documentation.
    """
    pass

print(inspect.getdoc(doc_example))


# 22.👉⭐ inspect.getsource :
# inspect.getsource function ka source code return kar sakta hai.
# Interactive/compiled contexts me fail bhi ho sakta hai.
# example commented :
# print(inspect.getsource(add_typed))


# 23.👉⭐ inspect.iscoroutinefunction :
# Async function check karne ke liye inspect.iscoroutinefunction use hota hai.
# example :
async def async_func():
    pass

print(inspect.iscoroutinefunction(async_func))


# 24.👉⭐ inspect.isgeneratorfunction :
# Generator function check karne ke liye inspect.isgeneratorfunction use hota hai.
# example :
def gen_func():
    yield 1

print(inspect.isgeneratorfunction(gen_func))


# 25.👉⭐ __code__ object :
# Function ka __code__ object internal code information rakhta hai.
# Advanced introspection hai.
# example :
def code_example(a, b):
    total = a + b
    return total

print(code_example.__code__)


# 26.👉⭐ code object variable names :
# co_varnames local variable/parameter names show karta hai.
# example :
print(code_example.__code__.co_varnames)


# 27.👉⭐ code object argument count :
# co_argcount positional argument count show karta hai.
# example :
print(code_example.__code__.co_argcount)


# 28.👉⭐ code object filename :
# co_filename batata hai code kis file se hai.
# example :
print(code_example.__code__.co_filename)


# 29.👉⭐ code object first line number :
# co_firstlineno function definition ki first line number show karta hai.
# example :
print(code_example.__code__.co_firstlineno)


# 30.👉⭐ closure introspection :
# __closure__ closure cells show karta hai.
# example :
def make_closure(value):
    def inner():
        return value
    return inner

closure_func = make_closure("Python")
print(closure_func.__closure__)


# 31.👉⭐ closure cell contents :
# cell_contents captured value show karta hai.
# example :
print(closure_func.__closure__[0].cell_contents)


# 32.👉⭐ free variable names :
# __code__.co_freevars closure free variable names show karta hai.
# example :
print(closure_func.__code__.co_freevars)


# 33.👉⭐ globals of function :
# __globals__ function ke global namespace dictionary ko refer karta hai.
# example :
global_value = "Global"
def use_global():
    return global_value

print("global_value" in use_global.__globals__)


# 34.👉⭐ function metadata after decorator :
# Decorator metadata hide kar sakta hai agar functools.wraps use na ho.
# example :
def bad_decorator(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@bad_decorator
def original():
    """Original doc."""
    return "ok"

print(original.__name__)
print(original.__doc__)


# 35.👉⭐ preserving metadata with wraps :
# functools.wraps original metadata preserve karta hai.
# example :
from functools import wraps

def good_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@good_decorator
def original_good():
    """Good doc."""
    return "ok"

print(original_good.__name__)
print(original_good.__doc__)


# 36.👉⭐ help function introspection :
# help() docstring aur signature jaisi information show kar sakta hai.
# example commented :
# help(original_good)


# 37.👉⭐ function id :
# id(function) function object ki identity show karta hai.
# example :
print(id(original_good))


# 38.👉⭐ function equality :
# Same function reference equal hota hai.
# example :
same_ref = original_good
print(same_ref is original_good)


# 39.👉⭐ lambda introspection :
# Lambda ka __name__ usually <lambda> hota hai.
# example :
double = lambda number: number * 2
print(double.__name__)


# 40.👉⭐ method introspection :
# Bound method ka __self__ object aur __func__ original function show kar sakta hai.
# example :
class Demo:
    def method(self):
        return "method"

demo = Demo()
print(demo.method.__self__)
print(demo.method.__func__)


# 41.👉⭐ partial introspection :
# functools.partial object me func, args, keywords hote hain.
# example :
from functools import partial

def power(base, exponent):
    return base ** exponent

square = partial(power, exponent=2)
print(square.func)
print(square.args)
print(square.keywords)


# 42.👉⭐ annotations are metadata :
# Type annotations metadata hain; runtime enforce nahi hoti.
# example :
def annotated_func(value: int) -> int:
    return value

print(annotated_func.__annotations__)


# 43.👉⭐ changing function attributes :
# Function attributes manually change kiye ja sakte hain, lekin carefully use karo.
# example :
def custom():
    return "custom"

custom.description = "Custom function"
print(custom.description)


# 44.👉⭐ common mistake: relying on __name__ after decorator :
# wraps ke bina __name__ wrapper ho sakta hai.
# example upar bad_decorator me dikhaya gaya.


# 45.👉⭐ common mistake: modifying __defaults__ carelessly :
# __defaults__ change karna possible hai, lekin confusing ho sakta hai.
# example :
def add_default(a, b=10):
    return a + b

print(add_default(5))
add_default.__defaults__ = (20,)
print(add_default(5))


# 46.👉⭐ when to use introspection :
# Debugging, documentation tools, decorators, frameworks, validation me introspection useful hota hai.
# example :
def show_signature(func):
    print(inspect.signature(func))

show_signature(add_default)


# 47.👉⭐ when not to overuse introspection :
# Normal application logic me too much introspection code ko complex bana sakta hai.
# Direct clear function calls better hote hain.
# example :
print(add_default(10))


# 48.👉⭐ introspection best practice :
# Introspection ko debugging/tools/decorators ke liye use karo,
# aur production logic me simple/readable approach prefer karo.
# example :
def describe_function(func):
    return {
        "name": func.__name__,
        "doc": inspect.getdoc(func),
        "signature": str(inspect.signature(func)),
    }

print(describe_function(add_typed))


# 🔥 important notes :
# 1. Introspection runtime par object/function information nikalna hota hai.
# 2. Function Python me object hota hai.
# 3. __name__ function name batata hai.
# 4. __doc__ docstring batata hai.
# 5. __annotations__ type hints dictionary batata hai.
# 6. __defaults__ default positional values batata hai.
# 7. __kwdefaults__ keyword-only defaults batata hai.
# 8. __module__ function ka module batata hai.
# 9. __qualname__ qualified name batata hai.
# 10. inspect.signature function signature batata hai.
# 11. Signature parameters parameter kind/default/annotation show karte hain.
# 12. __code__ internal code object hota hai.
# 13. __closure__ closure cells show karta hai.
# 14. __globals__ function global namespace refer karta hai.
# 15. functools.wraps decorator metadata preserve karta hai.
# 16. Lambda ka name usually <lambda> hota hai.
# 17. Method me __self__ aur __func__ inspect kiye ja sakte hain.
# 18. partial object me func, args, keywords hote hain.
# 19. Introspection decorators/frameworks/debugging me useful hai.
# 20. Overuse introspection readability kam kar sakta hai.


# 👉 all topic names only :
# function introspection
# function object
# __name__ attribute
# __doc__ attribute
# __annotations__ attribute
# __defaults__ attribute
# __kwdefaults__ attribute
# __module__ attribute
# __qualname__ attribute
# __dict__ attribute
# dir function
# vars function
# callable function
# inspect module
# inspect.signature
# signature parameters
# return annotation from signature
# parameter kind
# bind arguments
# apply defaults
# inspect.getdoc
# inspect.getsource
# inspect.iscoroutinefunction
# inspect.isgeneratorfunction
# __code__ object
# code object variable names
# code object argument count
# code object filename
# code object first line number
# closure introspection
# closure cell contents
# free variable names
# globals of function
# function metadata after decorator
# preserving metadata with wraps
# help function introspection
# function id
# function equality
# lambda introspection
# method introspection
# partial introspection
# annotations are metadata
# changing function attributes
# common mistake: relying on __name__ after decorator
# common mistake: modifying __defaults__ carelessly
# when to use introspection
# when not to overuse introspection
# introspection best practice
'''
