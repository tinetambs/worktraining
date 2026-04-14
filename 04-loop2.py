x="y"
while x == "y":
    number = int(input("Enter a number: "))
    i = 1
    while i <= 10:
        print((number), "X", (i), "=", (number * i))
        i = i+1
    x = input("do you want to continue? (y/n): ")
print("loop ended")

