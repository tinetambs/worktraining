x = int(input("enter first number: "))
y = int(input("enter second number: "))

while x < y:
    if x % 2 == 0:
        x += 1
        continue
    elif x % 2 != 0:
        print(x)
        x += 1
    else:
        break