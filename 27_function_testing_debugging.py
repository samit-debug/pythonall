'''# 👉 function testing and debugging in python :
# In this topic we will learn function testing and debugging deeply, same notes structure as function call topic.
# Testing ka matlab function ka output expected result se compare karna.
# Debugging ka matlab bug/error ka reason find karke fix karna.
# Good functions testable hote hain: input clear, output predictable, side effects kam.
#
# 👉 syntax/example idea of testing :
# assert function_call(input) == expected_output
#
# 👉 example of function testing by code :
def add(a, b):
    return a + b

assert add(2, 3) == 5
print("Test passed")
#
# 👉 type/use of testing and debugging :
# Is topic me assert, manual testing, edge cases, unittest, pytest idea, print debugging,
# pdb, breakpoint, debugging recursion, testing exceptions, testing pure functions,
# test cases, and common mistakes cover honge.


# 1.👉⭐ testing :
# Testing function ke behavior ko verify karta hai.
# example :
def square(number):
    return number * number

assert square(5) == 25


# 2.👉⭐ manual testing :
# Function ko values ke sath call karke output check karna manual testing hai.
# example :
print(square(2))
print(square(10))


# 3.👉⭐ assert statement :
# assert condition false hone par AssertionError deta hai.
# example :
assert square(3) == 9


# 4.👉⭐ test normal case :
# Normal expected input ke liye test likho.
# example :
def multiply(a, b):
    return a * b

assert multiply(5, 4) == 20


# 5.👉⭐ test edge case :
# Edge case boundary/special input hota hai.
# example :
def average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

assert average([]) == 0


# 6.👉⭐ test negative case :
# Invalid/wrong input behavior test karo.
# example :
def is_adult(age):
    return age >= 18

assert is_adult(17) == False


# 7.👉⭐ testing exceptions :
# Exception expected ho to try/except se test kar sakte hain.
# example :
def positive(number):
    if number <= 0:
        raise ValueError("positive required")
    return number

try:
    positive(-1)
except ValueError:
    print("Exception test passed")


# 8.👉⭐ unittest idea :
# unittest Python ka built-in testing framework hai.
# example commented :
# import unittest
# class TestAdd(unittest.TestCase):
#     def test_add(self):
#         self.assertEqual(add(2, 3), 5)


# 9.👉⭐ pytest idea :
# pytest popular testing framework hai.
# example commented :
# def test_add():
#     assert add(2, 3) == 5


# 10.👉⭐ print debugging :
# Print statements se variable values check kar sakte hain.
# example :
def debug_total(numbers):
    total = 0
    for number in numbers:
        print("adding", number)
        total = total + number
    return total

print(debug_total([1, 2, 3]))


# 11.👉⭐ breakpoint debugging :
# breakpoint() debugger open kar sakta hai.
# example commented :
# def debug_func(x):
#     breakpoint()
#     return x * 2


# 12.👉⭐ pdb idea :
# pdb Python debugger hai.
# example commented :
# import pdb
# pdb.set_trace()


# 13.👉⭐ inspect function output :
# Function return value ko variable me store karke check karo.
# example :
result = add(10, 20)
print(result)


# 14.👉⭐ testing pure function :
# Pure function same input par same output deta hai, testing easy hoti hai.
# example :
def pure_add(a, b):
    return a + b

assert pure_add(1, 2) == 3


# 15.👉⭐ testing function with side effect :
# Print/file/global change wale functions ko test karna harder hota hai.
# Calculation ko separate function me rakho.
# example :
def create_message(name):
    return "Hello " + name

assert create_message("Alice") == "Hello Alice"


# 16.👉⭐ debugging recursion :
# Recursion debug karne ke liye depth print useful hota hai.
# example :
def countdown(number, depth=0):
    print("  " * depth + str(number))
    if number == 0:
        return
    countdown(number - 1, depth + 1)

countdown(3)


# 17.👉⭐ debugging scope :
# locals() se local variables inspect kar sakte hain.
# example :
def show_locals(a, b):
    total = a + b
    print(locals())
    return total

show_locals(1, 2)


# 18.👉⭐ testing default arguments :
# Default aur custom dono calls test karo.
# example :
def greet(name, message="Hello"):
    return message + " " + name

assert greet("Alice") == "Hello Alice"
assert greet("Bob", "Hi") == "Hi Bob"


# 19.👉⭐ testing *args and **kwargs :
# Variable arguments ke multiple cases test karo.
# example :
def total(*numbers):
    return sum(numbers)

assert total(1, 2, 3) == 6
assert total() == 0


# 20.👉⭐ common mistake: no edge case test :
# Sirf normal cases test karne se bugs bach sakte hain.
# Empty, zero, None, invalid values test karo.
# example :
assert average([]) == 0


# 21.👉⭐ common mistake: testing print instead of return :
# Return value test karna print output test se easy hota hai.
# example :
assert create_message("Bob") == "Hello Bob"


# 22.👉⭐ common mistake: relying on globals :
# Global state tests ko unpredictable bana sakta hai.
# example :
def add_bonus(salary, bonus):
    return salary + bonus

assert add_bonus(100, 10) == 110


# 23.👉⭐ testing best practice :
# Small focused functions banao, expected output likho, edge cases test karo,
# aur errors/invalid input bhi test karo.
# example :
def safe_divide(a, b):
    if b == 0:
        return None
    return a / b

assert safe_divide(10, 2) == 5
assert safe_divide(10, 0) is None


# 🔥 important notes :
# 1. Testing expected behavior verify karta hai.
# 2. Debugging bug ka reason find karta hai.
# 3. assert quick tests ke liye useful hai.
# 4. Edge cases test karna zaroori hai.
# 5. Exception behavior test karo.
# 6. Pure functions test karna easy hota hai.
# 7. Print debugging simple but limited hai.
# 8. breakpoint/pdb deeper debugging ke liye useful hain.
# 9. Side effects testing difficult bana sakte hain.
# 10. Function ko input-output based rakho.
# 11. Default, args, kwargs cases test karo.
# 12. Global state avoid karo.


# 👉 all topic names only :
# testing
# manual testing
# assert statement
# test normal case
# test edge case
# test negative case
# testing exceptions
# unittest idea
# pytest idea
# print debugging
# breakpoint debugging
# pdb idea
# inspect function output
# testing pure function
# testing function with side effect
# debugging recursion
# debugging scope
# testing default arguments
# testing *args and **kwargs
# common mistake: no edge case test
# common mistake: testing print instead of return
# common mistake: relying on globals
# testing best practice
'''
