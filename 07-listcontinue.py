#2 list
# 1 - name
# 2 - pass, fail
#print only the students with status pass

#name = ["Ani", "Lissa", "Shaji", "Yoshi"]
#status = ["pass", "fail", "pass", "fail"]

Name = []
Status = []

while True:

    n = input("Enter student's name: ")
    s = input("Enter student's status: ")

    Name.append(n)
    Status.append(s)

    print(Name)
    print(Status)

    z = input("Press y to continue, else to quit")
    if z != "y":
        break

print("List all good!")

