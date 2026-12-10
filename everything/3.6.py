y = int(input('year: '))
print(f'leap year: {y%4==0 and y%100!=0 or y%400==0}')