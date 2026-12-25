class Person:
 species = "Human"
def __init__(self, name, age):
 self.name = name
 self.age = age
 def display(self):
  print("Name:", self.name)
 print("Age:", self.age)
 print("Species:", Person.species)
 def __del__(self):
  print("Object destroyed")
p1 = Person("Rahul", 20)
p1.display()
del p1
