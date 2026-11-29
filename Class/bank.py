class Ewallet: 
    def __init__(self, name, balance): 
        self.name = name 
        self.balance = balance 
        
    def add_fund(self, amount): 
        self.balance = self.balance + amount 
        print("Amount credited !!!") 
        print("Your current balance is", self.balance)
        
    def withdraw_fund(self, amount):
        if amount > self.balance:    
            print("Insufficient balance!! Cannot withdraw", amount) 
        else: 
            self.balance = self.balance - amount 
            print("Amount debited") 
            print("Your current balance is", self.balance)


user = Ewallet("Muthupandi", 10000) 
user.add_fund(2000)     
user.withdraw_fund(3000) 
