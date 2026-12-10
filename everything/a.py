# task 7
# a = input('source text: ')
# old = input('substring: ')
# new = input('replacement string: ')
# a = a.replace(old,new)
# print(a)

#task 8
# s = input()
# part = input()
# found = s.find(part)
# if found == -1:
#     print('-1')
# else:
#     print(found)
#     print(s[:found])
#     print(s[found+len(part):])

#task 9
# s = input()
# x = s.count(',')
# s = s.replace(' ','')
# s = s.replace(',',' | ')
# print(x+1)
# print(s)

#task 10
# text = input()
# old = input()
# new = input()
# text = text.strip()
# f = text.find(old)
# if f != -1:
#     print(f)
#     print(text.replace(old,new))
# else:
#     print(-1)

#task 11
# text = input()
# t = text.split(';')
# for x in t:
#     key, value = x.split('=', 1)
#     key = key.strip()
#     value = value.strip()
#     value = value.replace('_', ' ')
#     print(f'{key}: {value}')

#task 18
# s = input()
# k = int(input())
# text = s[k:-k]
# l = len(text)
# print(s[:k]+'*'*l+s[-k:])

#task 19
# s = input()
# text = input()
# k = 0
# for w in text.split():
#     if w.find(s) != -1:
#         k += 1
# print(k)

#task 20
# s = input()
# st = s.find('[')
# end = s.find(']')
# print(s[st+1:end])

#task 12
# s = input()
# k = int(input())
# print(s[k:] + s[:k])

#task 13
# s = input()
# pos = s.find('@')
# print(s[:pos])
# print(s[pos+1:])

#task 14
# s = input()
# name = s.split('/')[-1]
# pos = name.rfind('.')
# print(name[:pos])
# print(name[pos+1:])

#task 15
# s = input()
# c = input()
# print(s.replace(c, ''))

#task 16
# s = input()
# part = input()
# k = 0
# for i in range(len(s) - len(part) + 1):
#     if s[i:i+len(part)] == part:
#         k += 1
# print(k)

#task 17
# s = input()
# items = s.split(';')
# result = []
# for item in items:
#     item = item.strip()
#     if item != '':
#         result.append(item)
# result.reverse()
# print(' / '.join(result))