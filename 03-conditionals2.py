# Name
# hello Name - print("Hello", Name)

employed = input("Is borrower currently employed?: ").lower()

if employed == "yes":
    age = int(input("What is the borrower's age?: "))
    if age > 45:
        print("Loan approved max 500,000")
    elif age < 45:
        score = int(input("Enter the score: "))
        if score > 9:
            print("Loan approved up over 1,000,000")
        elif score < 7:
            print("Loan approved max 600,000 to 1,000,000")
        
elif employed == "no":
    assets = int(input("How much assets do they have?: "))
    if assets > 100000:
        score = int(input("Enter the score: "))
        if score > 9:
            print("Loan approved up over 1,000,000")
        elif score < 7:
            print("Loan approved 600,000 to 1,000,000")
    else:
        print("Reject")

else:
    print("Need further information!")