#login_system.py
import bcrypt as bc

# a simple login system using bcrypt for password hashing

#create login variables
pwd = ""
hashed_pwd = ""
#encoding
enc = 'utf8'
###############
def set_pw():
    global pwd, hashed_pwd, enc #specify that these are the global vars
    pwd = input("\nPlease enter a password: ")
    validated_pwd = input("Check password: ")
    if pwd == validated_pwd:
        print("Passwords match!")
        enc_pwd = pwd.encode(enc)
        salt = bc.gensalt()
        hashed_pwd = bc.hashpw(enc_pwd, salt)
        print("\nPassword accepted.")    
        main_menu()
    else:
        print("Passwords do not match!")
        set_pw()   
    
def reset_pw():
    global pwd
    if pwd != "":
        reset = input("\nPlease enter your password: ")
        if check_pw(reset):
            #passwords match
            set_pw()
        else:
            print("Incorrect password\n")
            reset_pw()
    else:
        print("\nNo password set. Please first create a password using option 1 in the menu.")
        main_menu()
        
def check_pw(p):
    global pwd, hashed_pwd, enc
    #encode input password
    enc_p = p.encode(enc)    
    #use bcyrpt to check if the passwords match
    return bc.checkpw(enc_p, hashed_pwd)
    
def login():
    global pwd
    if pwd != "":
       login_pw = input("\nPassword: ") 
       if check_pw(login_pw):
           print("\nWelcome, User!\n")
       else:
           print("\nINCORRECT PASSWORD")
           login()
    else:
        print("\nNo password set. Please first create a password using option 1 in the menu.")
        main_menu()

###############
#define a function for showing a menu
def main_menu():
    print("ADMIN LOGIN SYSTEM\n")
    print("1. Set password")
    print("2. Reset password")
    print("3. Login")
    print("4. Exit\n\n")
    
    user_choice = input("Please choose an option: ")
    if (user_choice.isalpha()):
        print("Invalid input, please enter a number from 1 to 4.")
        main_menu()
    else:
        if int(user_choice) == 1:
            set_pw()
        elif int(user_choice) == 2:
            reset_pw
        elif int(user_choice) == 3:
            login()
        elif int(user_choice) == 4:
            print("\nSee ya chump!\n")
            raise SystemExit
        else:
            print("Invalid option!")
            main_menu()
    
main_menu()

