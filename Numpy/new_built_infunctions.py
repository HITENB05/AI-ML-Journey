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
