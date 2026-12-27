# Memory: variables are references
# In Python a variable doesn't contain a value — it is a name that points to an object stored somewhere in memory. Writing b = a does not copy anything: it makes a second name for the same object. If that object is changed through either name, both names see the change.

# id(obj) returns a number that identifies an object in memory (in CPython it's the memory address). Two variables with the same id point to the same object.
# both data and data_copy pointing to the same object, data_copy is not any independent object
data = [1, 2, 3, 4, 5]
data_copy = data          # NOT a copy: just a second name for the same list
print("This is Data: ", data)
print("This is Data COpy: ", data_copy)

data_copy.append(6)       # change the list through one name...
print(data_copy)
print(data)               # ...and the "original" changed too, because it is the same list
print(id(data))        # both ids are identical -> one object, two names
print(id(data_copy))

# Mutable vs immutable
# Mutable objects can be changed in place after they are created: list, dict, set (and NumPy arrays and PyTorch tensors).
# Immutable objects can never be changed: int, float, str, tuple, bool. "Changing" one actually creates a new object and moves the variable name to point at it.
# Mutability - objects that can be changed after they created are called mutable
# example -list, dict, set
numb = [1, 2, 3]
numb.append(4)     # the SAME list object is modified in place - its id doesn't change
print(numb)

# immutable - int, float,str, tuple, bool
x = 10
print(id(x))   # id of the object 10
x = 20         # 10 is not modified; x now points to a different object, 20
print(id(x))   # so the id is different



# Shallow copy
# A shallow copy creates a new outer container, but the items inside it are still the same objects as in the original. There are three common ways to make one: data.copy(), slicing data[:] and list(data).

# For a flat list of numbers this behaves like a real, independent copy. The catch appears with nested data — see the last example in this section.
data = [1, 2, 3]
data_copy = data.copy()   # 1. .copy() creates a new list object
print(data_copy)
data_copy.append(4)       # changing the copy...
print(data_copy)
print(data)               # ...does not affect the original


# 2. another way of shallow copy
data = [1, 2, 3]
data_copy = data[:]       # a full slice also builds a new list
print(data_copy)
data_copy.append(4)
print(data_copy)
print(data)


# 3. another way of shallow copy
data = [1, 2, 3]
data_copy = list(data)    # list() builds a new list from the items of the old one
print(data_copy)
data_copy.append(4)
print(data_copy)
print(data)