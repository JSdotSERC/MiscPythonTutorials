# pyinputplusex9.py
# mixing allowing and blocking regexes

import pyinputplus as pyip

response = pyip.inputStr(prompt="Please enter a string: ", allowRegexes=[r'caterpillar', r'category'], blockRegexes=[r'cat']) 
#block will block any input containing the regex, but allow will override blocks
print(f"You entered {response}!")