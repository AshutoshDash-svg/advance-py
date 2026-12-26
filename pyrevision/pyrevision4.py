#typecasting
# converting the data types is called as type casting
# int()
# float()
# str()
y = "100"          # a string that happens to contain digits
print(type(y))     # <class 'str'>
y = int(y)         # convert the text "100" into the number 100
print(type(y))     # <class 'int'>


y = "100"
print(y)
print(type(y))
y = float(y)       # str -> float gives 100.0
print(y)
print(type(y))

age = 28
print(type(age))
age = str(age)     # int -> str: 28 becomes the text "28"
print(age)
print(type(age))

z=10.9
print(z)
print(type(z))
z=int(z)
print(z)
print(type(z))

z = -10.1
print(type(z))
z = int(z)         # truncation goes towards zero: -10.1 -> -10 (not -11)
print(z)
print(type(z))


age = "twenty five"
print(type(age))
age = int(age)     # ValueError: Python cannot turn words into a number
print(type(age))   # never reached, because the line above failed
