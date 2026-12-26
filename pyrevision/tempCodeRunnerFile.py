
# tuple is immutable
# ()
numbers = (10, 20, 30, 40, 50)   # round brackets create a tuple
print(numbers)
print(type(numbers))             # <class 'tuple'>
print(numbers[1])     # indexing works just like a list -> 20
print(numbers[0:3])   # slicing works too, and returns a new tuple -> (10, 20, 30)
numbers[2] = 300   # not allowed - tuples cannot be changed
print(numbers)