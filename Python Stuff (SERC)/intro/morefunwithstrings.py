# morefunwithstrings.py
# some more fun with strings

phrase = "The quick brown fox jumps over the lazy dog"

# get length
print (len(phrase))

# make it upper-case
print (phrase.upper())

# make it lower-case
print (phrase.lower())

# make string title-case - capitlises first letter of every word
print (phrase.title())

# swap case - inverts the casing of the text
print (phrase.swapcase())

# change our phrase
new_phrase = "     The quick brown fox jumps over the lazy dog       "
print(f'---{new_phrase.lstrip()}---') #removes white space from the left
print(f'---{new_phrase.rstrip()}---') #removes white space from the right
print(f'---{new_phrase.strip()}---') #removes white space from both sides

print (phrase.ljust(30, '*'))
print (phrase.rjust(30, '*')) # creates white space, can fill with specified char "*"
print (phrase.center(30, '*')) # centers text

# replacing values in strings
print (phrase.replace('fox', 'kitten'))

# search position in string
search = 'jumps'
print (phrase.find(search))
# try this
# change search to 'leaps'
# try phrase.find(search) - prints '-1' if it's not there
# try phrase.index(search) - throws an exception
search = 'leaps'
print (phrase.find(search))

# change our search parameter again
search = 'the'
print(phrase.lower().find(search)) # returns the first location of a search

# try this
# print(phrase.lower().rfind(search))
print(phrase.lower().rfind(search)) # returns the last location of a search

# repeats string
phrase = "very "
print(phrase * 5, 'hot')

#revisiting string indexing
phrase = "The quick brown fox jumps over the lazy dog"
print(phrase[4:9]) # prints a substring (what's inbetween the two specified index positions)
print(phrase[10:15])