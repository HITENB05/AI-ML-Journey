print("enter the marks of your 5 subject :")
marks = []
for i in range(5):
    m = int(input())
    marks.append(m)
s = sum(marks) 
n = len(marks)
avg = (s)/n
mn = min(marks)
mx = max(marks)
if avg >= 90:
    grade = "A"
elif avg >= 75:
    grade = "B"   
elif avg >= 60:    
    grade = "C"
else:
    grade = "D"

print("avg marks is :",avg)
print("min marks is :",mn)
print("max marks is :",mx)
print("your grade is :",grade)
