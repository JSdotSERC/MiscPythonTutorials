# stringexercise1.py
# 1
full_name = input ("Enter your full name: ")
print (full_name)
# 2
name_break = full_name.find(" ")
first_name = full_name[0:full_name.find(" ")]
print ("Lovely to meet you ", first_name,"!", sep="")
print ("Lovely to meet you ", full_name[0:full_name.find(" ")],"!", sep="") # more efficient way of lines 6-8
# 3
initial = first_name[0:1]
surname = full_name[name_break:]
print(initial, ".", surname, sep = "")
