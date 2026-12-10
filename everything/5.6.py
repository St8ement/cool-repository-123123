n = int(input('number: '))
print(f'its positive') if n > 0 else print(f'not positive')
a = n if n >= 0 else -n
print(f'{n} file') if a == 1 else print(f'{n} files')