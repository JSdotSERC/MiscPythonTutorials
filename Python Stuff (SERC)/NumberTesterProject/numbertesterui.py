#numbertesterui.py

import numbertester as nt 

#variable for storing input
number = 0

#function for user input WITH validation
def getInput():
    global number
    try:
        number = int(input("Please enter a number: "))
    except ValueError:
        print("Invalid input.")
        getInput()
        
#call the getInput() fun
getInput()

#display output
print(f'{number} is {('odd' if nt.isOdd(number) else 'even')}')
