best = 8
games = 0

while True:
    low = 1
    high = 100
    tries = 0

    while low <= high:
        guess = (low + high) // 2
        tries += 1

        answer = input("Is it " + str(guess) + "? (h/l/y): ")

        if answer == "y":
            print("Correct!")
            print("Tries used:", tries)

            games += 1

            if tries < best:
                best = tries

            break
        elif answer == "h":
            low = guess + 1
        elif answer == "l":
            high = guess - 1

    if low > high:
        print("You cheated!")

    again = input("Play again? (y/n): ")

    if again == "n":
        break

if games > 0:
    print("Best:", best, "tries in", games, "games")
else:
    print("No games won.")