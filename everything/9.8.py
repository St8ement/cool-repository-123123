N = int(input("N = "))
total = 0
for n in range(2, N + 1):
    prime = True
    for d in range(2, n):
        if n % d == 0:
            prime = False
            break
    if prime:
        print(n, end=" ")
        total += 1
print()
print("Count:", total)