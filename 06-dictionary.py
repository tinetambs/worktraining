price = {"apple":10, "bread":15,}
print(price["apple"])
purchase = int(input("enter the quantity: "))
print("total cost = ", price["apple"]*purchase)

price["Milk"] = 35
print(price)

#compared to lists, we don't use append since there is no indexing
price.update({
    "water":30,
    "fish":180,
    "chicken":150,
    "Apple":5
})

print(price)