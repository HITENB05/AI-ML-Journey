# lambda function --> anonymous function
# def sq(x):
#     return x*x
# n = sq(5) 
# print(n)
sq = lambda x: x*x      # lambda parameters: expression
print(sq(5))

# write a lambda function to return the twice of the given number
twice = lambda x: 2*x
print(twice(5))

# Write a code to retur the sum of two given numbers
sum = lambda a,b:  a+b
print(sum(6,7))

#Write a code to return the max of the two numbers
max = lambda a,b: a if a>b else b
print(max(5,2))

# Write a function to return if the given number is even or odd
even_or_odd = lambda x: "Even" if x%2 == 0 else "Odd"
print(even_or_odd(7))

# Write a lambda function to return the last character of the given string
last = lambda s: s[-1]
print(last("ABC_XYZ"))

# Write a code to return the product of the 3 numbers.
product = lambda a,b,c: a*b*c
print(product(3,4,5))
