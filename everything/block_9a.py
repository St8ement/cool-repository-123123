# n = 5
# print('  +', end='')
# for column in range(1, n + 1):
#     print(f'{column:3}', end='')
# print()
# for row in range(1, n + 1):
#     print(f'{row:3}', end='')
#     for column in range(1, n + 1):
#         print(f'{row + column:3}', end='')
#     print()

# n = int(input("N = "))

# for row in range(1, n + 1):
#     for column in range(1, row + 1):
#         print(column, end=" ")
#     print()

n = 1
while n != 0:
    n = int(input('number >= 2: '))
    if n == 0:
        print('closing')
        break
    else:
        w = 0
        for d in range(2,n):
            if n % d == 0:
                w = d
                break
        if w == 0:
            print(f'{n} is a prime number')
        else:
            print(f'{n} is not a prime number - divisible by {d}')