#list comprehension
data=[1,2,3,4,5]
res=[]
for x in data:
    res.append(x*2)
print(res)


#separate even and odd number from the list
data=[1,2,3,4,5,6,7,8,9,10]
even_numbers=[]
odd_numbers=[]
for n in data:
    even=n%2
    if even==0:
        even_numbers.append(n)
    else:
        odd_numbers.append(n)
print(f"the even numbers are {even_numbers}")
print(f"the odd numbers are {odd_numbers}")



#error handling
#try except
numb = int("hello")   # "hello" is not a number -> ValueError
try:
    numb = int("hello")     # Python attempts this line...
except :          # ...and if it raises a ValueError, jumps here instead of crashing
    print("This is not a valid number")



numbers_vaues=[10,20,30,40,"hello","ashu",60]
clean_value=[]
for i in numbers_vaues:
    try:
         clean_value.append(float(i))
    except ValueError:
        print(f"these are not a valid values: {i}")
print(clean_value)