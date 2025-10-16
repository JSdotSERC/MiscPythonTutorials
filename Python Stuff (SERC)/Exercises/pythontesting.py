# pythontesting.py

import pyinputplus as pyip

response = pyip.inputStr(prompt="Please enter some cheese: ", limit=3, default="Hello!")
print(f"You entered {response}!")