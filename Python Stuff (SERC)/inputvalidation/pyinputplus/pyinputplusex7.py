# pyinputplusex7.py


import pyinputplus as pyip

response = pyip.inputInt(prompt="Please enter a value: ", allowRegexes=[r'(I|V|X|L|C|D|M)+' , r'zero']) # allows inputNum to accept roman numerals, only in uppercase
print(f"You entered {response}!")