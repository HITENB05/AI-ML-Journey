# A simple grayscale image can be represented as a 2D NumPy array where each number represents pixel intensity.
# image = np.array([
# [10, 20, 30, 40, 50],
# [20, 30, 40, 50, 60],
# [30, 40, 50, 60, 70],
# [40, 50, 60, 70, 80],
# [50, 60, 70, 80, 90]
# ])
# Tasks
# Find the dimensions of the image.
# Find its shape.
# Find the total number of pixels.
# Display the center pixel.
# Extract the top-left 3 × 3 region.
# Extract the bottom-right 2 × 2 region.
# Increase the intensity of the center 3 × 3 region by 20.
# Display the modified image.
import numpy as np
image = np.array([
[10, 20, 30, 40, 50],
[20, 30, 40, 50, 60],
[30, 40, 50, 60, 70],
[40, 50, 60, 70, 80],
[50, 60, 70, 80, 90]
])
print(image[2,2])
print(image[:3, :3]
            )
print(image[-2:,-2:])
image[1:4,1:4] += 20
print(image)


# A company stores quarterly revenue and expenses:
# financials = np.array([
# [120, 80],
# [150, 90],
# [180, 110],
# [200, 130]
# ])
# Rows = Q1, Q2, Q3, Q4
# Columns = Revenue, Expense
# Tasks
# Display Q2's complete financial data.
# Display all quarterly revenues.
# Display all quarterly expenses.
# Extract Q2 and Q3 data.
# Increase Q4 revenue by 15%.
# Reduce Q1 expense by 10%.
# Display the final financial matrix
financials = np.array([
[120, 80],
[150, 90],
[180, 110],
[200, 130]
])

# A classroom has 6 rows and 5 seats per row.
# Initially, all seats are empty.
# 0 = Empty
# 1 = Occupied
# Tasks
# Create a 6 × 5 array filled with zeros.
# Mark the first seat of the first row as occupied.
# Mark all seats in the 3rd row as occupied.
# Mark the last two seats of the last row as occupied.
# Display the first 3 rows.
# Display the last 2 columns.
# Display the complete seating matrix.
seat = np.full((6,5),0)
print(seat)
seat[0,0]= 1
seat[2]= 1
print(seat)
seat[5,-2:] = 1
print(seat)
print(seat[:3])
print(seat[:,-2:])
print(seat)
# A teacher has recorded marks of 10 students:
# marks = np.array([72, 85, 91, 64, 78, 88, 95, 70, 82, 76])
# Find:
# Total marks
# Average marks
# Highest marks
# Lowest marks
# Difference between highest and lowest marks
# Index of the student with the highest marks
marks = np.array([72, 85, 91, 64, 78, 88, 95, 70, 82, 76])
print(np.sum(marks))
print(np.mean(marks))
print(np.max(marks))
print(np.min(marks))
a = np.max(marks) 
b= np.min(marks)
print(a-b)

mx = marks[0]
mxi = 0
n = len(marks)
for i in range(n):
   if mx < marks[i]:
    mx = marks[i]
    mxi = i
print(mx)
print(mxi)
print(np.argmax(marks))

# A company's daily sales for 7 days are:
# sales = np.array([45000, 47000, 49000, 52000, 50000, 48000, 250000])
# Calculate the mean and median.
# Then determine which measure better represents a typical sales day when considering the unusually large sale.
# Also calculate the standard deviation
sales = np.array([45000, 47000, 49000, 52000, 50000, 48000, 250000])
mean = np.mean(sales)
median = np.median(sales)

# A business records revenue for 12 months:
# revenue = np.array([
# 120000, 135000, 128000, 145000,
# 150000, 138000, 160000, 172000,
# 155000, 148000, 180000, 195000
# ])
# Find:
# Average monthly revenue
# Highest revenue
# Lowest revenue
# Month index with highest revenue
# Month index with lowest revenue
# Total annual revenue
# Difference between highest and lowest revenue
import numpy as np

revenue = np.array([
    120000, 135000, 128000, 145000,
    150000, 138000, 160000, 172000,
    155000, 148000, 180000, 195000
])

# 1. Average monthly revenue
average = np.mean(revenue)

# 2. Highest revenue
highest = np.max(revenue)

# 3. Lowest revenue
lowest = np.min(revenue)

# 4. Month index with highest revenue
highest_month = np.argmax(revenue)

# 5. Month index with lowest revenue
lowest_month = np.argmin(revenue)

# 6. Total annual revenue
total = np.sum(revenue)

# 7. Difference between highest and lowest
difference = highest - lowest

print("Average Monthly Revenue:", average)
print("Highest Revenue:", highest)
print("Lowest Revenue:", lowest)
print("Highest Revenue Month Index:", highest_month)
print("Lowest Revenue Month Index:", lowest_month)
print("Total Annual Revenue:", total)
print("Difference:", difference)

# The following array contains sales made by 4 salespeople across 3 months.
# sales = np.array([
# [120, 150, 180],
# [200, 170, 160],
# [100, 140, 130],
# [180, 190, 210]
# ])
# Rows represent salespeople and columns represent months.
# Find:
# Total sales by each salesperson
# Average sales by each salesperson
# Total sales for each month
# Average sales for each month
# Highest sales achieved by each salesperson
import numpy as np

sales = np.array([
    [120, 150, 180],
    [200, 170, 160],
    [100, 140, 130],
    [180, 190, 210]
])

# 1. Total sales by each salesperson
total_sales_person = np.sum(sales, axis=1)

# 2. Average sales by each salesperson
avg_sales_person = np.mean(sales, axis=1)

# 3. Total sales for each month
total_sales_month = np.sum(sales, axis=0)

# 4. Average sales for each month
avg_sales_month = np.mean(sales, axis=0)

# 5. Highest sales achieved by each salesperson
highest_sales_person = np.max(sales, axis=1)

print("Total sales by each salesperson:", total_sales_person)
print("Average sales by each salesperson:", avg_sales_person)
print("Total sales for each month:", total_sales_month)
print("Average sales for each month:", avg_sales_month)
print("Highest sales by each salesperson:", highest_sales_person)