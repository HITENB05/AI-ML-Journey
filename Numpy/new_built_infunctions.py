import numpy as np

matrix = np.array([
[10, 20, 30],
[40, 50, 60],
[70, 80, 90]
])
print(matrix.flatten())       # matrix get converted into 1-d

sales = np.array([
[100, 120, 150],
[90, 110, 130],
[200, 220, 250]
])
# want the average sales for all 9 month
print(np.mean(sales))
# OR
print(np.mean(sales.flatten()))

# An e-commerce company records the quantity sold and selling price of 12 products.
quantity = np.array([2, 5, 3, 8, 4, 6, 10, 1, 7, 5, 9, 3])
price = np.array([
1200, 800, 1500, 450, 2200, 900,
700, 1800, 650, 1300, 500, 2500
])

# Calculate revenue for every product.
# Calculate the total revenue.
# Find the product index generating the highest revenue.
# Extract the revenue of the last five products.
revenue = quantity * price
print(revenue)
print(revenue.sum())
print(np.argmax(revenue))
print(revenue[-5:])

# Find products whose revenue is above the average revenue.
# Apply a 10% discount only to products whose price is greater than ₹1,000.
# Round the discounted prices to two decimal places.
# Calculate the total quantity sold.
# Find the median product price.
# Identify products whose price is above the median and whose quantity is at least 5
avg = np.mean(revenue)
print(revenue[revenue > avg])
discount = np.where(price > 1000 , 0.9*price,price)
print(discount)