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
b = np.round(discount)
print(b)
total_quantity = np.sum(quantity)
print(total_quantity)
c = np.median(price)
print(c)
criteria = (price > c) & (quantity >= 5)
price[criteria]


# A college has performance scores for 24 assessments:
scores = np.array([
72, 81, 65, 90,
77, 88, 69, 91,
73, 84, 60, 75,
82, 79, 95, 68,
71, 86, 89, 93,
66, 74, 80, 87
])
# Assume there are 6 students and 4 assessments per student.
# Verify the number of elements.
# Reshape the array into a 6 × 4 matrix.
# Calculate the average score for each student.
# Find the highest score achieved by each student.
print(np.size(scores))
print(scores.reshape(6,4))
new_s = scores.reshape(6,4)
avg_scores = np.mean(new_s,axis = 1)
print(avg_scores)
high_score = np.max(new_s,axis =1)
print(high_score)

# 1.Find the student index having the highest overall average.

# 2.Create performance labels:
# average >= 85 → "Excellent"
# average >= 70 → "Good"
# average >= 50 → "Pass"
# otherwise → "Fail"

# 3.Extract students whose average is above the overall average
avg_scores = np.mean(new_s,axis = 1)
print("1.",np.argmax(avg_scores))

x = np.where(avg_scores >= 85, "Excellent", np.where(avg_scores >= 70, "Good", np.where(avg_scores >= 50, "Pass", "Fail")))
print("2.",x)
avg_sc = np.mean(scores)
ans = np.where(avg_scores > avg_sc, "Yes", "No")
print("3.",ans)

# Extract the last two assessments of every student.
# Flatten the complete matrix.
# Calculate the percentage of all assessment scores that are above 80.
print(new_s[:, -2:])
print(scores.flatten())
grt_80 = scores[scores > 80]
print(grt_80)
a = len(grt_80)
n = len(scores)
perc = a*100/n
print(perc)
print("Next -------->>")




# A company's monthly sales for one year are:
sales = np.array([
120000, 135000, 128000, 150000,
160000, 172000, 165000, 180000,
195000, 210000, 205000, 225000
])
# Calculate the average monthly sales.
# Find the median sales.
# Find the month with the highest sales.
# Calculate the standard deviation
print(np.mean(sales))
print(np.median(sales))
print(np.argmax(sales))
print(np.std(sales))

# Create a forecast for the next 6 months using np.linspace() between:
# the minimum observed sales
# and 20% above the maximum observed sales.
# Round the forecast values to the nearest rupee.
# Combine the original sales and forecast into one 18-element array.
# Reshape the combined array into 3 × 6.
# Calculate the average sales for each row.
# Identify values that are greater than the overall median.
mn_s = np.min(sales)
mx_s = np.max(sales)
mx_s20 = mx_s*1.2
forecast = np.linspace(mn_s, mx_s20,6)
print(forecast)
print(np.round(forecast,2))
r_s = np.round(forecast,2)
n_s = np.append(sales, r_s)
print(n_s)
ans = n_s.reshape(3,6)
print(ans)
np.mean(ans, axis = 1)
print(np.where(n_s > np.median(n_s), "Yes", "No"))


# A factory collects temperatures from 20 sensor readings:
temperature = np.array([
28.5, 31.2, 29.8, 35.6, 38.1,
40.2, 27.9, 30.5, 42.3, 39.8,
36.4, 33.2, 29.1, 41.7, 44.2,
31.8, 34.5, 37.6, 26.9, 43.1
])
# Calculate mean, median, minimum and maximum.
print(np.mean(temperature))
print(np.median(temperature))
print(np.min(temperature))
print(np.max(temperature))
# Calculate variance and standard deviation.
print(np.var(temperature))
print(np.std(temperature))
# Find all temperatures more than one standard deviation above the mean.
new_t = temperature[ temperature > (np.mean(temperature) + np.std(temperature))]
print(new_t)
# Calculate the absolute difference between every temperature and the mean.
deviation = np.abs(temperature - np.mean(temperature))
print(deviation)
# Find the five readings having the largest deviation from the mean.
largest_deviation = np.sort(deviation)
print(largest_deviation)
# Round all temperatures to the nearest whole number.
large5 = largest_deviation[-5:]
print(large5)

# Categorize temperatures:
# >= 40 → "Critical"
# >= 35 → "Warning"
# Otherwise → "Normal"
# Find the number and percentage of critical readings.
# Reshape the readings into a 4 × 5 array.
# Find the average temperature for each row
cat_t = np.where(temperature >= 40, "Critical", np.where(temperature >= 35, "Warning", "Normal"))
print(cat_t)
critical_t = cat_t[ cat_t == "Critical"]
c = len(critical_t)
n = len(cat_t)
perc = c*100/n
# Reshape the readings into a 4 × 5 array.
new_t = temperature.reshape(4,5)
print(new_t)

