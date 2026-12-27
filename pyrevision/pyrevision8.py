#  Importing modules
# A module is a Python file full of ready-made code. A library or package is a collection of modules (NumPy, Pandas and PyTorch are packages). import loads that code so you can use it instead of writing everything yourself.

# import math — load the whole module; use it as math.sqrt(...).
# from math import sqrt, pi — load only specific names; use them directly as sqrt(...).
# import numpy as np — load a module under a short alias. np for NumPy, pd for Pandas and plt for Matplotlib are universal conventions.
import math   # Python's built-in maths module (comes with Python, nothing to install)
res = math.sqrt(25)   # module_name.function_name -> square root of 25 = 5.0
print(res)
from math import sqrt, pi   # import just these two names
print(sqrt(81))             # no "math." prefix needed now
print(pi)   # pi is a constant (a value), not a function


import numpy as np   # NumPy: the core library for fast numerical arrays. "np" is the standard alias.
data = np.array([1, 2, 3, 4])   # turn a Python list into a NumPy array (covered in depth in module 3)
print(data)


# Functions
# A function is a named, reusable block of code that performs one specific task. You define it once with def and call it as many times as you like by writing its name followed by ().

# def function_name(parameters):
#     # body
#     return result
# Parameters are the input names in the definition; arguments are the actual values you pass when calling it.
# return sends a value back to the caller. Without return, a function returns None.
# In AI code everything is organised into functions: clean_text(), load_data(), train_one_epoch(), evaluate().
# Function is a reusable block of code that performs a specific taskdef greet():
def greet():              # def + name + () + colon defines a function. Nothing runs yet.
    print("Hello")        # the body is indented
greet()   # calling the function runs its body

    
# A small text-cleaning function - the kind of preprocessing step used before NLP
def clean_text(text):                 # `text` is a parameter: a placeholder for the value passed in
    text = text.lower()               # make everything lowercase
    text = text.strip()               # remove spaces at both ends
    text = text.replace(".", "")      # remove full stops
    return text                       # send the cleaned text back to whoever called the function

text = "   Hello AI.    "
print(clean_text(text))   # the returned value is the last expression, so Jupyter displays it: 'hello ai'



def greet(name):
    print(f"hello good morning{name}wellcome back")
name=str(input("enter your name: "))
print(greet(name))


def calculator(a,b):
    def add(a,b):
        addition=a+b
        print(f"the addtion of the given number was{addition}")
    def sub(a,b):
        substraction=a-b
        print(f"the sub staction between the two given number was{substraction}")
    def mul(a,b):
        multiplication=a*b
        print(f"the multiplication between the given number is {multiplication}")
    def div(a,b):
        if b!=0:
           division=a/b
           print(f"the division between the two gen number is {division}")
        else:
            print("zero is not devisible")

    print("\n enter the opperation you should want")
    print("press 1 for make addition")
    print("press 2 for make the substaction")
    print("press 3 for make the multiplication")
    print("press 4 for make the division")
    choise=int(input("enter your choise accordingly (1-4)"))
    if choise==1:
       add(a,b)
    elif choise==2:
        sub(a,b)
    elif choise==3:
        mul(a,b)
    elif choise==4:
        div(a,b)
    else:
        print("invalid choise ")
a=int(input("enter the 1st number"))
b=int(input("enter the 2nd number"))
calculator(a,b)


# Return multiple values
def get_stats(numbers):
    min_value = min(numbers)    # built-in min(): smallest item
    max_value = max(numbers)    # built-in max(): largest item

    return min_value, max_value  # returns the tuple (min_value, max_value)

minimum, maximum = get_stats([10, 20, 30, 40, 50])   # tuple unpacking: first value -> minimum, second -> maximum
print(minimum)
print(maximum)

# *args and **kwargs
# *args collects any number of positional arguments into a tuple. Use it when you don't know how many values will be passed.
# **kwargs collects any number of keyword arguments (name=value) into a dictionary. You'll see it constantly in AI libraries for passing optional settings through to other functions.
# The names args and kwargs are only a convention — the * and ** are what matter.

# *args - use when you don't know how many positional arguments you will receive
def add_all(*numbers):        # all the values passed in are packed into the tuple `numbers`
    return sum(numbers)       # built-in sum() adds up every item

print(add_all(1, 2, 3, 4, 5, 6, 10, 20, 100))

#**kwargs - collects the keyward arguments
def show_config(**config):
    print(config)
show_config(
    learning_rate=0.001,
    epoch=10,
    batch_size=32
)
    