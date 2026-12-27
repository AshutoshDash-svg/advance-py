# immutable - int, float,str, tuple, bool
x = 10
print(id(x))   # id of the object 10
x = 20         # 10 is not modified; x now points to a different object, 20
print(id(x))   # so the id is different