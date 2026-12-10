import random
secret = random.randint(1, 100)
t = 0
while True:
    guess = int(input("Guess: "))
    if guess < 1 or guess > 100:
        print("Enter a number from 1 to 100")
        continue
    t += 1
    if guess < secret:
        print("higher")
    elif guess > secret:
        print("lower")
    else:
        print("Correct!")
        print("Tries:", t)
        break