import numpy as np
# A student has scored:
# 65, 72, 80, 88, 91
# Create a NumPy array containing these marks.
# Add 5 bonus marks to every subject and display the original marks and updated marks
scored = np.array([65,72,80,88,91])
bonus = 5
updated_marks = scored + bonus
print(scored)
print(updated_marks)

# A shop has five products with prices:
# 100, 250, 400, 550, 800
# Create a NumPy array
# and calculate the price after applying a 10% discount to every product.
product_prices =np.array([100.0,250.0,400.0,550.0,800.0])
discount = product_prices * 0.1
Discounted_prices = product_prices - discount
print("Original price",product_prices)
print("Discounted prices:",Discounted_prices)

# A company has five employees with salaries:
# 30000, 35000, 40000, 45000, 50000
# Create an array and give every employee a 10% salary increment
salaries = np.array([30000,35000,40000,45000,50000])
increment = salaries * 0.1
Salaries_after_increment = salaries + increment
print("Original salaries :",salaries)
print("Salaries after increment :",Salaries_after_increment)

# A student's marks are stored in a tuple:
# (78, 85, 92, 67, 88)
# Convert the tuple into a NumPy array and add 3 marks to every value.
a = (78, 85, 92, 67, 88)
np_a = np.array(a)
print(np_a+3)

# A company records sales for four quarters:
# Q1 = 125000
# Q2 = 148000
# Q3 = 135000
# Q4 = 172000
# Create a NumPy array.
# The company expects next year's sales to be 15% higher than this year's sales.
# Calculate the expected sales for each quarter.
# Then calculate the additional sales expected in each quarter.