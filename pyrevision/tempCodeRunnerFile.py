# Printing both index and the value
# Works, but needs both range(len(...)) and names[i] - enumerate() below is the cleaner way
names = ["Alice", "Bob", "Julie"]
for i in range(len(names)):
    print(i, names[i])