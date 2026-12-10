y = int(input('year: '))
leap_year = bool(y%4==0 and y%100!=0 or y%400==0)
if leap_year:
    print(f'{y} is a leap year')
else:
    print(f'{y} is not a leap year')