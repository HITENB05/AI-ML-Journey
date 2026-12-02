num = [1,2,3,4,5,6,7]
#Write a code to create a list of all the even numbers of the given list
# even = []
# for n in num:
#   if n%2 == 0:
#    even.append(n)
# print(even)

num = [1,2,3,4,5,6,7]
even = list(filter(lambda x: x%2 == 0, num))
print(even)

even = list(filter(lambda x: x%2 != 0, [1,2,3,4,5,6,7]))
print(even)