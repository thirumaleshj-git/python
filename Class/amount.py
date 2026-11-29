class PaymentMethod:
    def __init__(self, amount):
        self.amount=amount
        
    def print_receipt(self):
        print("Receipt: The Total bill amount is  rs", self.amount)
        
class CashPayment(PaymentMethod):
    def __init__(self, amount, cash_given):
       super().__init__ (amount)
       
       self.cash_given= cash_given
        

    def calculate_change(self):
        
        change= self.cash_given - self.amount
        print("Cash given:",self.cash_given)
        print("Return change:", change)
        
class CardPayment(PaymentMethod):

    def __init__(self, amount, card_number_last4):
        super().__init__(amount)
        self.card_number_last4 = card_number_last4
        

    def swipe_card(self):
        print("swipe processing")
        
cash_order = CashPayment(amount=450, cash_given=500)
cash_order.print_receipt()
cash_order.calculate_change()












