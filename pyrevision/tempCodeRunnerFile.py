# For a flat list of numbers this behaves like a real, independent copy. The catch appears with nested data — see the last example in this section.
data = [1, 2, 3]
data_copy = data.copy()   # 1. .copy() creates a new list object
print(data_copy)
data_copy.append(4)       # changing the copy...
print(data_copy)
print(data)               # ...does not affect the original