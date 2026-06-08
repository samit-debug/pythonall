'''# 👉 functions in modules and imports in python :
# In this topic we will learn functions in modules/imports deeply, same notes structure as function call topic.
# Module ek Python file hoti hai jisme functions, variables, classes ho sakte hain.
# Ek file ke function ko dusri file me import karke use kar sakte hain.
# Imports code reuse, organization, and separation ke liye important hain.
#
# 👉 syntax of importing function :
# import module_name
# module_name.function_name()
#
# from module_name import function_name
# function_name()
#
# 👉 example of import idea by code :
# from math import sqrt
# print(sqrt(25))
#
# 👉 type/use of modules and imports :
# Is topic me module, import, from import, alias, import all, __name__ == "__main__",
# package, __init__.py, relative import, sys.path, circular import, reload,
# built-in modules, and common mistakes cover honge.


# 1.👉⭐ module :
# Python file module hoti hai.
# example :
# my_module.py file me functions define kar sakte hain.


# 2.👉⭐ import module :
# import module_name se poora module import hota hai.
# example :
import math
print(math.sqrt(25))


# 3.👉⭐ from import function :
# Module se specific function import kar sakte hain.
# example :
from math import factorial
print(factorial(5))


# 4.👉⭐ import with alias :
# as se module/function ka alias bana sakte hain.
# example :
import math as m
print(m.pow(2, 3))


# 5.👉⭐ function import with alias :
# Imported function ko alias de sakte hain.
# example :
from math import sqrt as square_root
print(square_root(36))


# 6.👉⭐ import all warning :
# from module import * sab public names import karta hai.
# Ye namespace confusion create kar sakta hai.
# example commented :
# from math import *


# 7.👉⭐ __name__ variable :
# __name__ current module ka name batata hai.
# Direct run hone par "__main__" hota hai.
# example :
print(__name__)


# 8.👉⭐ if __name__ == "__main__" :
# Is block ka code sirf direct run par execute hota hai, import par nahi.
# example :
def main():
    print("Main function")

if __name__ == "__main__":
    main()


# 9.👉⭐ keeping test code under main :
# File ke test/demo calls ko main guard me rakhna good practice hai.
# example upar main guard me dikhaya gaya.


# 10.👉⭐ package :
# Package folder hota hai jisme modules hote hain.
# Old Python me __init__.py package indicate karta tha.
# example :
# package_name/module_name.py


# 11.👉⭐ import from package :
# Package ke module se function import kar sakte hain.
# example commented :
# from package_name.module_name import function_name


# 12.👉⭐ relative import :
# Package ke andar relative import dot se hota hai.
# example commented :
# from .module_name import function_name


# 13.👉⭐ sys.path :
# Python modules search karne ke liye sys.path paths use karta hai.
# example :
import sys
print(isinstance(sys.path, list))


# 14.👉⭐ module cache :
# Imported modules sys.modules me cache hote hain.
# example :
print("math" in sys.modules)


# 15.👉⭐ reload module :
# importlib.reload module ko reload kar sakta hai.
# example :
import importlib
importlib.reload(math)


# 16.👉⭐ circular import :
# Circular import tab hota hai jab file A file B ko import kare aur B file A ko import kare.
# Ye errors/confusion create kar sakta hai.
# solution: common code third module me rakho ya import ko function ke andar shift karo.


# 17.👉⭐ local import :
# Function ke andar import karna local import hota hai.
# Kabhi circular import avoid karne ya optional dependency ke liye use hota hai.
# example :
def get_random_number():
    import random
    return random.randint(1, 3)

print(get_random_number())


# 18.👉⭐ built-in modules :
# Python ke built-in/standard modules ready-made functions dete hain.
# example :
import datetime
print(datetime.date.today())


# 19.👉⭐ common mistake: file name shadowing module :
# Apni file ka naam math.py, random.py, datetime.py rakhne se standard module shadow ho sakta hai.
# Avoid karo.


# 20.👉⭐ common mistake: importing function call :
# Import statement function call nahi karta, sirf name import karta hai.
# example :
from math import ceil
print(ceil(2.3))


# 21.👉⭐ common mistake: code runs on import :
# Top-level code import ke time run hota hai.
# Demo/test code main guard me rakho.


# 22.👉⭐ imports best practice :
# Imports file ke top par rakho, clear names use karo, star import avoid karo,
# and main guard use karo.


# 🔥 important notes :
# 1. Module Python file hoti hai.
# 2. import module poora module import karta hai.
# 3. from module import function specific function import karta hai.
# 4. as alias banata hai.
# 5. Star import avoid karna better hai.
# 6. __name__ direct run par "__main__" hota hai.
# 7. if __name__ == "__main__" demo/test code protect karta hai.
# 8. Packages modules ko folders me organize karte hain.
# 9. sys.path module search paths dikhata hai.
# 10. Circular imports avoid karo.
# 11. File name standard module ke naam par mat rakho.
# 12. Imports reusable code ke liye important hain.


# 👉 all topic names only :
# module
# import module
# from import function
# import with alias
# function import with alias
# import all warning
# __name__ variable
# if __name__ == "__main__"
# keeping test code under main
# package
# import from package
# relative import
# sys.path
# module cache
# reload module
# circular import
# local import
# built-in modules
# common mistake: file name shadowing module
# common mistake: importing function call
# common mistake: code runs on import
# imports best practice
'''
