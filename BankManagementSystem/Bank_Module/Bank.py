from Operation_Module.Operation import any_loan_available_in_account,open_account, get_account, check_balance, show_transaction_history, display_account_info, close_account, deposit, withdraw, transfer, generate_loan, pay_emi_of_loan, check_loan_status, get_loan_details

class Bank:
    def __init__(self, bank_name, bank_code, total_amount):
        self.bank_name = bank_name
        self.bank_code = bank_code
        self.total_amount = total_amount
        self.accounts = []
    
Bank.open_account = open_account
Bank.get_account = get_account
Bank.check_balance = check_balance
Bank.show_transaction_history = show_transaction_history
Bank.display_account_info = display_account_info
Bank.close_account = close_account
Bank.deposit = deposit
Bank.withdraw = withdraw
Bank.transfer = transfer
Bank.generate_loan = generate_loan
Bank.pay_emi_of_loan = pay_emi_of_loan
Bank.check_loan_status = check_loan_status
Bank.get_loan_details = get_loan_details
Bank.any_loan_available_in_account = any_loan_available_in_account