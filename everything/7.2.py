n = int(input('number: '))
k = 0
w = 0
for q in (1,n+1):
    w += q
    k += 1
print(f'{w}, {(w/k):.2f}')