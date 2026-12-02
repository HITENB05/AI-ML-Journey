class Student:
  def __init__(self, name, age, city):
   self.name = name
   self.age = age
   self.city = city

s1 = Student("Raj", 21, "Mumbai")
s2 = Student("Rahul", 20, "Pune")
s3 = Student("Ayushi", 22, "Delhi")

print(s1.name, s2.name, s3.name)
print(s1.age, s2.age, s3.age)
print(s1.city, s2.city, s3.city)
