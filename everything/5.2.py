x1 = int(input('number 1: '))
x2 = int(input('number 2: '))
x3 = int(input('number 3: '))
if x1 > x2 and x1 > x3:
    print(f'{x1} is the biggest')
elif x2 > x1 and x2 > x3:
    print(f'{x2} is the biggest')
elif x3 > x1 and x3>x2:
    print(f'{x3} is the biggest')
else:
    print('they are equal')