# Consider the following employee data:
employees = np.array([
[101, 42000, 3, 450000],
[102, 65000, 6, 720000],
[103, 38000, 2, 300000],
[104, 90000, 8, 950000],
[105, 55000, 5, 610000],
[106, 72000, 7, 830000]
])
# Columns represent:
# Employee_ID
# Salary
# Experience
# Annual_Sales
# Extract salary, experience and annual sales.
# Calculate sales-to-salary ratio.
# Find the employee with the highest annual sales.
# Find employees having at least 5 years experience AND sales above ₹600,000.
# Calculate bonus:
# Sales >= ₹800,000 → 10%
# Sales >= ₹600,000 → 7%
# Otherwise → 3%
# Calculate total bonus amount.
# Find average salary of employees receiving a 10% bonus.
# Find median salary.
# Find employees whose salary is above median salary but experience is less than 6 years
# Round sales-to-salary ratio to 2 decimal places
# ind ndim, shape and size.
# Extract the central 4 × 4 region.
# Increase the central region by 20%.
# Cap all pixel values above 100 at 100.
# Find mean, minimum and maximum pixel values

import numpy as np

# ==========================================
# PART 1: EMPLOYEE SALARY & SALES ANALYSIS
# ==========================================

# Columns: Employee_ID, Salary, Experience, Annual_Sales

employees = np.array([
    [101, 40000, 3, 500000],
    [102, 50000, 6, 850000],
    [103, 35000, 5, 650000],
    [104, 60000, 8, 900000],
    [105, 45000, 4, 550000],
    [106, 55000, 7, 750000]
])

# Extract columns
salary = employees[:, 1]
experience = employees[:, 2]
sales = employees[:, 3]

print("========== EMPLOYEE ANALYSIS ==========")

# 1. Sales-to-salary ratio
ratio = sales / salary
print("\nSales-to-Salary Ratio:", np.round(ratio, 2))

# 2. Employee with highest annual sales
index = np.argmax(sales)
print("\nEmployee with Highest Sales:")
print("Employee ID:", employees[index, 0])
print("Annual Sales:", sales[index])

# 3. Employees with experience >= 5 AND sales > 600000
result = (experience >= 5) & (sales > 600000)
print("\nEmployees with 5+ Years Experience and Sales > 600000:")
print(employees[result])

# 4. Calculate bonus percentage
bonus = np.where(
    sales >= 800000, 10,
    np.where(sales >= 600000, 7, 3)
)
print("\nBonus Percentage:", bonus)

# 5. Calculate bonus amount
bonus_amount = salary * bonus / 100
print("\nBonus Amount:", bonus_amount)
print("Total Bonus Amount:", np.sum(bonus_amount))

# 6. Average salary of employees receiving 10% bonus
avg_salary = np.mean(salary[bonus == 10])
print("\nAverage Salary of 10% Bonus Employees:", avg_salary)

# 7. Median salary
median_salary = np.median(salary)
print("\nMedian Salary:", median_salary)

# 8. Salary above median AND experience < 6
result = (salary > median_salary) & (experience < 6)
print("\nEmployees with Salary Above Median and Experience < 6:")
print(employees[result])


# ==========================================
# PART 2: IMAGE / PIXEL ARRAY MANIPULATION
# ==========================================

pixels = np.array([
    [10, 20, 30, 40, 50, 60],
    [15, 25, 35, 45, 55, 65],
    [20, 30, 40, 50, 60, 70],
    [25, 35, 45, 55, 65, 75],
    [30, 40, 50, 60, 70, 80],
    [35, 45, 55, 65, 75, 85]
])

print("\n========== PIXEL ANALYSIS ==========")

# 1. ndim, shape and size
print("\nDimensions:", pixels.ndim)
print("Shape:", pixels.shape)
print("Size:", pixels.size)

# 2. Extract central 4x4 region
central = pixels[1:5, 1:5]
print("\nCentral 4x4 Region:")
print(central)

# 3. Increase central region by 20%
pixels[1:5, 1:5] = pixels[1:5, 1:5] * 1.20
print("\nAfter Increasing Central Region by 20%:")
print(pixels)

# 4. Cap pixel values above 100 at 100
pixels = np.clip(pixels, 0, 100)
print("\nAfter Capping Values at 100:")
print(pixels)

# 5. Mean, minimum and maximum
print("\nMean Pixel Value:", np.mean(pixels))
print("Minimum Pixel Value:", np.min(pixels))
print("Maximum Pixel Value:", np.max(pixels))

