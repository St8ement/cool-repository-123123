# n = int(input('n: '))
# p = True
# if n >= 2:
#     for d in range(2, n-1):
#         if n % d == 0:
#             p = False
#             print('not prime,', d)
#             break
# else:
#     print('MORE OR EQUAL TO 2!!!')
# if p:
#     print('prime')

# w = input('word: ')
# pal = True
# for i in range(len(w) // 2):
#     if w[i] != w[len(w) - 1 - i]:
#         pal = False
#         break
# if pal:
#     print('palindrome')
# else:
#     print('not a palindrome')

w = input('word: ')
rslt = ""
x = w[0]
k = 0
for ch in w:
    if ch == x:
        k += 1
    else:
        rslt += x + str(k) + " "
        x = ch
        k = 1
rslt += x + str(k)
print(rslt)