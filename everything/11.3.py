w1 = input('first word: ')
w2 = input('second word: ')
f = False
for k in range(len(w1)):
    if w1[k:] + w1[:k] == w2:
        print('Shift: ', k)
        f = True
        break
if not f:
    print('not a rotation')