import numpy as np
# Problem Statement
# The following array contains marks of 5 students in 4 subjects:
# marks = np.array([
# [72, 85, 90, 78],
# [65, 70, 75, 80],
# [88, 92, 95, 90],
# [55, 60, 58, 65],
# [78, 82, 85, 88]
# ])
# Assume each row represents a student and each column represents a subject.
# Find:
# Shape and size of the array.
# Marks obtained by the third student.
# Marks obtained in the second subject by all students.
# Average marks of every student.
# Average marks of every subject.
# Students whose average is above 75.
# Highest mark obtained in each subject.
# The complete row of the student with the highest average.

marks = np.array([
[72, 85, 90, 78],
[65, 70, 75, 80],
[88, 92, 95, 90],
[55, 60, 58, 65],
[78, 82, 85, 88]
])
print(marks.shape)
print(marks.size)
# Marks obtained by the third student.
print(marks[2])
# Marks obtained in the second subject by all students
print(marks[:,1])
# Average marks of every student.
print(np.mean(marks,axis = 1))

# Average marks of every subject.
print(np.mean(marks,axis = 0))

# Students whose average is above 75.
std_avg = np.mean(marks,axis = 1)
print(marks[std_avg > 75])

# Highest mark obtained in each subject.
print(np.max(marks,axis = 0))

# The complete row of the student with the highest average.
ind = np.argmax(std_avg)
print(ind)

