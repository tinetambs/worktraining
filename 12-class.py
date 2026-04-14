#PROJECT: Smart Salary Analyzer

#take employee name and salary. calc tax, calc net salary, give message based on range
def details(emp, salary):
    emp = input("Enter employee name: ")
    salary = int(input("Enter salary: "))
    return emp, salary

def tax(salary):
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

def summary(emp, salary, taxdeduct, netsalary):
    print("------Salary Report------")
    print("Employee Name: ", details(emp))
    print("Tax: ", tax(taxdeduct))
    print("Net salary: ", net(netsalary))
    print(range(salary))

#best practice, call everything via main
def main():
    employeename = details(emp)
    taxable = tax(taxdeduct)
    netpay = net(netsalary)
    salaryrange = range(salary)

    summary(employeename, taxable, netpay, salaryrange)