Name = []
Grade = []
roll = []

while True:
    
    n = input("Enter name: ")
    g = int(input("Enter grade: "))
    r = int(input("Enter roll: "))
    
    Name.append(n)
    Grade.append(g)
    roll.append(r)
    
    print(Name)
    print(Grade)
    print(roll)
    
    z = input("press y for another chance or q for quit: ")
    if z != "y":
        break
print("Program ended")