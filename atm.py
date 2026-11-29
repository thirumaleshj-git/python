balance = int(input("Enter initial balance: "))


while True:
    print("\nCurrent Balance: ",balance)
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Exit")
    
    choice = input("Choose: ")
    
    if choice == '1':
        
        amount = int(input("Enter amount: "))
        balance += amount
        print("Balance:",balance)
        
    elif choice == '2':
        
        amount = int(input("Enter amount: "))
        if amount <= balance:
            balance -= amount
            print("Balance:",balance)
        else:
            print("Insufficient funds!")
            print("Balance: ",balance)
            
    elif choice == '3':
        
        print("Thank you for using our Bank. Goodbye!")
        break
        
    else:
        print("Invalid choice. Please select 1, 2, or 3.")
