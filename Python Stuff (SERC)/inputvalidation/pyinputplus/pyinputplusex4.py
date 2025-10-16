# pyinputplusex4.py
# allowing blank values for input 

import pyinputplus as pyip

response = pyip.inputInt(prompt="Please enter a number: ", blank=True)
print(f"You entered {response}!")