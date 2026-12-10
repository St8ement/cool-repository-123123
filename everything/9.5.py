n = int(input('height: '))
k = 0
for i in range(1,n+1):
    k += 1
    print(f'{(n-k)*" "}{(2*k-1)*"*"}', end="")
    print()