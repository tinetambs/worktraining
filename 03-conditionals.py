# Name
# hello Name - print("Hello", Name)

employed = input("Is borrower currently employed?: ").lower()

if employed == "yes":
    salary = int(input("What is the salary?: "))
    if salary > 15000:
        print("Approved")
    else:
        print("Reject")

elif employed == "no":
    assets = int(input("How much assets do they have?: "))
    if assets > 100000:
        print("Approve")
    else:
        print("Reject")

else:
    print("Need further information!")