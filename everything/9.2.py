n = int(input('size(2-9): '))
for row in range(1,n+1):
    print(f'{row}', end='')
    for column in range(2,n+1):
        if column <= row:
            print(f'{row*column:3}', end = '')
    print()