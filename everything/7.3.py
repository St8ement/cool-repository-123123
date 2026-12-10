x = int(input('number: '))
k = 0
w = 0
while x > 0:
    k += 1
    w += x % 10
    x = x // 10
print(w, k)