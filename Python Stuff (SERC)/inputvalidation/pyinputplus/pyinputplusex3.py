# pyinputplusex3.py
# additional functions of pyinputplus - max, min, greaterThan, lessThan

import pyinputplus as pyip

# specifying a min/max value for an input
response = pyip.inputInt(prompt="Please enter a number: ", min=1)
print(f"You entered {response}!")
response = pyip.inputInt(prompt="Please enter a number: ", max=10)
print(f"You entered {response}!")
# use max=x for a max input value & min=x for min input value / both can be used in same line