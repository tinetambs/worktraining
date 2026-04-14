# Name
# hello Name - print("Hello", Name)

name = input("Enter your name: ")
grade = int(input("Enter your grade: "))
rollnumber = int(input("Enter your roll number: "))
branch = input("Enter your branch: ")
math = float(input("Enter your maths marks: "))
sci = float(input("Enter your science marks: "))
eng = float(input("Enter your english  marks: "))
comp = float(input("Enter your computer marks: "))
lang = float(input("Enter your language marks: "))

print("*********ID Card*********")
print("Name: ", name)
print("Grade: ", grade)
print("Roll Number: ", rollnumber)
print("Branch: ", branch)
print("*****marks obtained*****")
print("Maths: ", math)
print("English: ", eng)
print("Science: ", sci)
print("Computer: ", comp)
print("Language: ", lang)
total = math+eng+sci+comp+lang
print("Total: ", total)
pct = total/5
print("Percentage: ", pct)