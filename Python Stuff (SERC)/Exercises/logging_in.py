#loggingin.py
import bcrypt as bc
import pyinputplus as pyip
pwd = ""
hashed_pwd = ""
enc = 'utf8'
username = ""
################################################### - getting user's names
full_name = input ("Please enter your full name: ")
name_break = full_name.find(" ")
first_name = full_name[0:full_name.find(" ")]
surname = full_name[name_break:]
print(f"\nWelcome {full_name}!\n")
################################################### - input instruction print functions
def print_username_rules():
    print('Username must conform to the following rules:\n')
    print('1.MUST be a MINIMUM of 5 characters')
    print('2.MUST contain AT LEAST ONE number')
    print('3.MUST be lowercase')
    print('4.MUST NOT contain spaces, or non-alphanumeric characters')
    print('5.MUST NOT contain your complete first name or last name')
def print_password_rules():
    print('Password must conform to the following rules:\n')
    print('1.MUST be a MINIMUM of 8 characters and a MAXIMUM of 15')
    print('2.MUST contain AT LEAST ONE number')
    print('3.MUST be a mixture of UPPERCASE and lowercase characters')
    print('4.MUST contain AT LEAST ONE non-alphanumeric character')
    print('5.MUST NOT contain spaces')
    print('6.MUST NOT contain your complete first name or last name')
################################################### - menu functions
def set_user():
    global username
    while not username_valid(username):
        print_username_rules()
        username = input('\nPlease choose a suitable username: ')
        if not username_valid(username):
            print('Invalid username.\n')
            set_user()
        else:
            print('Username accepted.\n')
            main_menu()
def set_pwd():
    global pwd, hashed_pwd, enc
    print_password_rules()
    pwd = input('\nPlease choose a suitable password: ')
    if not password_valid(pwd):
        print(f'Invalid password.\n')
    else:
        check_pwd = input('Re-enter password:')
        if pwd != check_pwd:
            print("Passwords do not match!")
            set_pwd()
        else:
            if not password_valid(pwd):
                print(f'Invalid password.\n')
            else:
                enc_pwd = pwd.encode(enc)
                salt = bc.gensalt()
                hashed_pwd = bc.hashpw(enc_pwd, salt)
                print(f'Password accepted.\n')
                main_menu()          
def login():
    global pwd, username
    if username != "" and pwd != "":
       login_user = input("\nUsername: ")
       login_pwd = input("Password: ") 
       if username == login_user and check_pwd(login_pwd):
           print(f"\nWelcome, {username}!\n")
       else:
           print("\nINCORRECT USERNAME OR PASSWORD")
           login()
    else:
        print("\nNo login created. Please first create a username AND password.")
        main_menu()
def reset_pwd():
    global pwd
    if pwd != "":
        verify_reset = input("\nPlease enter your password: ")
        if check_pwd(verify_reset):
            set_pwd()
        else:
            print("Incorrect password\n")
            reset_pwd()
    else:
        print("\nNo password set. Please first create a password using option 1 in the menu.")
        main_menu()
################################################### - validation and checks
def username_valid(username):
    return ((len(username) >= 5)
            and contains_digit(username)
            and (not contains_upper(username))
            and (not contains_spaces(username))
            and (not contains_special(username))
            and (not contains_full_names(username)))
def password_valid(pwd):
    return ((password_length_valid(pwd))
            and contains_digit(pwd)
            and contains_upper(pwd)
            and contains_lower(pwd)
            and (not contains_spaces(pwd))
            and contains_special(pwd)
            and (not contains_full_names(pwd)))
def contains_special(input_string):
    # Character list of all possible special characters
    # NOTE - this is not a complete list as it
    # DOESN'T include foreign language characters!
    found = False
    characters = ['`', '¬', '¦', '!', '"', '£', '$',
                  '%', '^', '&', '*', '(', ')', '-', '_',
                  '+', '=', '{', '}', '[', ']', ':', ';',
                  '@', '\'', '~', '#', '|', '\\', '<', '>',
                  ',', '.', '?', '/']

    # Iteration of the character array using a foreach
    for c in characters:
        # Checking to see if input string contains
        # any of the special characters
        if c in input_string:
            found = True
            break
    return found
def password_length_valid(pw):
    # Return true if length between 8 and 15 characters
    return 8 <= len(pw) <= 15
def contains_full_names(input_string):
    # Input must not contain full first or last names
    global first_name, surname
    return (first_name.lower() in input_string.lower()
            or surname.lower() in input_string.lower())
def contains_spaces(input_string):
    # Input contains spaces
    return " " in input_string
def contains_upper(input_string):
    # Input contains an uppercase character
    found = False
    for c in input_string:
        if c.isupper():
            found = True
    return found
def contains_lower(input_string):
    # Input contains a lowercase character
    found = False
    for c in input_string:
        if c.islower():
            found = True
    return found
def contains_digit(input_string):
    # Input contains a digit
    found = False
    for c in input_string:
        if c.isdigit():
            found = True
    return found
def check_pwd(p):
    global pwd, hashed_pwd, enc
    #encode input password
    enc_p = p.encode(enc)    
    #use bcyrpt to check if the passwords match
    return bc.checkpw(enc_p, hashed_pwd)         
################################################### - menu function
def main_menu():
    print("ADMIN LOGIN SYSTEM\n")
    print("1. Create a username")
    print("2. Create a password")
    print("3. Reset password")
    print("4. Login")
    print("5. Exit\n\n")
    
    user_choice = input("Please choose an option: ")
    if (user_choice.isalpha()):
        print("Invalid input, please enter a number from 1 to 4.")
        main_menu()
    else:
        if int(user_choice) == 1:
            set_user()
        elif int(user_choice) == 2:
            set_pwd()
        elif int(user_choice) == 3:
            reset_pwd()
        elif int(user_choice) == 4:
            login()
        elif int(user_choice) == 5:
            print("\nSee ya chump!\n")
            raise SystemExit
        else:
            print("Invalid option!")
            main_menu()
################################################### - main
main_menu()