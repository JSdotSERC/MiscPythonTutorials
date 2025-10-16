# pyinputplusex8.py
# blocking inputs using pyinputplus regexes

import pyinputplus as pyip

response = pyip.inputInt(prompt="Please enter a value: ", blockRegexes=[r'[02468]$']) # blocks input of even numbers/anything containing even numbers
print(f"You entered {response}!")