
i = 1
while i <= 8:
    student = input("Enter name of student: ")
    print("Welcome to the session, ", student)
    new = input("Another one? (y/n): ")
    if new != "y":
        break
    i += 1

print("Everyone is here!")