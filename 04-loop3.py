while True:

    x=int(input("enter the score: "))

    if x>=50:
        print("You are eligible")

    elif x>=30:
        print("You are behind 20 more points")
    else:
        print("Try again")

    z = input("press y for another chance or q for quit: ")
    if z != "y":
        break
print("Program ended")