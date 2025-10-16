# pyinputplusex6.py
# setting a timeout

import pyinputplus as pyip

response = pyip.inputInt(prompt="Please enter a number: ", limit=2, timeout=5,)
print(f"You entered {response}!")