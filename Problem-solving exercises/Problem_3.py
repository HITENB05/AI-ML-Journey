s = input()
names = s.split()
print(names)
unique_name=[]
for name in names:
    if name not in unique_name:
        unique_name.append(name)

print(unique_name)