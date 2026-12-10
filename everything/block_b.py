#p = input('password plz: ')
#print(f'8+ char: {len(p)>8}, = to "password": {p=='password'}')

#s1 = int(input('first side: '))
#s2 = int(input('second side: '))
#s3 = int(input('third side: '))
#can_form_triangle = bool(s1 < s2+s3 and s2 < s1+s3 and s3 < s1+s2)
#print(f'can form triangle: {can_form_triangle}')

t = int(input('temperature in celcius: '))
r = input('rain???(yes/no): ')
good_for_picnic = bool(t > 20 and t < 30 and r != 'yes')
good_for_cinema = bool(good_for_picnic==False)
print(f'good for picnic: {good_for_picnic}, good for cinema: {good_for_cinema}')
