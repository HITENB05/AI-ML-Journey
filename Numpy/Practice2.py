import numpy as np
# Problem Statement
# The following array contains marks of 5 students in 4 subjects:
# marks = np.array([
# [72, 85, 90, 78],
# [65, 70, 75, 80],
# [88, 92, 95, 90],
# [55, 60, 58, 65],
# [78, 82, 85, 88]
# ])
# Assume each row represents a student and each column represents a subject.
# Find:
# Shape and size of the array.
# Marks obtained by the third student.
# Marks obtained in the second subject by all students.
# Average marks of every student.
# Average marks of every subject.
# Students whose average is above 75.
# Highest mark obtained in each subject.
# The complete row of the student with the highest average.

marks = np.array([
[72, 85, 90, 78],
[65, 70, 75, 80],
[88, 92, 95, 90],
[55, 60, 58, 65],
[78, 82, 85, 88]
])
print(marks.shape)
print(marks.size)
# Marks obtained by the third student.
print(marks[2])
# Marks obtained in the second subject by all students
print(marks[:,1])
# Average marks of every student.
print(np.mean(marks,axis = 1))

# Average marks of every subject.
print(np.mean(marks,axis = 0))

# Students whose average is above 75.
std_avg = np.mean(marks,axis = 1)
print(marks[std_avg > 75])

# Highest mark obtained in each subject.
print(np.max(marks,axis = 0))

# The complete row of the student with the highest average.
ind = np.argmax(std_avg)
print(ind)

# An online store has the following product prices:
# prices = np.array([
# 499.50, 799.90, 1299.75,
# 2499.50, 3999.90, 599.25,
# 899.80, 1599.40
# ])
# Perform:
# Round prices to the nearest whole number.
# Find products costing more than ₹1,000.
# Calculate a 15% discount only on products costing more than ₹1,000.
# Calculate the average discounted price of those products.
# Find the most expensive original product.
# Extract the last 4 products.
# Calculate the square root of the final prices and round them to 2 decimal places.
prices = np.array([
    499.50, 799.90, 1299.75,
    2499.50, 3999.90, 599.25,
    899.80, 1599.40
])

# 1. Round prices to nearest whole number
print("Rounded prices:", np.round(prices))

# 2. Find products costing more than ₹1,000
mask = prices > 1000
print("Products above ₹1,000:", prices[mask])

# 3. Calculate 15% discount on those products
discounted = prices[mask] * 0.85
print("Discounted prices:", discounted)

# 4. Average discounted price
print("Average discounted price:", np.mean(discounted))

# 5. Most expensive original product
print("Most expensive product:", np.max(prices))

# 6. Extract last 4 products
print("Last 4 products:", prices[-4:])

# 7. Calculate final prices after discount
final_prices = prices.copy()
final_prices[mask] = discounted

# Square root of final prices, rounded to 2 decimals
print("Square roots:", np.round(np.sqrt(final_prices), 2))

# Suppose a loan applicant must satisfy both:
# salary >= ₹50,000
# credit score >= 700
# then approve, else reject
# salary = np.array([60000, 40000, 75000, 55000, 30000])
# credit_score = np.array([720, 750, 680, 710, 800])
salary = np.array([60000, 40000, 75000, 55000, 30000])
credit_score = np.array([720, 750, 680, 710, 800])

approve = (salary >= 50000) & (credit_score >= 700)
print(approve)

ans = np.where(approve, "Approve", "Reject")
print(ans)

# Suppose a customer receives free shipping if:
# order value >= ₹1,000
# OR
# customer is a premium customer.
# order_value = np.array([500, 1200, 700, 800, 1500])
# premium = np.array([False, False, True, False, True])
order_value = np.array([500, 1200, 700, 800, 1500])
premium = np.array([False, False, True, False, True])
free = (order_value > 1000) | (premium == True)
print(free)
is_free = np.where(free, "Free", "Paid")
print(np.where(is_free ,"Free","Paid"))
students = np.array([
[101, 78, 85, 92],
[102, 45, 55, 60],
[103, 91, 88, 95],
[104, 62, 70, 68],
[105, 35, 42, 50]
])
# Student_ID | Python | SQL | ML
# calculate avg marks of each student
# Let's classify students as:
# Average >= 85 → Excellent
# Average >= 60 → Good
# Average >= 50 → Pass
# Otherwise → Fail

avg_m = np.mean(students[:, 1:], axis = 1)
print(avg_m)
ans = np.where(avg_m >= 85, "Excellent", np.where(avg_m >= 60, "Good", np.where(avg_m >= 50, "Pass", "Fail")))
print(ans)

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
revenue = np.array([
120000, 135000, 128000, 145000,
150000, 138000, 160000, 172000,
155000, 148000, 180000, 195000
])
avg_r = np.round(np.mean(revenue),2)


max_r = np.max(revenue)
print(max_r)
# Lowest revenue
min_r = np.min(revenue)
print(min_r)
# Month index with highest revenue
print(np.argmax(revenue))
# Month index with lowest revenue
print(np.argmin(revenue)) 
# Total annual revenue
print(np.sum(revenue))
# show the quaterly total revenue.
qtr = []
qtr.append(revenue[:3])
qtr.append(revenue[3:6])
qtr.append(revenue[6:9])
qtr.append(revenue[9:12])
print(qtr)
q_n = np.array(qtr)
print(np.sum(q_n, axis = 1))
# Difference between highest and lowest revenue
print(np.max(revenue) - np.min(revenue))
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
sales = np.array([
[120, 150, 180],
[200, 170, 160],
[100, 140, 130],
[180, 190, 210]
])

# Total sales by each salesperson
print("Total sales by salesperson:", np.sum(sales, axis=1))

# Average sales by each salesperson
print("Average sales by salesperson:", np.mean(sales, axis=1))

# Total sales for each month
print("Total sales for each month:", np.sum(sales, axis=0))

# Average sales for each month
print("Average sales for each month:", np.mean(sales, axis=0))

# Highest sales by each salesperson
print("Highest sales by salesperson:", np.max(sales, axis=1))

# Give students this towards the end.
# employees = np.array([
# [101, 45000, 120000],
# [102, 60000, 180000],
# [103, 35000, 90000],
# [104, 75000, 250000],
# [105, 50000, 160000]
# ])
# Columns:
# Employee_ID | Salary | Sale

employees = np.array([
[101, 45000, 120000],
[102, 60000, 180000],
[103, 35000, 90000],
[104, 75000, 250000],
[105, 50000, 160000]
])
# 1. Employees with sales >= ₹150,000 receive 5% commission otherwise 2% commision.
# 2. Sales > 200000, excellent, 150000 --> good, else improvement.
sales = employees[:,2]
print(sales)
category = np.where(
    sales > 200000, "Excellent",
    np.where(sales > 150000, "Good", "Needs Improvement")
)

print(category)
commision  = np.where(sales >= 150000,sales*0.05,sales*0.02 )
print(commision)
