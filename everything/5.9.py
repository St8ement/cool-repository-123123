n1 = int(input('1st number: '))
o = input('operator: ')
n2 = int(input('2nd number: '))
if o == '+':
    print(n1+n2)
elif o == '-':
    print(n1-n2)
elif o == '*':
    print(n1*n2)
elif o == '/' and n2 != 0:
    print(n1/n2)
elif o == '//' and n2 != 0:
    print(n1//n2)
elif o == '%':
    print(n1%n2)
elif o == '**':
    print(n1**n2)
elif n2 == 0:
    print('cant divide by 0')
else:
    print('unknown operator:', o)