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

