n = int(input('height: '))
for row in range(1,n+1):
    while row > 0:
        print(f'*',end="")
        row -= 1
    print()
for row in range(n,0,-1):
    while row > 0:
        print(f'*',end="")
        row -= 1
    print()