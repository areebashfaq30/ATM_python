pin = 1234
balance = 1000
enter_pin = int(input("Enter a pin:"))
if enter_pin == pin:
    print("PIN is correct.Welcom to the ATM")
    while True:
        print("\n --ATM Menue--")
        print("\n 1.Check Balance")
        print("\n 2.Deposit Money")
        print("\n 3.Withdraw Money")
        print("\n 4.Exit")
        choice =int(input("Enter Your Choice"))
        if choice == 1:
            print("Your Current Balance is:",balance)
        elif choice == 2:
            amount = int(input("Enter amount to deposite:"))
            balance=balance + amount
            print("Deposite Successfuul")
            print("\n New balance is:",balance)
        elif choice == 3:
            amount = int(input("Enter the Amount to withdraw"))
            if amount<=balance:
                balance= balance - amount
                print("withdraw successful")
                print("\n New BAlance is:",balance)
            else:
                print("Insufficent Balance!")    
        elif choice == 4:
            print("Thank you for using ATM ")  
            break
        else:
            print("Invalid Choice.Please Try Again.")  
else:
    print("Wrong PIN")            

