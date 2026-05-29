class BankAccount :
    bank_name = "Python Bank"
    interest_rate = 0.05
    def __init__(self, account_holder, balance = 0):
        self.account_holder = account_holder
        self.balance = balance
        self.account_number = self.generate_account_number()
        
    def deposit (self, amount) :
        self.balance += amount
        return f"Deposite ${amount}. New balance : ${self.balance}"
    
    def withdraw(self, amount) :
        if amount <= self.balance :
            self.balance -= amount
            return f"Withdraw ${amount}. New balance : ${self.balance}"
        return "Insufficient funds"
    
    @classmethod
    def set_interest_rate(cls, new_rate) :
        cls.interest_rate = new_rate
        return f"Interest rate change to {new_rate*100}%"
    
    @staticmethod
    def generate_account_number() :
        import uuid
        return str(uuid.uuid4())[:8]
    
    @staticmethod
    def validate_amount(amount) :
        return amount > 0
    
account1 = BankAccount("Snoopy")
account2 = BankAccount("Lida", 1000)

print(account1.deposit(500))
print(BankAccount.set_interest_rate(0.06))
print(BankAccount.validate_amount(100))