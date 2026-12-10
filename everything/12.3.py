s = [1, 2, 3, 4, 5]
k = int(input('k: '))
if len(s) > 0:
    k = k % len(s)
    r = s[k:] + s[:k]
else:
    r = []
print(r)