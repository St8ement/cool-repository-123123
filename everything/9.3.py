x = int(input('number: '))
k = 0
for row in range(1,10):
    print(f'{row}', end='')
    for column in range(2,10):
        if row*column==x:
            k += 1
            print(f'{row*column:3}', end = '')
    print()
if k == 0:
    print('not in the table')