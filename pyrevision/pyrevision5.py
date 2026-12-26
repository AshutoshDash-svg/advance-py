#collections in python
#list
# Ordered mutable collection of the value
test = [18, 27, "apple", True]   # a list can mix types: int, int, str, bool
print(test)
print(test[0])    # first item  -> 18
print(test[3])    # fourth item -> True
# Lists you will meet in AI code:
temp = [30.1, 0.7, 20.4, 29.8]            # a list of measurements
predictions = [0.91, 0.88, 0.43, 0.27]    # model outputs (probabilities)
tokens = ["I", "Love", "Python"]          # a sentence split into tokens
print(temp)
print(type(temp))
print(predictions)
print(type(predictions))
print(tokens)
print(type(tokens))

print(tokens)
tokens[2] = "AI"    # lists are mutable: replace the item at index 2
print(tokens)

# .append()
tokens.append("ChatGPT")   # append() adds one item to the END of the list
print(tokens)



score = []          # an empty list - a common starting point before filling it in a loop
print(score)
score.append(80)
score.append(40)
score.append(98)
score.append(60)
score.append(78)
print(score)

# .pop - removes the last ele from the list
res = score.pop()   # pop() removes the last item AND returns it, so we can store it in `res`
print(res)
print(score)


print(temp)   # temp from the earlier cell: [30.1, 0.7, 20.4, 29.8]
res = temp.pop(1) # remove with specific index - pop(i) removes and returns the item at position i
print(res)
print(temp)

# list slicing
numb = [10, 20, 30, 40, 50]
print(numb)
print(numb[0:3])   # items at positions 0, 1, 2 -> [10, 20, 30]

#nested list
matrix = [
    [1, 2, 3],    # row 0
    [4, 5, 6],    # row 1
    [7, 8, 9]     # row 2
]
# print(matrix)
print(matrix[0][0])   # row 0, column 0 -> 1
print(matrix[2][1])   # row 2, column 1 -> 8
print(matrix)

#TUPLE IN PYTHON
# tuple is immutable
# ()
numbers = (10, 20, 30, 40, 50)   # round brackets create a tuple
print(numbers)
print(type(numbers))             # <class 'tuple'>
print(numbers[1])     # indexing works just like a list -> 20
print(numbers[0:3])   # slicing works too, and returns a new tuple -> (10, 20, 30)
numbers[2] = 300   # not allowed - tuples cannot be changed
print(numbers)
# List - mutable - you can change it
# tuple - immutable - you can not change it

#DICTIONARY IN PYTHON
# {}
# key -> value
user = {
    "name": "Priyanshu",    # key "name"       -> value "Priyanshu"
    "age": 25,              # key "age"        -> value 25
    "is_student": False     # key "is_student" -> value False
}
print(user)
print(user['name'])   # read a value by its key
print(user['age'])
user['mobile'] = 1234567890 # add new data into dictionary - assigning to a key that doesn't exist yet creates it
print(user)
print(user['mobile'])
user['name'] = "Toaster Code" # update existing value in dictionary - assigning to an existing key overwrites it
print(user)
print(user.keys())
print(list(user.keys())) # convert the response into list
# .values() - return values in the dictionary
print(list(user.values()))
# .items()
# items() gives (key, value) pairs; the for loop unpacks each pair into two variables
for key, values in user.items():
    print(key, values)


# Nested Dictionary
employee = {
    "name": "Daisy",
    "designation": "Developer",
    "address":{                # the value of "address" is itself a dictionary
        "house_no": "E1",
        "city": "London",
        "pin": "SA18EP"
    }
}
print(employee)
print(employee["address"])
print(employee["address"]["house_no"])


# Dictionary inside list
# Each dictionary is one "row" of data; all rows share the same keys (columns)
# #A list of dictionaries
users= [
    {
        "name": "John",
        "age": 40,
        "active": True
    },
    {
        "name": "Bosco",
        "age": 20,
        "active": True
    },
    {
        "name": "Simoe",
        "age": 30,
        "active": False
    }
]
print(users)
print(users[1]['name'])





#SETS IN PYTHON
# collection of unique value
numbers = {1, 2, 3, 4, 5}  
 # curly brackets without key: value pairs make a setprint(numbers)
print(type(numbers))        # <class 'set'>
# All the repeated values collapse into one copy each
x_set = {1, 2, 3, 3, 4, 5, 7, 9, 9, 9, 9, 5, 5, 3, 0}
print(x_set)
# Duplicate strings are removed too. The printed order can differ from the order written - sets are unordered.
text = {
    "python",
    "ai",
    "chatgpt",
    "ls",
    "chatgpt",
    "python"
}
print(text)
# A list keeps every item, including duplicates, in order
test_list = [
    "java",
    "ai",
    "gemini",
    "ls",
    "chatgpt",
    "python",
    "java",
    "ls"
]
print(test_list)
vocab = set(test_list)   # set() removes duplicates -> the unique "vocabulary" of the list
print(vocab)
# membership check
allowed_label = {"cat", "dog", "bird"}   # e.g. the classes an image classifier is allowed to output
print(allowed_label)
print("cat" in allowed_label) 
print("dog" in allowed_label) 
print("ashu"in allowed_label)