import numpy as np

x = np.array([3, 5, 8])
y = np.array([4, 12, 15])
# distance from origin
distance = np.sqrt(x**2 + y**2)

x = np.array([3,4,5])
print(x**3)
a = np.power(x,3)
print(a)

# An e-commerce company stores order information:
# orders = np.array([
# [1000, 2, 500],
# [1001, 3, 750],
# [1002, 1, 1200],
# [1003, 4, 300],
# [1004, 2, 900]
# ])
# Columns:
# Column 1 → Order ID
# Column 2 → Quantity
# Column 3 → Price per item
# Tasks
# Display the complete information of Order 1002.
# Display all quantities.
# Display all prices.
# Display the first 3 orders.
# Display the last 2 orders.
# Increase the price of the last 2 products by 10%.
# Increase the quantity of the first order by 1.
# Display the final dataset.
# Create a separate array containing only the quantity and price columns.
# Display the shape and size of the dataset.
orders = np.array([
[1000, 2, 500],
[1001, 3, 750],
[1002, 1, 1200],
[1003, 4, 300],
[1004, 2, 900]
])
print(orders[2])
print(orders[:,1])
print(orders[:,2])
print(orders[:3])
print(orders[-2:])
orders[-2:,-1] = orders[-2:,-1]*1.1
print(orders[-2:,-1])
orders[0,1] += 1
print(orders)
quantity_price = orders[:, 1:3]