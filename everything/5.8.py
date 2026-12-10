s1 = int(input('first side: '))
s2 = int(input('second side: '))
s3 = int(input('third side: '))
t = bool(s1<s2+s3 or s2<s1+s3 or s3<s1+s2)
if t is False:
    print('Not a triangle')
if t is True and s1==s2 and s2==s3:
    print('Equilateral')
elif t is True and (s1==s2 and s2!=s3) or (s1==s3 and s3!=s2) or (s2==s3 and s1!=s2):
    print('Isosceles')
else:
    print('Scalene')