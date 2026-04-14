mylist = ["Happy", "Birthday", "To", "You", "Happy"]
myset = set(mylist)

print(myset)

mynewlist = list(myset)
print(mynewlist)

length = len(mynewlist)
print(length)

while True:
    i = length -1
    where = int(input("Enter index of item: "))
    print(mynewlist[i])

    z = input("Continue? (y/n): ")
    if z != "y":
        break

print("All good!")

#not done