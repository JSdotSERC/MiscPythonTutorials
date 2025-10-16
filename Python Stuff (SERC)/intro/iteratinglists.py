# iteratinglists.py
# using a for-loop to iterate a list

# create a list of students
students = ['Amy', 'Aoife', 'Conor', 'Edgars', 'Jordon', 'Nathan']
#print the list looks messy
print (students)

# use a for-loop to make lists print nicer
# empty output string
output = ""
# iterate our list and add each student to output
for student in students:
    if student == students[-1]:  #if we are on the last student
        output += student + "."
    else:  #if we are not on the last student
        output += student + ", "
# print output
print(f'Sam\'s Students: {output}')