balance = 0.0
transations = []
while True:
    print("Welcome to the Banking System")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. View Transaction History")
    print("5. Exit")
    
    choice = input("Choose an option (1-5): ")
    
    if choice == '1':
        amount = float(input("Enter amount to deposit: "))
        balance += amount
        transations.append(f"Deposited: ${amount:.2f}")
        print(f"${amount:.2f} deposited successfully.")
        
    elif choice == '2':
        amount = float(input("Enter amount to withdraw: "))
        if amount > balance:
            print("Insufficient funds.")
        else:
            balance -= amount
            transations.append(f"Withdrew: ${amount:.2f}")
            print(f"${amount:.2f} withdrawn successfully.")
            
    elif choice == '3':
        print(f"Current Balance: ${balance:.2f}")
        
    elif choice == '4':
        print("Transaction History:")
        for transaction in transations:
            print(transaction)
    elif choice == '5':
        print("Thank you for using the Banking System. Goodbye!")
        break 
    else :
        print("Invalid choice. Please try again.")