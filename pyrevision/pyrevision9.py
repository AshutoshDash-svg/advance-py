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
