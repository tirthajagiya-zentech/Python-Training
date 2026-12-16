class color:
    PURPLE = '\033[95m'
    BOLD = '\033[1m'
    END = '\033[0m'
    WARNING = '\033[93m'

def amount_validation(amount):
    if not amount.isdigit():
        print(color.WARNING + "please enter only number" + color.END)
        print("----------------------------------------------")
        return False
    elif int(amount) <= 0:
        print(color.WARNING + "please enter amount greater than 0" + color.END)
        print("----------------------------------------------")
        return False
    elif int(amount)>1000000000:
        print(color.WARNING + "please enter small amount(less than 100cr.)" + color.END)
        print("----------------------------------------------")
        return False
    else:
        return True
    
def account_number_validation(account_number):
    if len(str(account_number)) == 5:
        for i in str(account_number):
            if not i.isdigit():
                print(color.WARNING + "acconut num is not valid, enter again 5 digit num" + color.END)
                print("----------------------------------------------")
                return False
        else :
            return True
    else :
        print(color.WARNING + "enter 5 digti num" + color.END)
        print("----------------------------------------------")
        return False

def password_validation(password):
    is_valid = True
    if len(password) < 6 or len(password) > 16:
        print(color.WARNING + "enter only 6-16 char password" + color.END)
        is_valid = False
    if password.split() and len(password.split()) > 1:
        print(color.WARNING + "set password without any space" + color.END)
        is_valid = False
    if not any(char.isdigit() for char in password):
        print(color.WARNING + "enter minimum one numb in passward" + color.END)
        is_valid = False
    if not any(char.isupper() for char in password):
        print(color.WARNING + "enter minimum one uperrcase char in passward" + color.END)
        is_valid = False
    if not any(char.islower() for char in password):
        print(color.WARNING + "enter minimum one lowerrcase in passward" + color.END)
        is_valid = False
    is_special_char = False
    for i in password:
        if i=="!" or i=="@" or i=="$" or i=="%" or i=="^" or i=="&" or i=="*" or i=="+" or i=="#":
            is_special_char = True
    
    if not is_special_char:
        print(color.WARNING + "enter minimum one special charachter like : ! @ $ % ^ & * + #" + color.END)
        is_valid = False
    if not is_valid:
        print("----------------------------------------------")
        return False
    return True

def name_validation(name):
    if len(name) < 3 or len(name) > 16:
        print(color.WARNING + "name is not valid,enter 3-16 char" + color.END)
        print("----------------------------------------------")
        return False
    elif not all(char.isalpha() for char in name):
        print(color.WARNING + "enter only alphabet" + color.END)
        print("----------------------------------------------")
        return False
    else:
        return True
    
def year_validation(year):
    if not year.isdigit():
        print(color.WARNING + "please enter only number" + color.END)
        print("----------------------------------------------")
        return False   
    elif int(year) <=0 or int(year) > 10:
        print("Year only 1-10 allow at this time")
        print("----------------------------------------------")
        return False
    else :
        return True
    
def loan_id_validation(loan_id):
    if len(str(loan_id)) == 3:
        for i in str(loan_id):
            if not i.isdigit():
                print("Loan id is not Valid")
                print("----------------------------------------------")
                return False
        else:
            return True
    else:
        print("enter loan id with 3 digit")
        print("----------------------------------------------")
        return False