import random
secret = random.randint(1,100)
g = 0
while g < 7:
    x = int(input('pick a number 1-100: '))
    if x < secret:
        print('higher')
        g += 1
    elif x > secret:
        print('lower')
        g += 1
    elif x < 1 or x > 100:
        print('INVALID!!')
    else:
        print('correct!!!')
        print(f'tries used: {g}')
        break
if g == 7:
    print('loser')