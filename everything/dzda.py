#13.1
# point = (3, -2)
# x, y = point
# point_ = (x+2, y-1)
# print(x,y)
# print(point_)
# print(point)

#13.2
# x = [("Amina", 82), ("Boris", 57), ("Dina", 91)]
# ns = []
# for n, s in x:
#     if s >= 60:
#         ns.append(n)
# print(ns)

#13.3
# x = [("Amina", 82), ("Boris", 57), ("Dina", 91)]
# if len(x) == 0:
#     print('no records')
# else:
#     best_n, best_s = x[0]
#     for n, s in x:
#         if s > best_s:
#             best_n = n
#             best_s = s
#     print(best_n, best_s)

#13.4
# visits = ["ann", "bob", "ann", "eve", "bob"]
# ppl = set(visits)
# extra = len(visits) - len(ppl)
# s = sorted(ppl)
# print(f'visits: {visits}')
# print(f'distinct people: {ppl}')
# print(f'extra repeat visits: {extra}')
# print(f'sorted names: {s}')

#13.5
# python = {"ann","bob","dan"}
# design = {"bob","eve"}
# print('either:', sorted(python | design))
# print('both:', sorted(python & design))
# print('python only:', sorted(python - design))
# print('design only:', sorted(design - python))
# print('only one of the 2:', sorted(python ^ design))

#13.6
# Required = {"python","git"}
# Entered_text = " python SQL python "
# s = set(Entered_text.lower().split())
# miss = Required - s
# extra = s - Required
# ready = not miss
# print('ready:', ready)
# print('missing:', miss)
# print('extra: ', extra)

#13.7
# names = ["ann", "bob", "ann", "cy", "bob"]
# seen = set()
# result = []
# for name in names:
#     if name not in seen:
#         seen.add(name)
#         result.append(name)
# print(result)

#13.8
# raw = [" Python ","SQL","python","","  "," Git"]
# ans = {x.strip().lower() for x in raw if x.strip()}
# print(sorted(ans))
# print('count:', len(ans))

#13.9
# a={"ann","bob"}
# b={"bob","cy"}
# c={"bob","dan"}
# exactly_one = (a | b | c) - (a & b) - (a & c) - (b & c)
# in_three = a & b & c
# print(sorted(exactly_one))
# print(in_three)

#h1
# values = (8,3,8,1,5)
# print(f'endpoints: {values[0], values[-1]}')
# print(f'values 1 to 4: {values[1:4]}')
# print(f'count of 8: {values.count(8)}')
# for i in range(len(values)):
#     if values[i] == 1:
#         print('index:', i)
#         break

#h2
# text = "red blue red green blue"
# words = text.split()
# distinct = set(words)
# print(f'total: {len(words)}')
# print(f'distinct: {len(distinct)}')
# print(f'words: {sorted(distinct)}')

#h3
# text = {"ann","bob"}
# text.add('cy')
# text.update({'bob', 'dan'})
# text.discard('eve')
# text.remove('ann')
# print(sorted(text))

#h4
# a={"python","git","sql"}
# b={"git","sql","linux"}
# c={"git","web"}
# shared = a & b & c
# only_in_a = a - b -c
# print('shared:', sorted(shared))
# print('only in a:', sorted(only_in_a))

#h5
# a = "python makes code clear"
# b = "clear code helps teams"
# a = set(a.lower().split())
# b = set(b.lower().split())
# shared = a & b
# combined = a | b
# if len(combined) == 0:
#     score = 100
# else:
#     score = 100 * len(shared) / len(combined)
# print(f'score: {round(score, 1)}%')
# print(f'common words: {sorted(shared)}')

#h6
# bookings = [(1,2),(1,3),(1,2),(2,1),(1,3),(1,3)]
# unq = set(bookings)
# rep = set()
# for seat in bookings:
#     if bookings.count(seat) > 1:
#         rep.add(seat)
# extra = len(bookings) - len(unq)
# print(f'unique: {sorted(unq)}')
# print(f'repeated: {sorted(rep)}')
# print(f'extra: {extra}')