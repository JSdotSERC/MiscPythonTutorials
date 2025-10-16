#logicerror1.py

#create a list of numbers
numbers = [10, 20, 30, 40, 50]
total = 0

#calculate sum of numbers
#total = sum(numbers)

#or use a for-loop
for number in numbers:
    total += number
    
#get the average of numbers
average = total/len(numbers) #- 1

#output
print(f'Average is {average}!') 