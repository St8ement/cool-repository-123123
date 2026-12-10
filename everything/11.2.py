w = input('word: ')
n = len(w)
if n % 2 != 0:
    print(f'the middle: {w[n//2]}, {w[:n//2]} | {w[n//2:]}')
else:
    print(f'the middle: {w[n//2 - 1 : n//2 + 1]}, {w[:n//2]} | {w[n//2:]}')