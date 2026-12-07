#syntax
# file = open(filename, mode

file = open("demo.txt","w")
file.write ("ABC\n")
file.write ("XYZ\n")
file.write ("abc\n")
file.write ("xyz")
file.close()

file = open("demo.txt", "r")
data = file.readlines()
print(data)
file.close()

for line in data:
  print(line)


file = open("demo.txt", "r")

for line in file:

  print(line)


file.close()