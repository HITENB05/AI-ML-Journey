s1 = {"english", "hindi", "maths"}
s2 = {"english", "socialscience", "maths"}

common_subjects = s1 & s2
print(common_subjects)

only_s1 = s1 - s2
print(only_s1)

only_s2 = s2 - s1
print(only_s2)