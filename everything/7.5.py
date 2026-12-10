t = 0
while t < 3:
    age = int(input("Enter your age: "))
    if 0 <= age <= 120:
        print("Your age is", age)
        break
    print("Try again")
    t += 1
if t == 3:
    print("Giving up")
