'''this is the python revision course
it it the simple revision course'''
print("hello world")
print('python revision')
name="ashutosh"
age=21
height=5.8
print(name,age,height)
print("name is: ",name)#print the name
print("age is: ",age)#print the age
print("heighet is: ",height)#print the height
'''
neumeric type
boolian(true,false)
None type
int
float
complex'''
#neumeric type data
a=10
b=20.4
c=3+4j
print(a,b,c)
print(type(a))
print(type(b))
print(type(c))
#boolian data typy
is_rainning=True
is_sunny=False
print(is_rainning,is_sunny)
#nonetype
result=None
print(result)
#sequence type
"""
1-strint
2-list
3-tupple
"""
#string
text="my name is ashutosh dash"
print(text)
print(type(text))
#list(mutable-changebla)
my_list=['data1','data2','data3']
print(my_list)
print(type(my_list))
#tupple(unmutable-notchangebla)
my_tupple=('data4','data5','data6')
print(my_tupple)
print(type(my_tupple))
#set-type(data will be modifible)
unique_number={1,2,3,4,4,5,6,5,4,7,}
print(unique_number)
print(type(unique_number))
#frozen-set(data will be not modifiable)
immutable_set=frozenset([1,2,3,4,5,5,4,3,6,7])
print(immutable_set)
print(type(immutable_set))
#dictionary
person={
    'name':'ashutosh','age':21,'height':5.6
}
print(person)
print(type(person))
#string slicing 
text="ashutosh"
print(text[0:3])#text[start:end]
#the starting index is included but the end is not included
text1 = "Artificial Intelligence"
print(text1[0:5])   # 'Artif'  -> positions 0 to 4
print(text1[:5])    # same as above: an empty start means "from the beginning"
print(text1[3:7])   # 'ific'   -> positions 3 to 6
print(text1[11:])   # 'Intelligence' -> from position 11 to the end
print(text1[:])     # the whole string (a common way to make a copy)

# slicing with the step
#text[start: end: step]
# step = how many positions to jump each time
text5 = "Python"
print(text5[0::2])   # every 2nd character -> 'Pto'
print(text5[0::1])   # step 1 = every character -> 'Python'
# Only the LAST expression in a cell is displayed, so Jupyter shows just "Python" below.
# The other strings are created and immediately thrown away.
"I love python"
"I"
"love"
"Python"
# text[0:5]
# # Reversing a string
# A step of -1 walks backwards from the end, which reverses the string
print(text5[::-1]) #[start:end:step]


### STRINGS ARE IMMUTABLE
text = "python"
print(text[0])   # reading a character is fine -> 'p'
text = "j" + text[1:]   # build a NEW string: 'j' + 'ython' = 'jython', then point `text` at it
# text[0] = 'j'          # this would fail: TypeError, strings cannot be modified in place
print(text[0])
print(text)

#string methods
'''strip()'''
name=" ashutosh " 
print(name)#tne name was comes with the space
print(name.strip())
print(name.upper()) # converts to upper case
country = "INDIA"
print(country.lower()) # converts into lowercase
# replace()
line = "I like Java"
print(line)
line = line.replace("Java", "Python")   # replace(old, new) returns a new string; we store it back in `line`
print(line)
#bool
# true or false
training = True    # e.g. a flag saying the model is currently training
result = False

x = 10 # assignment
print(x>5)     # True
print(x>20)    # False
print(x == 10) # comparison -> True
