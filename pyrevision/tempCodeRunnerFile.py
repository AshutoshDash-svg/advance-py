# 3. another way of shallow copy
data = [1, 2, 3]
data_copy = list(data)    # list() builds a new list from the items of the old one
print(data_copy)
data_copy.append(4)
print(data_copy)
print(data)