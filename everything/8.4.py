for row in range(1,10):
    print(f'{row}', end='')
    for column in range(1,10):
        print(f'{row*column:3}', end = '')
    print()