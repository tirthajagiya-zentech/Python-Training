#Customer -> Add Bank, Remove Bank, Add Customer into Bank(Open Account), Remove Customer From Bank,
#         Deposit and Withdraw money,Transfer Money from one account to another account,
from Bank_Module.Bank import Bank
from Operation_Module.Operation import *
from Validation_Module.Validation import *
# from Operation_Module.Operation import get_account, check_balance, show_transaction_history, display_account_info, close_account, deposit, withdraw, transfer

class color:
    PURPLE = '\033[95m'
    BOLD = '\033[1m'
    END = '\033[0m'
    WARNING = '\033[93m'
   
hdfc = Bank("HDFC Bank", "HDFC001", 10000000)

user_is_login = False
login_account_number = 0
generate_account_number = 10100
generate_loan_id = 100

print("--------------------------------------")
print(color.PURPLE + "Welcome into Bank Management System" + color.END)
print("--------------------------------------")

while True:
    if user_is_login :
        while True:
            account = hdfc.get_account(login_account_number)
            print("---------------------------------")
            print(f"| Hello Dear {account.name}.")
            print(f"| Your account number is {account.account_number}.")
            print("---------------------------------")
            val = input("Enter\n1 for deposit \n2 for withdraw \n3 for transfer \n4 for logout \n5 for exit \n6 for check balance \n7 for transaction \n8 for display your account info \n9 for Take A New Loan \n10 for Pay EMI \n11 for Check Status of Loan \n12 for check loan details: ")
            print("----------------------------------------------")
            if val == "1" or val == "2" or val == "3" or val == "4" or val == "5" or val == "6" or val == "7" or val == "8" or val == "9" or val == "10" or val == "11" or val == "12":
                break
            else:
                print(color.WARNING + "please enter valid input" + color.END)
                print("----------------------------------------------")
        if val == "1":
            while True:
                amount = input("enter amount in number for deposit: | enter 1 for home : ")
                if amount == "1":
                    break
                if amount_validation(amount):
                    break
                else:
                    continue
            hdfc.deposit(login_account_number, int(amount))
            hdfc.total_amount += int(amount)
        elif val == "2":
            while True:
                amount = input("enter amount in number for withdraw: | 1 for home : ")
                if amount == "1":
                    break
                if amount_validation(amount):
                    break
                else:
                    continue
            hdfc.withdraw(login_account_number, int(amount))
            hdfc.total_amount -= int(amount)
        elif val == "3":
            while True:
                account_number_2 = input("Enter another account number for transfer money: | 1 for home : ")
                if account_number_2 == "1":
                    break
                if account_number_validation(account_number_2):
                    if account_number_2 == str(login_account_number):
                        print(color.WARNING + "You cannot transfer to your own account" + color.END)
                        print("----------------------------------------------")
                    elif hdfc.get_account(int(account_number_2)) is None:
                        continue
                    else:
                        break
                else:
                    continue
            while True:
                if account_number_2 == "1":
                    break
                amount = input("enter amount in number for transfer: | 1 for home : ")
                if amount == "1":
                    break
                if amount_validation(amount):
                    break
                else:
                    continue
            if account_number_2 != "1" and amount != "1":
                hdfc.transfer(login_account_number, int(account_number_2), int(amount))
        elif val == "4":
            user_is_login = False
            login_account_number = 0
        elif val == "5":
            break
        elif val == "6":
            hdfc.check_balance(login_account_number)
        elif val == "7":
            hdfc.show_transaction_history(login_account_number)
        elif val == "8":
            hdfc.display_account_info(login_account_number)
        elif val == "9":
            rate = 7
            while True:
                amount = input("Enter loan amonut : | enter 1 for home : ")
                if amount == "1":
                    break
                print("----------------------------------------------")
                if amount_validation(amount):
                    if hdfc.total_amount < int(amount):
                        print(hdfc.total_amount," ", amount)
                        print("Not that much amount available in bank for loan")
                        print("----------------------------------------------")
                        continue
                    else:
                        break
                else: 
                    continue
            while True:
                if amount == "1":
                    break
                time_in_year = input("Enter Loan Time(in year) : | enter x for home : ")
                if time_in_year == "x":
                    break
                print("----------------------------------------------")
                if year_validation(time_in_year):
                    break
                else:
                    continue
            if amount!= "1" and time_in_year != "x":
                hdfc.generate_loan(generate_loan_id, login_account_number, int(amount), int(rate), int(time_in_year))
                hdfc.check_loan_status(login_account_number, generate_loan_id)
                generate_loan_id += 1
        elif val == "10":
            if not hdfc.any_loan_available_in_account(login_account_number):
                print("Not any Loan available")
                print("----------------------------------------------")
            else:
                while True:
                    amount = 0
                    is_loan_id_available = False
                    loan_id = input("enter loan id for you want to pay : | enter 1 for go to home : ")
                    if loan_id == "1":
                        break
                    print("----------------------------------------------")
                    if loan_id_validation(loan_id):
                        account = hdfc.get_account(login_account_number)
                        for loan in account.loans:
                            if loan["loan_id"] == int(loan_id):
                                is_loan_id_available = True
                                amount = loan["monthly_emi"]
                                break
                        else:
                            print("this loan id is not available, try again")
                            print("----------------------------------------------")
                            continue
                    
                        if is_loan_id_available :
                            break
                        else: continue
                    else:
                        continue
                if loan_id != "1":
                    hdfc.pay_emi_of_loan(login_account_number, int(loan_id), amount)                    
        elif val == "11":
            if not hdfc.any_loan_available_in_account(login_account_number):
                print("not any loan available")
                print("----------------------------------------------")
            else:
                is_loan_id_available = False
                while True : 
                    loan_id = input("enter loan id for check loan status : | 1 for go to home : ")
                    if loan_id=="1":
                        break
                    print("----------------------------------------------")                
                    if loan_id_validation(loan_id):
                        account = hdfc.get_account(login_account_number)
                        for loan in account.loans:
                            if loan["loan_id"] == int(loan_id):
                                is_loan_id_available = True
                                break
                        else:
                            print("this loan id is not available, try again")
                            print("----------------------------------------------")
                            continue
                                
                        if is_loan_id_available :
                            break
                        else: continue
                    else:
                        continue
                if loan_id != "1":
                    hdfc.check_loan_status(login_account_number,int(loan_id))
        elif val == "12":
            if not hdfc.any_loan_available_in_account(login_account_number):
                print("not any loan available")
                print("----------------------------------------------")
            else:
                hdfc.get_loan_details(login_account_number)      
        else:
            break
    else : 
        while True:
            val = input("Enter 1 for login | 2 for open new account | 3 for exit : ")
            print("----------------------------------------------")
            if val == "1" or val == "2" or val == "3":
                break
            else:
                print(color.WARNING + "please enter valid input" + color.END)  
                print("----------------------------------------------")
        if val == "1":
            while True:
                acc_num = input("Enter account num of 5 digit | enter 1 for go to home: ")
                print("----------------------------------------------")
                if acc_num=="1":
                    break
                if account_number_validation(acc_num):
                    if hdfc.get_account(int(acc_num)) is not None:
                        break
                    else:
                        continue
                else:
                    continue
            while True:
                if acc_num=="1":
                    break
                password = input("Enter password: | enter 1 for go to home : ")
                if password == "1":
                    break
                print("----------------------------------------------")
                account = hdfc.get_account(int(acc_num))
                if account.password != password:
                    print(color.WARNING + "invalid password" + color.END)
                    print("----------------------------------------------")
                    continue
                else:
                    user_is_login = True
                    login_account_number = int(acc_num)
                    break

        elif val == "2" :
            while True:
                name = input("enter name between 3 to 16 char: | enter 1 for goto home : ").strip()
                if name == "1":
                    break
                print("----------------------------------------------")
                if name_validation(name):
                    break
                else:
                    continue

            while True:
                if name == "1":
                    break
                password = input("enter password between 6 to 16 char/without any space/one number/one uppercase/one lowercase: | 1 for go to the home : ").strip()
                if password == "1":
                    break
                print("----------------------------------------------")
                  
                if password_validation(password):
                    break
                else:
                    continue
            while True:
                if name == "1":
                    break
                if password == "1":
                    break
                amount = input("enter initial amount in number: | 1 for go to home : ")
                if amount == "1":
                    break
                print("----------------------------------------------")                
                if amount_validation(amount):
                    break
                else:
                    continue
            if name != "1" and password != "1" and amount != "1":
                hdfc.open_account(name, generate_account_number, password, int(amount))
                print("Your account is opened")
                print(f"your account number is : {generate_account_number}")
                print("----------------------------------------------")
                generate_account_number += 1
        
        else : 
            break