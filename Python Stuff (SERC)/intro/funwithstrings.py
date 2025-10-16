# funwithstrings.py
# let's have some fun with strings

message = """This is a 
multi-line string!"""
print(message)

# strings behaving as listys (which they are)
my_string = "Hello students!"
print (my_string[0])

# try the below
print (my_string[-1]) #gets the last character

# getting the length of a string
print (len(my_string))

# iterate a string with for-loop
for letter in my_string:
    print (letter)
    
# checking if a character or other string exists in a string
search_string = "Student" # IS case-sensitive
print (search_string in my_string) # output will be False

# checking if a character or other string does not exist in a string
search_string_not = "SERC"
print (search_string_not not in my_string) #output will be True
