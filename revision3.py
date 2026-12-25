name="ashutosh";
print(f"hello {name}")
model_name = "GPT"
temperature = 0.7   # temperature controls how random an AI model's output is (more on this in the LLM module)

# f-strings can hold several variables, and even expressions like {temperature * 2}
print(f"Running {model_name} with temperature={temperature}")
#input()
name = input("Enter your name: ")   # shows the prompt, waits for typing, returns the text as a str
print(f"Hello, {name}")
print(type(name));

age = int(input("Enter your age: "))   # input() gives a str; int() converts it to an integer
print(f"i am {name},i am a {age} year old student")
print(type(age))                       # type() tells you what kind of value a variable holds



name = "ashu"
age = 24

# Old way: join strings with +. Numbers must be converted with str() first, or Python raises a TypeError.
print("My name is " + (name) + " and I am " + str(age) + " years old")

# New way: an f-string converts the values automatically and is much easier to read.
print(f"Hi, my name is {name} and I am {age} years old!")