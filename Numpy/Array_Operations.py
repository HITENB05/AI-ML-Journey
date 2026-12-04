# print all the digaonal elements of the 2d np array
import numpy as np
marks = np.array([
    [70,80,60,40],
    [30,40,50,60],
    [50,20,30,40]
    ])
row,col = marks.shape
# for i in range(min(row, col)):
#     print(marks[i, i], end=" ")
print(np.diagonal(marks))        # prints all the diagonal elements of this 2D-array 

# A college stores marks of 4 students in 3 subjects: Maths, Science, and English.
# import numpy as np
# marks = np.array([
# [72, 85, 90],
# [65, 78, 82],
# [88, 91, 84],
# [70, 76, 80]
# ])
# Perform the following:
# Display the marks of the third student.
# Display the Science marks of the second student.
# Add 5 bonus marks to every student's English marks.
# Change the Maths marks of the fourth student to 75.
# Display the final marks array.

marks = np.array([
 [72, 85, 90],
 [65, 78, 82],
 [88, 91, 84],
 [70, 76, 80]
 ])
print(marks[2])
print(marks[1,1])
bonus = 5
marks[:,2] = marks[:,2]+5
print(marks[:,2])
marks[3,0] = 75
print(marks)


# A company records monthly sales for 3 branches.
# The columns represent January, February, and March.
# import numpy as np
# sales = np.array([
# [120, 150, 180],
# [100, 130, 160],
# [200, 220, 250]
# ])
# Perform the following:
# Display the complete sales data of Branch 2.
# Display the sales of all branches in February.
# Increase the March sales of every branch by 10%.
# The January sales of Branch 1 were entered incorrectly. Change them from 120 to 135.
# Display the updated sales array.
sales = np.array([
[120, 150, 180],
[100, 130, 160],
[200, 220, 250]
])
print(sales[1])
print(sales[:,1])
sales[:,2] = sales[:,2]*1.1
print(sales[:,2])
sales[0,0] = 135
print(sales[0,0])
print(sales)

# An organization stores employee information as:
# Salary | Experience
# import numpy as np
# employees = np.array([
# [30000, 2],
# [40000, 4],
# [50000, 6],
# [60000, 8]
# ])
# Perform the following:
# Display the information of the last employee using negative indexing.
# Display the salary of the second employee.
# Increase the salary of the third employee by 15%.
# Add 1 year of experience to the first employee.
# Display the final employee array
employees = np.array([
[30000, 2],
[40000, 4],
[50000, 6],
[60000, 8]
])
print(employees[-1])
print(employees[1,0])
employees[2,0] = employees[2,0] * 1.15
print(employees[2,0])
employees[0,1] = employees[0,1] + 1
print(employees[0,1])
print(employees)

# A company has inventory information for 4 products across 3 warehouses.
# Columns: Warehouse A, Warehouse B, Warehouse C
# import numpy as np
# inventory = np.array([
# [100, 120, 150],
# [80, 90, 110],
# [200, 180, 160],
# [50, 70, 90]
# ])
# Perform the following:
# Display the inventory of Product 3 across all warehouses.
# Display the inventory of Warehouse B for all products.
# Warehouse A receives 20 additional units of every product. Update the array.
# The inventory of Product 4 in Warehouse C is incorrect. Change it to 100.
# Display the final inventory.
inventory = np.array([
[100, 120, 150],
[80, 90, 110],
[200, 180, 160],
[50, 70, 90]
])
print(inventory[2])
print(inventory[:,1])
inventory[:,0] = inventory[:,0] + 20
print(inventory[:,0])
inventory[3,2] = 100
print(inventory)

# A weather application stores temperatures for 3 cities.
# Columns: Morning, Afternoon, Evening
# import numpy as np
# temperature = np.array([
# [24, 35, 28],
# [22, 32, 26],
# [27, 38, 30]
# ])
# Perform the following:
# Display the complete temperature data of the first city.
# Display all afternoon temperatures.
# Display the evening temperature of the last city using negative indexing.
# Increase all morning temperatures by 2°C.
# The afternoon temperature of the second city was recorded incorrectly. Change it from 32 to 34.
# Display the final temperature array.
temperature = np.array([
[24, 35, 28],
[22, 32, 26],
[27, 38, 30]
])
print(temperature[0])
print(temperature[:,1])
print(temperature[-1,2])
temperature[:,0] = temperature[:,0] + 2
print(temperature[:,0])
temperature[1,1] = 34
print(temperature[1,1])

# A warehouse has 4 storage sections and 5 products.
# Initially, every product has a stock level of 100 units.
# Tasks
# Create a 4 × 5 array where every value is 100.
# Increase the stock of the first two sections by 20 units.
# Reduce stock of the last two products by 10%.
# Display only the middle two sections.
# Display only the first three products.
# Display the bottom-right 2 × 2 portion of the matrix.
inventory = np.full((4, 5), 100)
print(inventory)
inventory[:2, :] = inventory[:2, :] + 20
inventory[:, -2:] = inventory[:, -2:] * 0.90
print(inventory[1:3, :])
print(inventory[:,:3])
print(inventory[-2:,-2:])

# A company has salary data for 4 employees:
# salary = np.array([
# [30000, 5000],
# [40000, 6000],
# [50000, 8000],
# [60000, 10000]
# ])
# Column 1 = Basic Salary
# Column 2 = Allowance
# Tasks
# Display the complete information of the 2nd employee.
# Display all basic salaries.
# Display all allowances.
# Increase all allowances by ₹1,000.
# Increase the basic salary of the last two employees by 10%.
# Display the final salary matrix.
salary = np.array([
 [30000, 5000],
 [40000, 6000],
 [50000, 8000],
 [60000, 10000]
 ])
print(salary[1])
print(salary[:,0])
print(salary[:,1])
salary[:,1] += 1000
print(salary[:,1])
salary[-2:,0] =  salary[-2:,0] * 1.1
print(salary)

# A startup expects its monthly users to grow from 10,000 to 100,000 over 12 months.
# Tasks
# Generate monthly user targets using np.linspace().
# Create month numbers using np.arange().
# Display users expected in Month 1 and Month 12.
# Display users expected from Months 4–8.
# Increase all targets by another 15%.
# Display the updated targets for the last 4 months.
users = np.linspace(10000 , 100000 , 12)
print(users)
month = np.arange(1,13)
print(month)
print(users[3:8])
users = users*1.15
print(users)
