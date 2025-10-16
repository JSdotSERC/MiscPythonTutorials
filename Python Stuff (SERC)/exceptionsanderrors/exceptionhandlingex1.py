#exceptionhandlingex1.py

#handling a divide by 0 error in python
num1 = int(input('Please enter a number: '))
num2 = int(input('Please enter a divisor number: ')) #program will crash if this is 0
result = num1 / num2

#output
print(f'{num1} divided by {num2} is {result}!')

#resolve ZeroDivisionError by using a try block - see: exceptionhandlingex2.py