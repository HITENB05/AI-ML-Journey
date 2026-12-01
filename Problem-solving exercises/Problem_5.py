names = []
prices = []

for i in range(5):
    name = input("Enter product name: ")
    price = int(input("Enter product price: "))

    names.append(name)
    prices.append(price)

print(names)
print(prices)

total_bill_amount = sum(prices)

mx = prices[0]
mx_prd = names[0]

mn = prices[0]
mn_prd = names[0]

for i in range(1, 5):
    if prices[i] > mx:
        mx_prd = names[i]
        mx = prices[i]

    if prices[i] < mn:
        mn_prd = names[i]
        mn = prices[i]

print("Total Bill Amount:", total_bill_amount)
print("Maximum Price:", mx, "Product:", mx_prd)
print("Minimum Price:", mn, "Product:", mn_prd) 


