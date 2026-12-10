age = int(input('age: '))
day = input('weekend/weekday: ')
s = input('student(yes/no): ')
if age < 6:
    print('free')
elif day == 'weekend' and age >= 6:
    print('500')
elif day == 'weekday' and age >= 6 and s == 'yes':
    print('250')
else:
    print('350')