# 01
# x = int(input())
# y = int(input())
# point = (x, y)
# print(point)
# print(point[0])
# print(point[-1])
# print(point[::-1])

# 02
# x, y, dx, dy = input().split()
# x = int(x)
# y = int(y)
# dx = int(dx)
# dy = int(dy)
# point = (x, y)
# new_point = (x+dx, y+dy)
# print('og:', point)
# print('new:', new_point)

# 03
# n = int(input())
# lst = []
# done = []
# for i in range(n):
#     name, score = input().split()
#     point = (name, int(score))
#     lst.append(point)
# for i in lst:
#     if i[1] >= 60:
#         done.append(i[0])
# print(done)

# 04
# n = int(input())
# x = []
# if n == 0:
#     print('no records')
# else:
#     for i in range(n):
#         name, score = input('n and s: ').split()
#         point = (name, int(score))
#         x.append(point)
# best_n, best_s = x[0]
# for name, score in x:
#     if best_s < score:
#         best_s = score
#         best_n = name
# print(best_n, best_s)

# 05
# names = input('names: ').split()
# unique = set(names)
# print(len(names))
# print(len(unique))
# print(len(names)-len(unique))
# print(sorted(unique))

# 06
# names = set(input('names: ').split())
# names.add(input('name: '))
# names.update(input().split('names: '))
# names.discard(input('name: '))
# names.remove(input('name: '))
# print(sorted(names))

# 07
# a = set(input('namaaeaeaeae: ').split())
# b = set(input('namaaeaeaeae: ').split())
# print('either:', sorted(a | b))
# print('both', sorted(a & b))
# print('a only:', sorted(a-b))
# print('b only:', sorted(b-a))
# print('exactly one', sorted(a^b))

# 08
# Required = set(input('req: ').lower().split())
# Entered_text = input('skills: ')
# s = set(Entered_text.lower().split())
# miss = Required - s
# extra = s - Required
# ready = not miss
# print('ready:', ready)
# print('missing:', sorted(miss))
# print('extra: ', sorted(extra))

# 09
# names = input('names: ').split()
# seen = set()
# result = []
# for name in names:
#     if name not in seen:
#         seen.add(name)
#         result.append(name)
# print(result)
# print(names)

# 10
# bookings = []
# n = int(input())
# for i in range(n):
#     x, y = input('').split()
#     point = (x, y)
#     bookings.append(point)
# unq = set(bookings)
# rep = set()
# for seat in bookings:
#     if bookings.count(seat) > 1:
#         rep.add(seat)
# extra = len(bookings) - len(unq)
# print(f'unique: {len(unq)}')
# print(f'repeated: {sorted(rep)}')
# print(f'extra: {extra}')

# 11
# reg = set(input('').lower().split())
# n = int(input())
# visits = []
# python = set()
# data = set()
# for i in range(n):
#     topic, name = input().lower().split()
#     visits.append((topic,name))
#     if topic == 'python':
#         python.add(name)
#     else:
#         data.add(name)
# all_people = python | data
# both = python & data
# one = python ^ data
# absent = reg - all_people
# unregistered = all_people - reg
# print(*sorted(all_people))
# print(*sorted(both))
# print(*sorted(one))
# print(*sorted(absent))
# print(*sorted(unregistered))
# print(len(all_people))

# 12
# n = int(input())
# numbers = tuple(int(x) for x in input().split())
# x = int(input())
# print(numbers[0])
# print(numbers[-1])
# print(numbers[1:-1])
# print(numbers.count(x))
# print(numbers.index(x) if x in numbers else -1)
# print(numbers)

# 13
# n = int(input())
# students = []
# for i in range(n):
#     name, score = input().split()
#     students.append((name, int(score)))
# max_score = max(student[1] for student in students)
# print(max_score)
# for student in students:
#     if student[1] == max_score:
#         print(student[0])

# 14
# names = set(input().split())
# n = int(input())
# for i in range(n):
#     command, name = input().split()
#     if command == 'ADD':
#         names.add(name)
#     elif command == 'DISCARD':
#         names.discard(name)
#     elif command == 'REMOVE':
#         names.remove(name)
#     elif command == 'HAS':
#         print(name in names)
# print(sorted(names))

# 15
# text1 = input().lower()
# text2 = input().lower()
# words1 = set(text1.split())
# words2 = set(text2.split())
# common = words1 & words2
# all_words = words1 | words2
# print(sorted(common))
# if len(all_words) == 0:
#     percent = 100.0
# else:
#     percent = 100 * len(common) / len(all_words)
# print(f'{percent:.1f}%')

# 16
# A = set(input().split())
# B = set(input().split())
# C = set(input().split())
# common = A & B & C
# only_A = A - B - C
# print(sorted(common))
# print(sorted(only_A))

# 17
# n = int(input())
# routes = set()
# count = 0
# for i in range(n):
#     a, b = input().split()
#     if a > b:
#         a, b = b, a
#     route = (a, b)
#     if route in routes:
#         count += 1
#     else:
#         routes.add(route)
# print(sorted(routes))
# print(count)