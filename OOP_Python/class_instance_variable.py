class student:

    college = "RGIPT"            #class variable
    def __init__(self,name):
        self.name = name

s1 = student("Raj")
s2 = student("Vivek")
s3 = student("XYZ")

s1.college = "IIT BOMBAY"        #instance variable

print(s1.name , s1.college)
print(s2.name,s2.college)
print(s3.name,s3.college)