import copy
data=[
    [2,3,4],
    [6,7,8]
]
data_copy=copy.deepcopy(data)
print(data_copy)
data_copy[0].append(5)
print(data_copy)
print(data)