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
# or
print(np.mean(sales.flatten()))