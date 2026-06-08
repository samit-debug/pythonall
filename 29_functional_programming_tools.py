'''# 👉 functional programming tools in python :
# In this topic we will learn functional programming tools deeply, same notes structure as function call topic.
# Functional programming me functions ko values ki tarah use kiya jata hai.
# Python me map, filter, reduce, lambda, generator, itertools, functools, operator
# jaise tools functional style me help karte hain.
#
# 👉 syntax/example idea :
# map(function, iterable)
# filter(function, iterable)
# reduce(function, iterable)
#
# 👉 example by code :
numbers = [1, 2, 3]
print(list(map(lambda x: x * 2, numbers)))
#
# 👉 type/use of functional tools :
# Is topic me map, filter, reduce, zip, enumerate, any, all, sorted key,
# itertools, functools, operator, partial, lru_cache, reduce, accumulate,
# chain, count, cycle, repeat, and common mistakes cover honge.


# 1.👉⭐ map :
# map function ko iterable ke har item par apply karta hai.
# example :
print(list(map(lambda x: x * x, [1, 2, 3])))


# 2.👉⭐ filter :
# filter condition true wale items rakhta hai.
# example :
print(list(filter(lambda x: x % 2 == 0, [1, 2, 3, 4])))


# 3.👉⭐ reduce :
# reduce values ko single result me combine karta hai.
# example :
from functools import reduce
print(reduce(lambda a, b: a + b, [1, 2, 3]))


# 4.👉⭐ zip :
# zip multiple iterables ko pair karta hai.
# example :
print(list(zip(["A", "B"], [1, 2])))


# 5.👉⭐ enumerate :
# enumerate index aur value deta hai.
# example :
for index, value in enumerate(["A", "B"], start=1):
    print(index, value)


# 6.👉⭐ any :
# any kisi bhi True condition par True deta hai.
# example :
print(any(x > 3 for x in [1, 2, 4]))


# 7.👉⭐ all :
# all sab True hone par True deta hai.
# example :
print(all(x > 0 for x in [1, 2, 3]))


# 8.👉⭐ sorted key :
# sorted key function accept karta hai.
# example :
print(sorted(["aaa", "b", "cc"], key=len))


# 9.👉⭐ itertools.chain :
# chain multiple iterables ko combine karta hai.
# example :
from itertools import chain
print(list(chain([1, 2], [3, 4])))


# 10.👉⭐ itertools.count :
# count infinite numbers generate karta hai.
# example :
from itertools import count
counter = count(1)
print(next(counter))
print(next(counter))


# 11.👉⭐ itertools.cycle :
# cycle iterable ko repeat karta hai.
# example :
from itertools import cycle
colors = cycle(["red", "green"])
print(next(colors))
print(next(colors))
print(next(colors))


# 12.👉⭐ itertools.repeat :
# repeat same value repeat karta hai.
# example :
from itertools import repeat
print(list(repeat("A", 3)))


# 13.👉⭐ itertools.islice :
# islice iterator ka slice leta hai.
# example :
from itertools import islice
print(list(islice(count(1), 5)))


# 14.👉⭐ itertools.accumulate :
# accumulate running totals/results deta hai.
# example :
from itertools import accumulate
print(list(accumulate([1, 2, 3, 4])))


# 15.👉⭐ itertools.product :
# product cartesian product banata hai.
# example :
from itertools import product
print(list(product([1, 2], ["A", "B"])))


# 16.👉⭐ itertools.permutations :
# permutations all orders generate karta hai.
# example :
from itertools import permutations
print(list(permutations([1, 2, 3], 2)))


# 17.👉⭐ itertools.combinations :
# combinations order ignore karke selections generate karta hai.
# example :
from itertools import combinations
print(list(combinations([1, 2, 3], 2)))


# 18.👉⭐ functools.partial :
# partial fixed arguments ke sath new function banata hai.
# example :
from functools import partial
def power(base, exponent):
    return base ** exponent
square = partial(power, exponent=2)
print(square(5))


# 19.👉⭐ functools.lru_cache :
# lru_cache function results cache karta hai.
# example :
from functools import lru_cache
@lru_cache(maxsize=None)
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)
print(fib(10))


# 20.👉⭐ operator.add :
# operator module common operations as functions provide karta hai.
# example :
from operator import add
print(add(10, 20))


# 21.👉⭐ operator.itemgetter :
# itemgetter sorted key ke liye useful hai.
# example :
from operator import itemgetter
students = [("Alice", 20), ("Bob", 18)]
print(sorted(students, key=itemgetter(1)))


# 22.👉⭐ operator.attrgetter :
# attrgetter object attribute ke basis par key banata hai.
# example :
from operator import attrgetter
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
students = [Student("Alice", 20), Student("Bob", 18)]
print([s.name for s in sorted(students, key=attrgetter("age"))])


# 23.👉⭐ generator expression :
# Functional style me generator expression memory efficient hota hai.
# example :
print(sum(x * x for x in range(5)))


# 24.👉⭐ list comprehension alternative :
# Many cases me list comprehension map/filter se more readable hota hai.
# example :
print([x * 2 for x in [1, 2, 3]])


# 25.👉⭐ common mistake: consuming iterator once :
# map/filter/itertools iterators once consume hote hain.
# example :
mapped = map(lambda x: x * 2, [1, 2])
print(list(mapped))
print(list(mapped))


# 26.👉⭐ functional tools best practice :
# Functional tools simple transformation/filtering ke liye use karo.
# Agar logic complex hai to normal def/loop readable ho sakta hai.


# 🔥 important notes :
# 1. Functional tools functions ko values ki tarah use karte hain.
# 2. map transform karta hai.
# 3. filter condition ke basis par filter karta hai.
# 4. reduce combine karke single value banata hai.
# 5. itertools lazy iterator tools provide karta hai.
# 6. functools partial, lru_cache, reduce provide karta hai.
# 7. operator common operations ko function form me deta hai.
# 8. Iterators often once consume hote hain.
# 9. Comprehensions kai cases me readable hoti hain.
# 10. Complex logic ke liye normal function better ho sakta hai.


# 👉 all topic names only :
# map
# filter
# reduce
# zip
# enumerate
# any
# all
# sorted key
# itertools.chain
# itertools.count
# itertools.cycle
# itertools.repeat
# itertools.islice
# itertools.accumulate
# itertools.product
# itertools.permutations
# itertools.combinations
# functools.partial
# functools.lru_cache
# operator.add
# operator.itemgetter
# operator.attrgetter
# generator expression
# list comprehension alternative
# common mistake: consuming iterator once
# functional tools best practice
'''
