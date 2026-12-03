# NumPy --> Numerical Python

import numpy as np
marks = np.array([55, 90, 40, 70, 80])
bonus = 10

new_marks = marks + bonus
print(new_marks)

a = (1,2,3,4,5)
print(a)                # Tuple
np_a = np.array(a)
print(np_a)             # NumPy Array


# given a python list:
a = [3,6,1,9]
b = []
for i in a:
 b.append(i*2)
print(b)

# now using numpy 
np_a = np.array(a)
np_b = np_a*2
print(np_b)
