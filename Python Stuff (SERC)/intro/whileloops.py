# whileloops.py
# 1. ask user to enter a number 
# 2. continue until '=' is entered
# 3. total up the numbers

#blank list
numbers = []
#Loop control-variable
continue_loop = True

while continue_loop:
    answer = input("Please enter a number (type '=' when finished): ")
    
    # evaluate entered value using if statement 
    if answer == '=':
        continue_loop = False
    elif answer.isnumeric() == False:
        print("Invalid input, please try again!")
    else:
        # if user entered a non-numeric value
        numbers.append(int(answer))

print(f'Total is {sum(numbers)}')