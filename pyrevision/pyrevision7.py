#LOOPSin python
# Loops
# A loop repeats a block of code. It is the heart of machine learning: training a model is literally a loop that repeats predict → measure error → adjust thousands of times.

# for loop — repeats once for every item in a sequence (list, string, range, ...). Use it when you know what you are looping over.
# while loop — repeats as long as a condition stays True. Use it when you don't know in advance how many repetitions you need.
# # 1. FOR LOOP
# # 2. While LOOP
#FOR LOOP
# Without a loop you must write one line per item - this doesn't scale to 10,000 items
numb = [210, 20, 40, 100]
print(numb[0])
print(numb[1])
print(numb[2])
print("after using the for loop")
# The loop variable `i` becomes each item in turn: 210, then 20, then 40, then 100
for i in numb:
    print(i)

# Loop over the positions instead of the items:
# len(numb) is 4, range(4) gives 0, 1, 2, 3, and numb[i] reads the item at each position
for i in range(len(numb)):
    print(numb[i])

# for(i = 0; i < len(numb); i++)    <- the same loop written in C/Java style,for comparison

# range(1, len(numb)-1) is range(1, 3) -> positions 1 and 2, so it skips the first and last items
for i in range(1, len(numb)-1):
    print(numb[i])
    
    
# A string is iterable too: the loop goes character by character
text = "AI"
for t in text:
    print(t)


# Looping over a list of sentences - how you would process a text dataset one document at a time
sentences = [
    "python is great",
    "AI is powerful",
    "You miss your ex"
]
for s in sentences:
    print(s)

#Loop + if: keep only the predictions above a confidence threshold of 0.4
pred = [0.91, 0.43, 0.58, 0.66, 0.91, 0.30]
for p in pred:
    if p > 0.4:
        print(p)





# range(start, stop, step) generates a sequence of numbers without storing them all in memory. stop is excluded, just like slicing.

# range(5) → 0, 1, 2, 3, 4
# range(2, 5) → 2, 3, 4
# range(0, 10, 2) → 0, 2, 4, 6, 8
# range(10, 0, -1) → 10, 9, ..., 1 (counting down)
# for step in range(1000): is how a training loop says "train for 1000 steps".
# range(start, end, step)
# range(10) = 0..9, so the body runs 10 times. The loop variable i isn't used, it just counts.
for i in range(10):
    print("Hello World")


# start at 0, stop before 10, jump by 2 -> 0, 2, 4, 6, 8
for i in range(0, 10, 2):
    print(i)
    
# range in negative
# a negative step counts down: 10, 9, ..., 1 (0 is excluded because stop is never included)
for i in range(10, 0, -1):
    print(i)
    
    
# Printing both index and the value
# Works, but needs both range(len(...)) and names[i] - enumerate() below is the cleaner way
names = ["Alice", "Bob", "Julie"]
for i in range(len(names)):
    print(i, names[i]) 




#while loop
count=0
while count<5:
    print(count)
    count+=1


     
#BREAK

numbers = [10, 20, 30, 40, 50]
for n in numbers:
    if n == 30:
        print("Found 30")
        break             # exit the loop completely - 40 and 50 are never checked
    else:
        print("Couldn't found 30")
    print(n) 



# CONTINUE
numbers = [1, 2, 3, 4, 5]
for n in numbers:
    if n == 3:
        continue          # skip the rest of this repetition, so 3 is never printed
    print(n)      