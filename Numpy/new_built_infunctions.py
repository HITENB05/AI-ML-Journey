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

