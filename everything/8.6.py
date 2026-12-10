password = input('password: ')

has_upper = False
has_digit = False
has_symbol = False

for ch in password:
    if ch.isupper():
        has_upper = True
    elif ch.isdigit():
        has_digit = True
    elif ch != " " and not ch.isalpha():
        has_symbol = True

k = has_digit + has_symbol + has_upper

if k == 3 and len(password) >= 8:
    print('Your password is strong')
elif k == 2:
    print('Your password is medium')
else:
    print('Your password is weak')