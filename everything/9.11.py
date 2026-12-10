low = 1
high = 100
g = 0

while low <= high:
    guess = (low + high) // 2
    g += 1

    answer = input("Is it " + str(guess) + "? (h/l/y): ")

    if answer == "y":
        print("Correct!")
        print("Tries used:", g)
        break
    elif answer == "h":
        low = guess + 1
    elif answer == "l":
        high = guess - 1

    if low > high:
        print("You cheated!")
        break
else:
    print("You cheated!")