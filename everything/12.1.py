temp = [18, 22, 20, 17, 25]
s, k = 0, 0

print(f'first: {temp[0]}, last: {temp[-1]}')

for i in range(len(temp)):
    s += temp[i]
    if temp[i] > 20:
        k += 1

print(f'average: {s/len(temp):.1f}')
print(f'temp above 20: {k}')