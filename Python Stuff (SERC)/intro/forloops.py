# forloops.py
# we can use a for-loop to iterate a list

fruits = ['Apple', 'Banana', 'Kiwi', 'Tomato', 'Orange']
for fruit in fruits:
    print(fruit)
    
# we can also use a number range
# the below is a number range
my_range = range(1,11) # creates a range from 1 to 10
# you can't print a range
# you can use it with a for-loop
for x in my_range:
    print(x)
# you can put it in a list
one_to_ten = list(my_range)
print (one_to_ten)