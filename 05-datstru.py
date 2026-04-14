Name = ["Alice", "Bob", "Charlie", "David", "Eve"]
age = [25, 30, 35, 40, 45]
print(Name[0], "is", age[0], "years old")
print(Name[1], "is", age[1], "years old")
print(Name[2], "is", age[2], "years old")
print(Name[3], "is", age[3], "years old")
print(Name[4], "is", age[4], "years old")

#append is 1 by 1
Name.append("Frank")
Name.append("Grace")
Name.append("Heidi")

print(Name)

#extend can be list
age.extend([50, 55, 60])
print(age)

#can append existing list
Name.extend(age)
print(Name)
