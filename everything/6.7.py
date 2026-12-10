ah = int(input('arrival hour: '))
dh = int(input('departure hour: '))
r = input('resident card(yes/no): ')
if ah < 0 or ah > 23 or dh < 0 or dh > 23:
    print('invalid')
elif dh < ah:
    print('invalid')
else:
    if r == 'no':
        ah += 1
        if dh - ah <= 4:
            print((dh-ah)*100)
        else:
            ah += 4
            print((dh-ah)*150+400)
    else:
        ah += 1
        if dh - ah <= 4:
            print((dh-ah)*50)
        else:
            ah += 4
            print((dh-ah)*75+200)