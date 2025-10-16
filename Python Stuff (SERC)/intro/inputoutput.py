# inputoutput.py
# working with inputs and outputs in python

# variable for user's name
name = input ("What is your name?: ")
# three ways to print out a greeting
# method 1
print ("Good morning " + name + ", nice to meet you!")
# method 2
print ("Good morning ", name, ", nice to meet you!", sep = "") # "sep defines the seperator between outputs, set to "" to remove spaces"
# method 3
print(f"Good morning {name}, nice to meet you", end="!")