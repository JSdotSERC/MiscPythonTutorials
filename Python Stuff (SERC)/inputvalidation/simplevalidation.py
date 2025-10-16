# simplevalidation.py
# demo of simple input validation in python

#valid_input = False
while True: 
#while valid_input == False:
    age = input("Please enter your age: ")
    try:
        age = int(age) # try parsing  age to an int
    except:
        print("Please enter your age as a whole number!")
        continue
    if age < 1:
        print("Please enter a positive number!")
        continue
    elif age > 125:
        print("Please enter a realistic value!")
        continue
    break
    #valid_input = True
print(f'Your age is {age}!')