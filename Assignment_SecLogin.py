def validate_login(username, password):

    #validation 1: Username must be at least 5 characters
    if len(username) < 5:
        print("Error: Username must be at least 5 characters")
        return False
    #validation 2: Password must be at least 8 characters
    if len(password) < 8:
        print("Error: Password must be at least 8 characters")
        return False
    #validation 3: Password must contain at least one digit
    #assume no digit until we find one
    has_digit = False
    has_upper = False
    has_special = False
    for char in password:
        if char.isdigit():
            has_digit = True
        #Additional checks for uppercase and special characters
        if char.isupper():
            has_upper = True
        if not char.isalnum():
            has_special = True
        #no break statement is used here, we want to check all characters for all conditions
        #below check - is inside of above for loop, we can break early if all conditions are met
        if has_digit and has_upper and has_special:
            print(f"Conditions met at character: {char}")
            break
    #below condition - is outside of above for loop
    if not has_digit:
        print("Error: Password must contain at least one digit")
        return False
    if not has_upper:
        print("Error: Password must contain at least one uppercase letter")
        return False
    if not has_special:
        print("Error: Password must contain at least one special character")
        return False
        
    print ("Login successful")
    return True
        
        
username_input = input("Enter username: ")
password_input = input("Enter password: ")

result =validate_login(username_input, password_input)
print ("Return:", result)

r"""SAMPLE OUTPUT:
C:\Users\Admin\Documents\Python_Practice>py Assignment_SecLogin.py
Enter username: bindu_priya
Enter password: 123@Relearn
Conditions met at character: R
Login successful
Return: True
"""