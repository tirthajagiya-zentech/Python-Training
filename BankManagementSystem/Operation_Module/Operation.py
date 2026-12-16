from Account_Module.Account import Account


def open_account(self, name, account_number, password, amount):
    new_account = Account(name, account_number, password, amount)
    self.accounts.append(new_account)
    
def get_account(self, account_number):
    for account in self.accounts:
        if account.account_number == account_number:
            return account
    else : 
        print("Account not found.")
        print("----------------------------------------------")
        return None

def check_balance(self, account_number):
    account = self.get_account(account_number)
    if account:
        print(f"your current balance : {account.amount}")
        print("----------------------------------------------")
    
def show_transaction_history(self, account_number):
    account = self.get_account(account_number)
    if account:
        if len(account.transaction) == 0:
            print("No transaction history available.")
            print("----------------------------------------------")
        else:
            print("your all transaction details is : ")
            print("----------------------------------------------")
            for transaction in account.transaction:
                print(transaction)
                print("----------------------------------------------")

def display_account_info(self, account_number):
    account = self.get_account(account_number)
    if account:
        print(f"name is {account.name}")
        print(f"account number is {account.account_number}")
        print(f"password is {account.password}")
        print(f"current balance is {account.amount}")
        print("----------------------------------------------")
def close_account(self, account_number):
    for account in self.accounts:
        if account.account_number == account_number:
            account.is_deleted = True
            break
    else :
        print("Account not found.")
        print("----------------------------------------------")

def deposit(self, account_number, amount):
    account = self.get_account(account_number)
    if account:
        account.amount += amount
        account.transaction.append(f"Deposited amount: {amount}")
        print(f"deposit amount {amount} in your account {account_number}")
            
def withdraw(self, account_number, amount):
    account = self.get_account(account_number)
    if account:
        if account.amount >= amount:
            account.amount -= amount
            account.transaction.append(f"Withdraw ammount: {amount}")
            print(f"withdraw amount {amount} from your account {account_number}")
        else:
            print("Not balance availanle to withdraw.")
            print("----------------------------------------------")
                
def transfer(self, account_number_1, account_number_2, amount):
    account_1 = self.get_account(account_number_1)
    account_2 = self.get_account(account_number_2)
    if account_1 and account_2:
        if account_1.amount >= amount:
            account_1.amount -= amount
            account_2.amount += amount
            account_1.transaction.append(f"transfer from: {amount} to {account_number_2}")
            account_2.transaction.append(f"recevied: {amount} from {account_number_1}")
        else:
            print("Balance is not avalibale to transer in another account.")
            print("----------------------------------------------")
# {loan_id, amount, rate, time_in_year}     
def generate_loan(self,loan_id, account_number, amount, rate, time_in_year):
    account = self.get_account(account_number)
    if account:
        if self.total_amount > amount: 
            account.loans.append({
                "loan_id":loan_id,
                "amount":amount,
                "rate":rate,
                "time_in_year":time_in_year,
                "total_amount_with_emi" : amount + ((amount*(rate*time_in_year))/100),
                # "monthly_emi": (amount + ((amount*rate)/100))/(time_in_year*12)
                "monthly_emi": (int)((amount + ((int)(amount*(rate*time_in_year))/100))/(time_in_year*12)) + 1,
                "paid_amount":0,
                "pending_amount":amount + ((amount*(rate*time_in_year))/100),
            })
            print("Your Loan is generated")
            print("----------------------------------------------")
            account.amount += amount
            self.total_amount += amount
        else:
            print("Not that much amount available for loan")
            print("----------------------------------------------")
        
def pay_emi_of_loan(self, account_number, loan_id, amount):
    account = self.get_account(account_number)
    if account:
        if len(account.loans)>0:
            if account.amount > amount:
                for loan in account.loans:
                    if loan["loan_id"]==loan_id:
                        if loan["pending_amount"]>0 :
                            if loan["monthly_emi"] > loan["pending_amount"]:
                                amount = loan["pending_amount"]
                            loan["paid_amount"]+=amount
                            loan["pending_amount"]-=amount
                            account.amount -= amount
                            print(f"Your monthly emi amount is {amount}, is dedected from your account")
                            print("----------------------------------------------")
                            break
                        else:
                            print(f"Loan ID : {loan["loan_id"]}, is already paid")
            else: 
                print("amount is not available into your account")
        else:
            print("Not any loan available for pay")
            
def check_loan_status(self, account_number, loan_id):
    account = self.get_account(account_number)
    if account:
        for loan in account.loans:
            if loan["loan_id"]==loan_id:
                print(f"Loan ID : {loan["loan_id"]}, \nTotal Amount : {loan["amount"]},\nRate:{loan["rate"]},\nTotal Years :{loan["time_in_year"]}, \nTotal Amount With Emi:{loan["total_amount_with_emi"]}, \nMonthly EMI :{loan["monthly_emi"]}, \nPaid Amount : {loan["paid_amount"]}, \nPending Amount : {loan["pending_amount"]}")
                print("----------------------------------------------")
                break
        else:
            print("No Such Loan Found")
            print("----------------------------------------------")
            
def get_loan_details(self, account_number):
    account = self.get_account(account_number)
    if account:
        if len(account.loans)>0:
            print("Your All Loans are show below: ")
            print("----------------------------------------------")
            for loan in account.loans:
                print(f"Loan ID : {loan["loan_id"]}, \nTotal Amount : {loan["amount"]},\nRate:{loan["rate"]},\nTotal Years :{loan["time_in_year"]}, \nTotal Amount With Emi:{loan["total_amount_with_emi"]}, \nMonthly EMI :{loan["monthly_emi"]}, \nPaid Amount : {loan["paid_amount"]}, \nPending Amount : {loan["pending_amount"]}")
                print("----------------------------------------------")
        else:
            print("No any loan available")
            print("----------------------------------------------")
def any_loan_available_in_account(self, account_number):
    account = self.get_account(account_number)
    if len(account.loans)>0:
        return True
    else:
        return False