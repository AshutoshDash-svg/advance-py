numbers_vaues=[10,20,30,40,"hello","ashu",60]
clean_value=[]
for i in numbers_vaues:
    try:
         clean_value.append(float(i))
    except:
        print(f"these are not a valid values: {i}")
print(clean_value)