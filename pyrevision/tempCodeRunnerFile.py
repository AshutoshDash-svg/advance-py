# 2. another way of shallow copy
data = [1, 2, 3]
data_copy = data[:]       # a full slice also builds a new list
print(data_copy)
data_copy.append(4)
print(data_copy)
print(data)