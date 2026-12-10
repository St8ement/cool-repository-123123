w = float(input('weight in kg: '))
h = float(input('height in m: '))

bmi = w / h**2

if bmi < 18.5:
    print('underweight')
elif bmi < 24.9 and bmi >=18.5:
    print('ovrweight')
else:
    print('obese')