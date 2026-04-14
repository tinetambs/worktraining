#print name of students who passed

Name = ["Ani", "Lissa", "Shaji", "Yoshi"]
Status = ["pass", "fail", "pass", "fail"]

i = 0

while True:
    print(Name[i], Status[i])
    i += 1

    z = input("Continue? (y/n): ")
    if z != "y":
        break

print("All good!")
#need to add what happens once list exhausted. currently bug