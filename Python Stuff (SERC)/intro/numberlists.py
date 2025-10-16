# numberlists.py
# working with lists of numbers

# creating a custom/user-defined function for average
def listaverage(lst):
    return sum(lst)/len(lst)
    
# list of numbers
numbers = [10, 45, 15, 7, 3, 1, 28, 54]
print(f'List of numbers: {numbers}')

# get the largest number 
print (f'Largest number is: {max(numbers)}')

# get the smallest number 
print (f'Largest number is: {min(numbers)}')

# get the average of the numbers in a list
print(f'Average of numbers: {round(listaverage(numbers),1)}')