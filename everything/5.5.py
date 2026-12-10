a = int(input('age: '))
id = input('have id: ')
can_enter=bool(a>=18 and id=='yes')
if can_enter:
    print('Welcome')
elif a >= 18 and id=='no':
    print('show id')
else:
    print('18+ only')