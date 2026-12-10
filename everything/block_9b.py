# for p in range(2, 100):
#     prime1 = True
#     prime2 = True

#     for d in range(2, p):
#         if p % d == 0:
#             prime1 = False
#             break

#     for d in range(2, p + 2):
#         if (p + 2) % d == 0:
#             prime2 = False
#             break

#     if prime1 and prime2 and p + 2 < 100:
#         print(p, p + 2)

n = int(input("N = "))

for row in range(1, n + 1):
    print(" " * (n - row), end="")

    for i in range(1, row + 1):
        print(i, end="")

    for i in range(row - 1, 0, -1):
        print(i, end="")

    print()