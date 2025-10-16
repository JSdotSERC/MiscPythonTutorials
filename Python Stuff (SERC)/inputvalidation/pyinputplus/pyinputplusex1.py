# pyinputplusex1.py
# first example using pyinputplus

import pyinputplus as pyip

print("Please enter a whole number: ")
response = pyip.inputInt() #inputNum will accept whole AND decimal numbers / inputInt will ONLY accept a whole number / inputFloat will accept any number and convert into a float
print(f"You entered {response} lol!")