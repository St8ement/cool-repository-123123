# for i in range(1,21):
#     if i % 3 == 0:
#         print('Fizz')
#     else:
#         print(i)

# n = int(input('n: '))
# s = 0
# for i in range(1,n+1):
#     s += i**2
# print(s)

# w = input('word: ')
# r = ""
# for i in range(len(w) -1, -1, -1):
#     r += w[i]
# print(r)

# s = input('sentence: ')
# l = input('letter: ')
# k = 0
# for ch in s.lower():
#     if ch == l.lower():
#         k += 1
# print(k)

# for x in range(4):
#     for y in range(6):
#         print('#', end="")
#     print()

for x in range(4):
    for y in range(6):
        if x == 0 or x == 3 or y == 0 or y == 5:
            print("#", end="")
        else:
            print(" ", end="")
    print()