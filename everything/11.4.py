s = input('sentence: ')
s = s.strip()
s = s[0].upper() + s[1:]
if not s.endswith('.'):
    s += '.'
print(s)
print(len(s.split()))
low = s.lower()
vowels = low.count('a') + low.count('e') + low.count('u') + low.count('i') + low.count('o')
print('vowels: ', vowels)
print(s.find('text'))