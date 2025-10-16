#hashing_intro.py
#an intro to hashing with bcrypt
import bcrypt as bc

#read in a password
password = input("Please choose a password for hashing: ")
print("Password stored!")

#bcrypt cannot take a plain text input, must be encyrpted

#encode password using utf-8 encoding
password_utf8 = password.encode('utf8')

#generate a salt for use during hashing - introduces a random element into the password to make the hash more secure
salt = bc.gensalt()

#output these vars
print(f"Password: {password}")
print(f"Password utf8: {password_utf8}")
print(f"Salt: {salt}")

#hash password
hashed_pw = bc.hashpw(password_utf8, salt)
print(f"Hashed password: {hashed_pw}")

#create a wrong password
wrong_password = "ellomatefancylettinmein?"
#encode the wrong password
wrong_password_utf8 = wrong_password.encode('utf8')


#password checking - used to see if a password matches its hash
if bc.checkpw(password_utf8, hashed_pw):
    print("Passwords match!")
else:
    print("Passwords do not match!")
