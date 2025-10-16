#exceptionhandlingex2.py

#handling ZeroDivisionError in exceptionhandlingex1.py using a try block
num1 = int(input('Please enter a number: '))
num2 = int(input('Please enter a divisor number: '))
try:
   result = num1 / num2
   print(f'{num1} divided by {num2} is {result}!')
except:
    #if we get a division by 0, the code will still run
    print('Error during calculation, please try again.')
        