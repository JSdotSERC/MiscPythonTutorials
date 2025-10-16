# listsinpython.py
# a list in python is an array

# an empty list of students
students = []
# add to the list
students.append('Ms.Amy Brown')
students.append('Conor from Assassin\'s Creed III')
students.append('Jordon :3')
students.append('Nathaniel Marsh, Eco Officer')
# or we can just do this
students = ['Ms.Amy Brown', 'Conor from Assassin\'s Creed III', 'Jordon :3', 'Nathaniel Marsh, Eco Officer']

# printing a list
print(students)

# get length of a list
print(len(students))

# adding to a list
students.append('Edgars from the other group') # adds to the end of a list (append adds to the end)
print (students)
# inserting, i.e adding at a specific index
students.insert(2, 'the birthday boy Jack')
print (students)
# remove from a list
students.insert(2, 'Chloe.')
print (students)
students.remove('Chloe.')
print (students)
# reverse order of list
students.reverse()
print (students)

# sorting - 2 types
# 1. permanent sort
# change the order of our list
students = ['Edgars', 'Jordon', 'Amy', 'Conor', 'Nathan', 'Aoife'] # NOT in alphabetical order
print (f'Unsorted list: {students}')
# sort the list
students.sort()
print (f'Sorted list: {students}')
# 2. temporary sort
students = ['Edgars', 'Jordon', 'Amy', 'Conor', 'Nathan', 'Aoife']
print (f'Unsorted list: {students}')
print (f'Sorted list: {sorted(students)}') 
print (f'Original list is unchanged: {students}')
 