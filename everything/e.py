balance = 1000
pin = "1234"
wrong = 0

while wrong < 3:
    answer = input("Enter PIN: ")
    if answer == pin:
        break
    wrong += 1
    print("Wrong PIN")

if wrong == 3:
    print("Card blocked")
else:
    operations = 0
    
    for i in range(3):
        print("\n1 - Balance")
        print("2 - Withdraw")
        print("3 - Deposit")
        print("0 - Exit")
        choice = input("Choose: ")
        
        if choice == "1":
            print("Balance:", balance)
        elif choice == "2":
            amount = int(input("Withdraw: "))
            if amount % 100 != 0:
                print("Must be a multiple of 100")
                continue
            if amount > 500:
                print("Maximum is 500")
                continue
            if amount > balance:
                print("Not enough money")
                continue
            balance -= amount
            operations += 1
        elif choice == "3":
            amount = int(input("Deposit: "))
            balance += amount
            operations += 1
        elif choice == "0":
            break
        else:
            print("Unknown option")
            
    print("\nOperations:", operations, "Final balance:", balance)