# A bank account has the following transactions:
transactions = np.array([
5000, -2000, 15000, -4500, 7000,
-12000, 25000, -3000, 8000, -18000,
4500, 22000, -6000, 9000, -2500
])
# Positive values represent deposits and negative values represent withdrawals
# Extract deposits.
# Extract withdrawals.
# Calculate total deposits and withdrawals.
# Calculate net transaction amount.
# Calculate absolute transaction values.
deposits = transactions[transactions > 0]
print(deposits)
withdrawals = transactions[transactions < 0]
print(withdrawals)
total_d = np.sum(deposits)
total_w = np.sum(withdrawals)
print(total_d)
print(total_w)
net_amt = np.sum(transactions)
print(net_amt)
abs_t = np.abs(transactions)
print(abs_t)

# Find transactions whose absolute value is above the average absolute transaction.
# Find the largest deposit.
# Find the largest withdrawal.
# Create labels Credit and Debit .
# Find percentage of transactions whose absolute value is greater than ₹10,000.
# Reshape the data into 3 × 5.
# Calculate total transaction value for each row
avg_abs_t = np.mean(abs_t)
print(avg_abs_t)
print(transactions[abs_t > avg_abs_t])
print(np.max(transactions))
print(np.min(transactions))
labels = np.where(transactions > 0, "Credit", "Debit")
print(labels)
abs10k = abs_t[abs_t > 10000]
print(abs10k)
m = len(abs10k)
n = len(abs_t)
perc = m*100/n
print(perc)
t_new = transactions.reshape(3,5)
print(t_new)
row_sm = np.sum(t_new, axis = 1)
print(row_sm)


# A factory has four machines operating for six days:
production = np.array([
[120, 135, 128, 145, 150, 138],
[110, 125, 118, 130, 142, 135],
[160, 155, 170, 165, 180, 175],
[95, 105, 100, 115, 108, 120]
])
# Calculate total production by machine.
# Calculate total production by day.
# Calculate average production of each machine.
# Find the machine with the highest average production.
# Find the day with the lowest production.
production = np.array([
[120, 135, 128, 145, 150, 138],
[110, 125, 118, 130, 142, 135],
[160, 155, 170, 165, 180, 175],
[95, 105, 100, 115, 108, 120]
])
machine_total_p = np.sum(production, axis = 1)
machine_total_p

# Calculate total production by day.
day_total_p = np.sum(production, axis = 0)
day_total_p

# Calculate average production of each machine.
machine_avg = np.mean(production, axis = 1)
machine_avg

# Find the machine with the highest average production.
ind = np.argmax(machine_avg)
ind
np.int64(2)
production[ind]

# Find the day with the lowest production.
day_total_p

np.argmin(day_total_p)
np.int64(0)
# Find values above the overall average.
# Increase production values below 120 by 5%.
# Extract alternate days.
# Extract the last 3 days for machines 1 and 3.
# Create "High" and "Normal" labels based on the overall average.
# Find values above the overall average.
printoverall_avg = np.mean(production)


production = np.array([
    [120, 135, 128, 145, 150, 138],
    [110, 125, 118, 130, 142, 135],
    [160, 155, 170, 165, 180, 175],
    [95, 105, 100, 115, 108, 120]
])

# 1. Calculate total production by machine
machine_total_p = np.sum(production, axis=1)
print("Total production by machine:", machine_total_p)

# 2. Calculate total production by day
day_total_p = np.sum(production, axis=0)
print("Total production by day:", day_total_p)

# 3. Calculate average production of each machine
machine_avg = np.mean(production, axis=1)
print("Average production by machine:", machine_avg)

# 4. Find the machine with the highest average production
ind = np.argmax(machine_avg)
print("Machine with highest average production:", ind + 1)
print("Highest average production:", machine_avg[ind])

# 5. Find the day with the lowest production
lowest_day = np.argmin(day_total_p)
print("Day with lowest production:", lowest_day + 1)

# 6. Find values above the overall average
overall_avg = np.mean(production)
above_avg = production[production > overall_avg]
print("Overall average:", overall_avg)
print("Values above overall average:", above_avg)

# 7. Increase production values below 120 by 5%
production[production < 120] = production[production < 120] * 1.05
print("Production after 5% increase:", production)

# 8. Extract alternate days
alternate_days = production[:, ::2]
print("Alternate days production:\n", alternate_days)

# 9. Extract the last 3 days for machines 1 and 3
result = production[[0, 2], -3:]
print("Last 3 days for machines 1 and 3:\n", result)

