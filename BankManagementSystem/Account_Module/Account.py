class Account:
    def __init__(self,name, account_number, password,amount):
        self.name = name
        self.account_number = account_number
        self.password = password
        self.amount = amount
        self.transaction = []
        self.is_deleted = False
        self.loans = []