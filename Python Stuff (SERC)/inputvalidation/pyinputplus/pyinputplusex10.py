# pyinputplusex10.py
# using custom input validation functions

import pyinputplus as pyip

#define our custom function
def addsUpToTen(numbers):
    numbersList = list(numbers)
    for i, digit in enumerate(numbersList):
        numbersList[i] = int(digit)
    if sum(numbersList) != 10:
        raise Exception("The digits must add up to 10, not %s." %sum(numbersList))
    return int(numbers) # returns an int form of numbers

response = pyip.inputCustom(customValidationFunc=addsUpToTen, prompt="Please enter numbers that add up to 10: ")
print(response)