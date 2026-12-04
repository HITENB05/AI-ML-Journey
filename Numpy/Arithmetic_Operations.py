import numpy as np
a = np.array([2,3,4,5])
b = np.array([3,4,5,6])

print(a+b)           # element wise operation
print(a-b)   
print(a*b)      
print(a/b)         
print(a**2)

# but the question comes tha are we actually modifying our actual numpy array
print(a)
print(b)
# answer is no 

#Given a list of prices, update them with gst included prices.
prices = [50, 100, 40, 90, 80]
np_prices = np.array(prices)
gst_np = np_prices*1.18
print(gst_np)

# p + 18%p = p+0.18*p = p(1+0.18) = 1.18*p

marks = np.array([
[70, 80, 90],
[60, 75, 85]
])
print(marks[0,1])

print(np.full(6,3))     # it's 1st parameter tells us  how many times and 2nd parameter tells what it is...
print(np.full((6,3),2))

# 0 - 10 all even numbers
a = np.arange(0,11,2)
print(a)

b = np.linspace(0,10,6)
print(b)

a = np.array([True,False])
print(a.dtype)

a = np.array([10,20,30], dtype = float)
print(a)


marks = np.array([60, 70, 80, 90, 100])
bonus = marks + 5
final_marks = bonus * 1
print(marks)
print(bonus)
print(final_marks)

numbers = [10, 20, 30]
list_result = numbers * 2
arr = np.array(numbers)
array_result = arr * 2
print(list_result)
print(array_result)

prices = np.array([100, 200, 300, 400, 500])
discount = prices * 0.10
final_price = prices - discount
print(discount)
print(final_price)

numbers = np.arange(2, 21, 3)
print(numbers)
print(numbers[0])
print(numbers[-1])
print(len(numbers))
print(numbers * 2)

values = np.linspace(0, 20, 5)
print(values)
doubled = values * 2
print(doubled)
print(values + 10)
print(values / 2)

attendance = np.zeros(5)
print(attendance)
attendance = attendance + 5
print(attendance)
attendance = attendance + 3
print(attendance)
attendance = attendance * 2
print(attendance)

salary = np.full(5, 30000)
print(salary)
increment = salary * 0.10
print(increment)
new_salary = salary + increment
print(new_salary)
print(new_salary * 2)