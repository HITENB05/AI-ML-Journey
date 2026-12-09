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

