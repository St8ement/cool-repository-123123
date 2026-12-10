n = int(input('number >= 2: '))
w = 0
for d in range(2,n):
    if n % d == 0:
        w = d
        break
if w == 0:
    print(f'{n} is a prime number')
else:
    print(f'{n} is not a prime number - divisible by {d}')