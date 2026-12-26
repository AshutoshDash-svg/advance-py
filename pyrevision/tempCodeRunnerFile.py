
age = "twenty five"
print(type(age))
age = int(age)     # ValueError: Python cannot turn words into a number
print(type(age))   # never reached, because the line above failed
