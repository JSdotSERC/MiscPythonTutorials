# pyinputexercise1.py
# input must be in between 10 and 50
# replace 'max' and 'min' with 'greaterThan' and 'lessThan'
import pyinputplus as pyip

#response = pyip.inputInt(prompt="Please enter a number: ", min=10, max=50)
#print(f"You entered {response}!")

response = pyip.inputInt(prompt="Please enter a number: ", greaterThan=10, lessThan=50)
print(f"You entered {response}!")