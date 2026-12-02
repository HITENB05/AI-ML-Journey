# parent class --> the class we are inheriting from --> base class
# child class --> the class that inherits from another class --> derived class
class person:
    def __init__(self,first_name,last_name):
        self.first_name = first_name
        self.last_name = last_name

    def show_name(self):
        print(self.first_name,self.last_name)

p1 = person("ABC","XYZ")
p1.show_name()

class student(person):
    pass

s1 = student("ABC","XYZ")
s1.show_name()