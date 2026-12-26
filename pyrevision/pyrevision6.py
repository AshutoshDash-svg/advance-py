# Decision making: if, elif, else
# Conditional statements let a program choose what to do based on a condition (an expression that is True or False).

# if condition: — runs its block only when the condition is True.
# elif condition: — "else if": checked only when every condition above it was False.
# else: — runs when none of the conditions above were True.
# Python checks the conditions from top to bottom and runs only the first block that matches.
age=20
if age>=18:
    print("you are a adult now you may give the vote")
else:
    print("sorry you have not allowed to give vote")


name=str(input("Enter Your Name: "))
age=int(input("Enter Your Age: "))
age_gap=18-age
if age>=18:
    print(f"{name}You may vote now")
else:
    print(f"sorry you may not eligible for vote,you can vote now after ,{age_gap}year")



#elif
age = 21

if age > 20:                              # checked first: 21 > 20 is True -> prints "Adult" and stops here
    print("Adult")
elif age >= 16:                           # only checked if the condition above was False
    print("You are allowed to drink")
else:                                     # only runs if every condition above was False
    print("You are minor")

# A grading ladder: put the strictest condition first, because only the first match runs.
score = 95

if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
else:
    print("Fail")



# Nested conditions and truthiness. An if can sit inside another if. Also, if value: works for any value, not just booleans — this is called truthiness. False, 0, 0.0, "" (empty string), [], {} and None count as false; almost everything else counts as true.

is_loggedin = True
is_admin = True

if is_loggedin: # Truthiness - same as writing: if is_loggedin == True
    if is_admin:                  # only checked when the user is logged in
        print("Access granted")
    else:
        print("Access Denie")


    