# 10. Create High and Normal labels based on overall average
labels = np.where(production > overall_avg, "High", "Normal")
print("Production labels:\n", labels)

# Consider the following loan portfolio:
loan_amount = np.array([
100000, 250000, 500000, 750000,
120000, 350000, 900000, 450000
])
interest_rate = np.array([
8.5, 9.2, 8.8, 10.1,
7.9, 9.5, 10.5, 8.7
])
# Calculate annual interest for every loan.
annual_interest = (loan_amount*interest_rate)/100
print(annual_interest )
# Calculate total interest.
total_interest = np.sum(annual_interest)
print(total_interest)
# Calculate average interest.
avg_int = np.mean(annual_interest)
print(avg_int)
# Find the loan generating the highest interest.
high_int = np.argmax(annual_interest)
print(high_int)
# Find loans above ₹400,000 with interest rate above 9%.
criteria = (loan_amount > 400000) & (interest_rate > 9)
print(loan_amount[criteria])

# Categorize loans:
# Rate >= 10 → High
# Rate >= 9 → Medium
# Otherwise → Low
# Round interest to 2 decimal places.
# Find median loan amount.
# Find loans above median amount AND interest above average interest.
# Calculate standard deviation of interest rates.
# 1. Categorize loans:
# Rate >= 10 → High
# Rate >= 9 → Medium
# Otherwise → Low

loan_category = np.where(
    interest_rate >= 10, "High",
    np.where(interest_rate >= 9, "Medium", "Low")
)

print("Loan categories:", loan_category)

# 2. Round interest to 2 decimal places
rounded_interest = np.round(interest_rate, 2)
print("Rounded interest rates:", rounded_interest)

# 3. Find median loan amount
median_amount = np.median(loan_amount)
print("Median loan amount:", median_amount)

# 4. Find loans above median amount AND interest above average interest
average_interest = np.mean(interest_rate)

condition = (loan_amount > median_amount) & (interest_rate > average_interest)

filtered_loans = loan_amount[condition]
print("Loans above median amount and average interest:", filtered_loans)

# 5. Calculate standard deviation of interest rates
std_interest = np.std(interest_rate)
print("Standard deviation of interest rates:", std_interest)

# The coordinates of eight delivery locations are:
points = np.array([
[3, 4],
[5, 12],
[8, 15],
[7, 24],
[9, 40],
[12, 35],
[15, 20],
[6, 8]
])
# Each row contains:
# [x, y]
# Calculate distance from the origin using:
# distance = √(x² + y²)
# Extract x and y coordinates.
# if >= 30 → Long
# elseif >= 15 → Medium
# Otherwise → Short
# Calculate distance for every location.
# Round distances to 2 decimals.
# Find nearest and farthest location.
# Find average distance.
# Find locations above average distance.
# Categorize:
# Flatten the coordinate array.
# Find percentage of Long-distance deliveries.
# Find the size of the flattened array.    
# 1. Extract x and y coordinates
x = points[:, 0]
y = points[:, 1]

print("X coordinates:", x)
print("Y coordinates:", y)

# 2. Calculate distance from origin for every location
distance = np.sqrt(x**2 + y**2)
print("Distances:", distance)

# 3. Round distances to 2 decimal places
rounded_distance = np.round(distance, 2)
print("Rounded distances:", rounded_distance)

# 4. Find nearest location
nearest = np.argmin(distance)
print("Nearest location:", nearest + 1)
print("Nearest location coordinates:", points[nearest])
print("Minimum distance:", rounded_distance[nearest])

# 5. Find farthest location
farthest = np.argmax(distance)
print("Farthest location:", farthest + 1)
print("Farthest location coordinates:", points[farthest])
print("Maximum distance:", rounded_distance[farthest])

# 6. Find average distance
avg_distance = np.mean(distance)
print("Average distance:", np.round(avg_distance, 2))

# 7. Find locations above average distance
above_avg = points[distance > avg_distance]
print("Locations above average distance:\n", above_avg)

# 8. Categorize deliveries:
# Distance >= 30 → Long
# Distance >= 15 → Medium
# Otherwise → Short



category = np.where(
    distance >= 30, "Long",
    np.where(distance >= 15, "Medium", "Short")
)
print("Delivery categories:", category)


# 9. Flatten the coordinate array
flat_points = points.flatten()
print("Flattened array:", flat_points)


# 10. Find percentage of Long-distance deliveries
long_count = np.sum(category == "Long")

total_deliveries = len(category)


long_percentage = (long_count / total_deliveries) * 100
print("Percentage of Long-distance deliveries:", long_percentage, "%")


# 11. Find size of flattened array
print("Size of flattened array:", flat_points.size)