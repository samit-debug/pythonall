'''# 👉 recursion in python functions :
# In this topic we will learn recursion deeply, same notes structure as function call topic.
# Recursion ka matlab hota hai function ka apne aap ko call karna.
# Recursive function problem ko chhote-chhote same type ke problems me todta hai.
# Har recursive function me base case hona bahut zaroori hota hai.
# Base case recursion ko stop karta hai.
# Recursive case function ko smaller input ke sath dobara call karta hai.
#
# 👉 syntax of recursive function :
# def function_name(parameters):
#     if base_condition:
#         return base_result
#     return function_name(smaller_problem)
#
# 👉 example of recursion by code :
def factorial(number):
    if number == 0:
        return 1
    return number * factorial(number - 1)

print(factorial(5))                         # this will print 120
#
# 👉 type/use of recursion :
# Recursion ko alag-alag situations me use kiya ja sakta hai:
# factorial, countdown, sum of numbers, fibonacci, list processing, string reverse,
# palindrome check, gcd, power, binary search, nested list, tree traversal,
# divide and conquer, backtracking, memoization, recursive helper function,
# recursive generator, class/tree recursion, aur common mistakes jaise missing base case,
# missing return, infinite recursion, RecursionError, mutable default mistakes.


# 1.👉⭐ recursion :
# Recursion tab hoti hai jab function apne aap ko call karta hai.
# Iska use tab hota hai jab problem same type ke smaller sub-problems me break ho sakti hai.
# example :
def say_hello(count):
    if count == 0:
        return
    print("Hello")
    say_hello(count - 1)

say_hello(3)


# 2.👉⭐ recursive function :
# Recursive function wo function hai jo apne body ke andar khud ko call karta hai.
# example :
def countdown(number):
    if number == 0:
        print("Done")
        return
    print(number)
    countdown(number - 1)

countdown(5)


# 3.👉⭐ base case :
# Base case recursion ko stop karta hai.
# Base case ke bina recursion infinite ho sakti hai.
# example :
def stop_at_zero(number):
    if number == 0:                         # base case
        return "Stop"
    return stop_at_zero(number - 1)

print(stop_at_zero(3))


# 4.👉⭐ recursive case :
# Recursive case me function smaller input ke sath khud ko call karta hai.
# example :
def print_numbers(number):
    if number == 0:
        return
    print(number)
    print_numbers(number - 1)               # recursive case

print_numbers(3)


# 5.👉⭐ base case and recursive case together :
# Proper recursive function me base case aur recursive case dono hote hain.
# example :
def sum_n(number):
    if number == 0:
        return 0                            # base case
    return number + sum_n(number - 1)       # recursive case

print(sum_n(5))


# 6.👉⭐ call stack :
# Har function call stack me store hoti hai.
# Recursive function me multiple calls stack me wait karti hain.
# Base case milne ke baad calls reverse order me return hoti hain.
# example :
def stack_example(number):
    if number == 0:
        print("Base case")
        return
    print("Before call:", number)
    stack_example(number - 1)
    print("After call:", number)

stack_example(3)


# 7.👉⭐ recursion flow :
# Recursive flow do parts me hota hai:
# 1. function calls smaller input tak jati hain
# 2. base case ke baad return values wapas aati hain
# example :
def flow(number):
    if number == 0:
        return 0
    result = flow(number - 1)
    return result + number

print(flow(4))


# 8.👉⭐ factorial using recursion :
# Factorial n! = n * (n-1) * (n-2) ... * 1 hota hai.
# 0! = 1 hota hai.
# example :
def factorial(number):
    if number == 0:
        return 1
    return number * factorial(number - 1)

print(factorial(5))


# 9.👉⭐ countdown using recursion :
# Recursion se countdown print kar sakte hain.
# example :
def countdown(number):
    if number < 1:
        return
    print(number)
    countdown(number - 1)

countdown(5)


# 10.👉⭐ count up using recursion :
# Recursive call pehle karke print baad me karenge to counting ascending order me aa sakti hai.
# example :
def count_up(number):
    if number == 0:
        return
    count_up(number - 1)
    print(number)

count_up(5)


# 11.👉⭐ sum of first n numbers :
# Sum n = n + sum(n-1)
# example :
def sum_first_n(number):
    if number == 0:
        return 0
    return number + sum_first_n(number - 1)

print(sum_first_n(10))


# 12.👉⭐ product of first n numbers :
# Product n = n * product(n-1)
# example :
def product_first_n(number):
    if number == 1:
        return 1
    return number * product_first_n(number - 1)

print(product_first_n(5))


# 13.👉⭐ fibonacci using recursion :
# Fibonacci series: 0, 1, 1, 2, 3, 5, 8...
# fib(n) = fib(n-1) + fib(n-2)
# example :
def fibonacci(number):
    if number == 0:
        return 0
    if number == 1:
        return 1
    return fibonacci(number - 1) + fibonacci(number - 2)

print(fibonacci(6))


# 14.👉⭐ fibonacci recursion problem :
# Simple fibonacci recursion same values ko baar-baar calculate karta hai.
# Isliye large input par slow ho sakta hai.
# example :
def fibonacci_slow(number):
    if number <= 1:
        return number
    return fibonacci_slow(number - 1) + fibonacci_slow(number - 2)

print(fibonacci_slow(5))


# 15.👉⭐ fibonacci with memoization :
# Memoization repeated calculation ko cache me store karta hai.
# Isse recursive solution faster ho sakta hai.
# example :
def fibonacci_memo(number, memo=None):
    if memo is None:
        memo = {}
    if number in memo:
        return memo[number]
    if number <= 1:
        return number
    memo[number] = fibonacci_memo(number - 1, memo) + fibonacci_memo(number - 2, memo)
    return memo[number]

print(fibonacci_memo(10))


# 16.👉⭐ recursion with lru_cache :
# functools.lru_cache recursive function ke results automatically cache kar sakta hai.
# example :
from functools import lru_cache

@lru_cache(maxsize=None)
def fibonacci_cached(number):
    if number <= 1:
        return number
    return fibonacci_cached(number - 1) + fibonacci_cached(number - 2)

print(fibonacci_cached(10))


# 17.👉⭐ recursion with list sum :
# List ke first item ko rest of list ke recursive sum ke sath add kar sakte hain.
# example :
def list_sum(items):
    if len(items) == 0:
        return 0
    return items[0] + list_sum(items[1:])

print(list_sum([10, 20, 30]))


# 18.👉⭐ recursion with list length :
# List length recursively calculate kar sakte hain.
# example :
def list_length(items):
    if items == []:
        return 0
    return 1 + list_length(items[1:])

print(list_length(["a", "b", "c"]))


# 19.👉⭐ recursion with maximum in list :
# List ka maximum recursive comparison se find kar sakte hain.
# example :
def max_in_list(items):
    if len(items) == 1:
        return items[0]
    rest_max = max_in_list(items[1:])
    return items[0] if items[0] > rest_max else rest_max

print(max_in_list([10, 5, 30, 20]))


# 20.👉⭐ recursion with string reverse :
# String reverse: last part reverse karke first character end me add karna.
# example :
def reverse_string(text):
    if text == "":
        return ""
    return reverse_string(text[1:]) + text[0]

print(reverse_string("Python"))


# 21.👉⭐ palindrome using recursion :
# Palindrome string same forward and backward hoti hai.
# example :
def is_palindrome(text):
    if len(text) <= 1:
        return True
    if text[0] != text[-1]:
        return False
    return is_palindrome(text[1:-1])

print(is_palindrome("madam"))
print(is_palindrome("python"))


# 22.👉⭐ power using recursion :
# power(base, exponent) = base * power(base, exponent-1)
# example :
def power(base, exponent):
    if exponent == 0:
        return 1
    return base * power(base, exponent - 1)

print(power(2, 5))


# 23.👉⭐ gcd using recursion :
# GCD Euclidean algorithm se recursively find kar sakte hain.
# gcd(a, b) = gcd(b, a % b)
# example :
def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)

print(gcd(48, 18))


# 24.👉⭐ binary search using recursion :
# Binary search sorted list me middle element compare karta hai.
# example :
def binary_search(items, target, low, high):
    if low > high:
        return -1
    middle = (low + high) // 2
    if items[middle] == target:
        return middle
    if target < items[middle]:
        return binary_search(items, target, low, middle - 1)
    return binary_search(items, target, middle + 1, high)

numbers = [10, 20, 30, 40, 50]
print(binary_search(numbers, 40, 0, len(numbers) - 1))


# 25.👉⭐ recursive helper function :
# Helper function recursion ke extra parameters hide karne ke liye use hota hai.
# example :
def search(items, target):
    def helper(low, high):
        if low > high:
            return -1
        middle = (low + high) // 2
        if items[middle] == target:
            return middle
        if target < items[middle]:
            return helper(low, middle - 1)
        return helper(middle + 1, high)

    return helper(0, len(items) - 1)

print(search([1, 2, 3, 4, 5], 4))


# 26.👉⭐ nested list recursion :
# Nested list me list ke andar list ho sakti hai.
# Recursion nested structure process karne me useful hoti hai.
# example :
def flatten(items):
    result = []
    for item in items:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result

print(flatten([1, [2, 3], [4, [5, 6]]]))


# 27.👉⭐ count items in nested list :
# Nested list me total non-list items count kar sakte hain.
# example :
def count_nested(items):
    count = 0
    for item in items:
        if isinstance(item, list):
            count = count + count_nested(item)
        else:
            count = count + 1
    return count

print(count_nested([1, [2, 3], [4, [5]]]))


# 28.👉⭐ tree recursion :
# Tree structure naturally recursive hota hai.
# Har node ke children bhi tree jaise hote hain.
# example :
tree = {
    "value": "A",
    "children": [
        {"value": "B", "children": []},
        {"value": "C", "children": []},
    ],
}

def print_tree(node):
    print(node["value"])
    for child in node["children"]:
        print_tree(child)

print_tree(tree)


# 29.👉⭐ class based tree recursion :
# Class objects ke tree ko recursion se traverse kar sakte hain.
# example :
class Node:
    def __init__(self, value):
        self.value = value
        self.children = []

def traverse(node):
    print(node.value)
    for child in node.children:
        traverse(child)

root = Node("root")
root.children.append(Node("child"))
traverse(root)


# 30.👉⭐ divide and conquer recursion :
# Divide and conquer me problem ko parts me divide karke solve karte hain.
# Recursion is pattern me common hoti hai.
# example :
def sum_divide(items):
    if len(items) == 0:
        return 0
    if len(items) == 1:
        return items[0]
    middle = len(items) // 2
    return sum_divide(items[:middle]) + sum_divide(items[middle:])

print(sum_divide([1, 2, 3, 4, 5]))


# 31.👉⭐ merge sort idea with recursion :
# Merge sort list ko divide karke sort karta hai.
# Ye divide and conquer recursion ka example hai.
# example :
def merge_sort(items):
    if len(items) <= 1:
        return items
    middle = len(items) // 2
    left = merge_sort(items[:middle])
    right = merge_sort(items[middle:])
    return sorted(left + right)

print(merge_sort([5, 2, 4, 1, 3]))


# 32.👉⭐ recursion with accumulator :
# Accumulator extra parameter hota hai jo intermediate result store karta hai.
# example :
def sum_with_accumulator(number, total=0):
    if number == 0:
        return total
    return sum_with_accumulator(number - 1, total + number)

print(sum_with_accumulator(5))


# 33.👉⭐ tail recursion :
# Tail recursion me recursive call function ka last operation hota hai.
# Python tail recursion optimization nahi karta.
# example :
def factorial_tail(number, result=1):
    if number == 0:
        return result
    return factorial_tail(number - 1, result * number)

print(factorial_tail(5))


# 34.👉⭐ python has no tail call optimization :
# Python tail-recursive calls ko automatically loop me convert nahi karta.
# Deep recursion par RecursionError aa sakta hai.
# example :
def tail_example(number):
    if number == 0:
        return 0
    return tail_example(number - 1)

print(tail_example(5))


# 35.👉⭐ recursion limit :
# Python recursion depth limit rakhta hai.
# sys.getrecursionlimit() se current limit dekh sakte hain.
# example :
import sys
print(sys.getrecursionlimit())


# 36.👉⭐ RecursionError :
# Agar recursion too deep ho jaye to RecursionError aa sakta hai.
# wrong example commented :
# def infinite(number):
#     return infinite(number + 1)
#
# infinite(1)                                # RecursionError


# 37.👉⭐ setrecursionlimit warning :
# sys.setrecursionlimit() se recursion limit change kar sakte hain.
# Lekin ise carefully use karna chahiye, kyunki too high limit crash risk badha sakti hai.
# example commented :
# import sys
# sys.setrecursionlimit(2000)


# 38.👉⭐ infinite recursion mistake :
# Base case missing ho to function infinite call karta rahega.
# wrong example commented :
# def wrong_recursion():
#     wrong_recursion()
#
# wrong_recursion()


# 39.👉⭐ wrong base case mistake :
# Base case condition wrong ho to recursion stop nahi hogi ya wrong result de sakti hai.
# wrong example commented :
# def countdown(number):
#     if number == 100:                      # wrong for countdown from 5
#         return
#     countdown(number - 1)


# 40.👉⭐ missing return in recursion mistake :
# Recursive function me recursive call ka result return karna zaroori hota hai.
# wrong example commented :
# def factorial_wrong(number):
#     if number == 0:
#         return 1
#     number * factorial_wrong(number - 1)   # missing return


# 41.👉⭐ correct return in recursion :
# Recursive result ko return karne par final answer caller tak wapas aata hai.
# example :
def factorial_correct(number):
    if number == 0:
        return 1
    return number * factorial_correct(number - 1)

print(factorial_correct(5))


# 42.👉⭐ print recursion vs return recursion :
# Print output show karta hai.
# Return value caller ko wapas bhejta hai.
# Recursive calculation me return important hota hai.
# example :
def print_count(number):
    if number == 0:
        return
    print(number)
    print_count(number - 1)

print_count(3)


# 43.👉⭐ recursion with negative input warning :
# Recursive function input validation kare to wrong input avoid hota hai.
# example :
def factorial_safe(number):
    if number < 0:
        return "Factorial not defined for negative number"
    if number == 0:
        return 1
    return number * factorial_safe(number - 1)

print(factorial_safe(-5))


# 44.👉⭐ recursion with multiple base cases :
# Recursive function me multiple base cases ho sakte hain.
# Fibonacci me 0 aur 1 dono base cases hain.
# example :
def fib(number):
    if number == 0:
        return 0
    if number == 1:
        return 1
    return fib(number - 1) + fib(number - 2)

print(fib(5))


# 45.👉⭐ recursion with multiple recursive calls :
# Fibonacci/tree traversal jaise problems me ek function multiple recursive calls kar sakta hai.
# example :
def branches(level):
    if level == 0:
        return 1
    return branches(level - 1) + branches(level - 1)

print(branches(3))


# 46.👉⭐ mutual recursion :
# Mutual recursion me two functions ek dusre ko call karte hain.
# example :
def is_even(number):
    if number == 0:
        return True
    return is_odd(number - 1)

def is_odd(number):
    if number == 0:
        return False
    return is_even(number - 1)

print(is_even(4))
print(is_odd(5))


# 47.👉⭐ recursion with default argument warning :
# Recursive function me mutable default argument avoid karna chahiye.
# example commented :
# def collect_wrong(number, result=[]):
#     if number == 0:
#         return result
#     result.append(number)
#     return collect_wrong(number - 1, result)


# 48.👉⭐ recursion with None default pattern :
# Mutable object ke liye None default pattern use karo.
# example :
def collect_numbers(number, result=None):
    if result is None:
        result = []
    if number == 0:
        return result
    result.append(number)
    return collect_numbers(number - 1, result)

print(collect_numbers(3))


# 49.👉⭐ recursive generator :
# Recursive generator yield ka use karke values one by one produce kar sakta hai.
# example :
def countdown_generator(number):
    if number == 0:
        return
    yield number
    yield from countdown_generator(number - 1)

for value in countdown_generator(3):
    print(value)


# 50.👉⭐ yield from in recursive generator :
# yield from inner generator ki values ko outer generator se yield karta hai.
# example :
def flatten_generator(items):
    for item in items:
        if isinstance(item, list):
            yield from flatten_generator(item)
        else:
            yield item

print(list(flatten_generator([1, [2, 3], [4, [5]]])))


# 51.👉⭐ recursion in instance method :
# Class ke instance method me recursion use ho sakti hai.
# example :
class Counter:
    def countdown(self, number):
        if number == 0:
            return
        print(number)
        self.countdown(number - 1)

counter = Counter()
counter.countdown(3)


# 52.👉⭐ recursion in class method :
# Class method me cls ke through recursive call kar sakte hain.
# example :
class MathHelper:
    @classmethod
    def factorial(cls, number):
        if number == 0:
            return 1
        return number * cls.factorial(number - 1)

print(MathHelper.factorial(5))


# 53.👉⭐ recursion in lambda :
# Lambda recursion possible hai, lekin readability ke liye def better hai.
# example :
factorial_lambda = lambda number: 1 if number == 0 else number * factorial_lambda(number - 1)
print(factorial_lambda(5))


# 54.👉⭐ recursion with type hints :
# Recursive function me type hints readability improve kar sakte hain.
# example :
def factorial_typed(number: int) -> int:
    if number == 0:
        return 1
    return number * factorial_typed(number - 1)

print(factorial_typed(5))


# 55.👉⭐ recursion with debug depth :
# Debugging ke liye depth parameter use karke call level show kar sakte hain.
# example :
def debug_countdown(number, depth=0):
    print("  " * depth + "call:", number)
    if number == 0:
        return
    debug_countdown(number - 1, depth + 1)

debug_countdown(3)


# 56.👉⭐ recursion vs loop :
# Recursion elegant ho sakti hai, lekin loops simple linear tasks me better ho sakte hain.
# example loop :
def sum_loop(number):
    total = 0
    for value in range(1, number + 1):
        total = total + value
    return total

print(sum_loop(5))


# 57.👉⭐ converting recursion to loop :
# Kabhi recursion ko loop me convert karna memory ke liye better hota hai.
# example :
def factorial_loop(number):
    result = 1
    while number > 0:
        result = result * number
        number = number - 1
    return result

print(factorial_loop(5))


# 58.👉⭐ when to use recursion :
# Jab data/problem naturally recursive ho, tab recursion useful hoti hai.
# Examples: tree, nested list, divide and conquer, backtracking.
# example :
def count_leaves(tree_node):
    if tree_node["children"] == []:
        return 1
    total = 0
    for child in tree_node["children"]:
        total = total + count_leaves(child)
    return total

print(count_leaves(tree))


# 59.👉⭐ when not to use recursion :
# Agar simple loop se kaam clearly ho raha hai aur recursion deep ho sakti hai,
# to loop better ho sakta hai.
# example :
def print_numbers_loop(limit):
    for number in range(limit):
        print(number)

print_numbers_loop(3)


# 60.👉⭐ backtracking intro :
# Backtracking recursion ka use choices try karne ke liye karta hai.
# Agar choice wrong ho to function backtrack karta hai.
# example :
def generate_binary(length, current=""):
    if len(current) == length:
        print(current)
        return
    generate_binary(length, current + "0")
    generate_binary(length, current + "1")

generate_binary(2)


# 61.👉⭐ permutations using recursion :
# Permutations me items ke all possible orders generate hote hain.
# example :
def permutations(items):
    if len(items) == 0:
        return [[]]
    result = []
    for index in range(len(items)):
        current = items[index]
        remaining = items[:index] + items[index + 1:]
        for perm in permutations(remaining):
            result.append([current] + perm)
    return result

print(permutations([1, 2, 3]))


# 62.👉⭐ combinations idea using recursion :
# Combination me choose ya skip ka recursive pattern use hota hai.
# example :
def combinations(items):
    if len(items) == 0:
        return [[]]
    first = items[0]
    rest = combinations(items[1:])
    with_first = [[first] + combo for combo in rest]
    return with_first + rest

print(combinations([1, 2]))


# 63.👉⭐ recursion and global variable warning :
# Recursive function me global variable use karna avoid karo.
# Better hai result return karo ya parameter use karo.
# example :
def count_down_list(number, result=None):
    if result is None:
        result = []
    if number == 0:
        return result
    result.append(number)
    return count_down_list(number - 1, result)

print(count_down_list(3))


# 64.👉⭐ recursion performance :
# Recursion me function call overhead hota hai.
# Deep recursion memory aur speed par effect kar sakti hai.
# Memoization, loop, ya iterative approach kabhi better ho sakti hai.
# example :
def simple_sum(number):
    if number == 0:
        return 0
    return number + simple_sum(number - 1)

print(simple_sum(5))


# 65.👉⭐ recursion best practice :
# Recursive function likhte time base case, smaller input, return value, and input validation check karo.
# example :
def safe_sum(number):
    if number < 0:
        return "Only non-negative numbers allowed"
    if number == 0:
        return 0
    return number + safe_sum(number - 1)

print(safe_sum(5))


# 🔥 important notes :
# 1. Recursion ka matlab function ka apne aap ko call karna hota hai.
# 2. Recursive function me base case hona zaroori hai.
# 3. Base case recursion ko stop karta hai.
# 4. Recursive case function ko smaller input ke sath call karta hai.
# 5. Missing base case infinite recursion aur RecursionError de sakta hai.
# 6. Recursive call ka result return karna zaroori hota hai.
# 7. Har recursive call ka apna local scope hota hai.
# 8. Recursive calls call stack me store hoti hain.
# 9. Base case ke baad return values reverse order me wapas aati hain.
# 10. Fibonacci jaisi recursion repeated calculations kar sakti hai.
# 11. Memoization repeated calculations ko fast bana sakta hai.
# 12. functools.lru_cache recursive functions ke liye useful hota hai.
# 13. Python tail call optimization nahi karta.
# 14. Deep recursion RecursionError de sakti hai.
# 15. sys.getrecursionlimit() recursion limit batata hai.
# 16. sys.setrecursionlimit() carefully use karna chahiye.
# 17. Tree, nested list, divide and conquer, backtracking me recursion useful hoti hai.
# 18. Simple linear tasks ke liye loop zyada readable ho sakta hai.
# 19. Mutable default arguments recursive functions me avoid karo.
# 20. Mutable defaults ke liye None pattern use karo.
# 21. Recursive generator me yield from useful hota hai.
# 22. Global variables recursion me avoid karna best practice hai.
# 23. Input validation recursive function ko safer banata hai.
# 24. Debugging ke liye depth parameter helpful ho sakta hai.
# 25. Complex recursive logic ko clear base case aur comments ke sath likho.


# 👉 all topic names only :
# recursion
# recursive function
# base case
# recursive case
# base case and recursive case together
# call stack
# recursion flow
# factorial using recursion
# countdown using recursion
# count up using recursion
# sum of first n numbers
# product of first n numbers
# fibonacci using recursion
# fibonacci recursion problem
# fibonacci with memoization
# recursion with lru_cache
# recursion with list sum
# recursion with list length
# recursion with maximum in list
# recursion with string reverse
# palindrome using recursion
# power using recursion
# gcd using recursion
# binary search using recursion
# recursive helper function
# nested list recursion
# count items in nested list
# tree recursion
# class based tree recursion
# divide and conquer recursion
# merge sort idea with recursion
# recursion with accumulator
# tail recursion
# python has no tail call optimization
# recursion limit
# RecursionError
# setrecursionlimit warning
# infinite recursion mistake
# wrong base case mistake
# missing return in recursion mistake
# correct return in recursion
# print recursion vs return recursion
# recursion with negative input warning
# recursion with multiple base cases
# recursion with multiple recursive calls
# mutual recursion
# recursion with default argument warning
# recursion with None default pattern
# recursive generator
# yield from in recursive generator
# recursion in instance method
# recursion in class method
# recursion in lambda
# recursion with type hints
# recursion with debug depth
# recursion vs loop
# converting recursion to loop
# when to use recursion
# when not to use recursion
# backtracking intro
# permutations using recursion
# combinations idea using recursion
# recursion and global variable warning
# recursion performance
# recursion best practice
'''
