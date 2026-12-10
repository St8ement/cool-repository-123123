X = int(input('input number: '))
if X == 67:
    print('yay')
elif X > 67:
    while X > 67:
        X -= 1
        print(X)
elif X < 67:
    while X < 67:
        X += 1
        print(X)
print('now its',X)