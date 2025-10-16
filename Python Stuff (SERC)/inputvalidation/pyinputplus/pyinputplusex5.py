# pyinputplusex5.py
# limiting the number of incorrect inputs

import pyinputplus as pyip

#response = pyip.inputInt(prompt="Please enter a number: ", limit=2) # throws an exception
# the code below will work - sort of!
#try:
#    response = pyip.inputInt(prompt="Please enter a number: ", limit=2)
#except:
#    print("Too many invalid inputs")
# or - we can use 'default'
response = pyip.inputInt(prompt="Please enter a number: ", limit=2, default="N/A")
print(f"You entered {response}!")