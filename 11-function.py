#define function named tea

def tea():
    print("boil water,", 
          "add tea leaf",
          "add "   
    )

tea()


#who = input("Enter student's name: ")

#define a function to name a student
#define a function to grade a student
def display(who):

    print(who)

#give default value because it will create error
display("mamamo")

name = input("Enter your name: ")
age = int(input("Enter your age: "))

def intro(name, age):
    print("Hello, my name is ", name, "and I am ", age, "years old")

intro(name, age)

#PROJECT: Smart Salary Analyzer

#take employee name and salary. calc tax, calc net salary, give message based on range
def details(emp, salary)
    emp = input("Enter employee name: ")
    salary = int(input("Enter salary: "))

def tax(taxdeduct):
    taxdeduct = salary*.20
    return taxdeduct

def net(netsalary):
    netsalary = details(salary) - tax(salary)
    return netsalary

def range(salary):
    if salary > 120000:
        print("You're an IS")
    elif salary < 120000:
        print("You're local")
    else:
        print("Hmmm")

def summary(emp, salary):
    print("------Salary Report------")
    print("Employee Name: ", emp)
    print("Tax: ", tax(salary))
    print("Net salary: ", net(salary))
    print(range(salary))

#best practice, call everything via main

