i = int(input('ur score: '))
if i < 0 or i > 100:
    print('bruh...')
if i >= 90 and i < 100:
    print('A')
elif i >= 75 and i < 90:
    print('B')
elif i >= 60 and i < 75:
    print('C')
elif i >= 0 and i < 60:
    print('F')