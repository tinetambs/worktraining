Maths=[45, 56, 78, 90, 34]
English=[56, 67, 78, 89, 90]
Total=[]

#start with a counter
i = 0

#execute while this is true
while i <= 4:
    Total.append(Maths[i]+English[i])
    i = i+1

print(Total)