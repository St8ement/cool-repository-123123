total = 0

while True:
    print("1 - Add")
    print("2 - Show total")
    print("3 - Reset")
    print("0 - Exit")
    choice = input("Choose: ")
    if choice == "1":
        number = int(input("Number: "))
        total += number
    elif choice == "2":
        print(total)
    elif choice == "3":
        total = 0
    elif choice == "0":
        break
    else:
        print("Unknown option")