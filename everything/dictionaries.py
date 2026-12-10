# 1
# name = input()
# city = input()
# year = int(input())

# person = {
#     "name": name,
#     "city": city,
#     "year": year
# }
# print(person["name"], person["city"])
# print(person)

# 2
# n = int(input())
# scores = {}
# for i in range(n):
#     name, score = input().split()
#     scores[name] = int(score)
# print(scores)
# print(len(scores))

# 3
# prices = {
#     "tea": 80,
#     "coffee": 120,
#     "water": 0
# }
# product = input()
# print(prices.get(product,"not found"))
# 4
# stock = {
#     "pen": 5,
#     "book": 3
# }
# product, quantity = input().split()
# quantity = int(quantity)
# pen_quantity = int(input())
# stock[product] = quantity
# stock["pen"] = pen_quantity
# removed = stock.pop("book")
# print(removed)
# print(stock)

# 5
# points = {
#     "Ann": 12,
#     "Bob": 8,
#     "Cy": 12
# }
# print(list(points.keys()))
# print(sum(points.values()))
# for name, score in points.items():
#     if score >= 10:
#         print(name, score)


# 6
# s = input()
# letters = {}
# for letter in s:
#     if letter != " ":
#         if letter in letters:
#             letters[letter] += 1
#         else:
#             letters[letter] = 1
# print(letters)


# 7
# n = int(input())
# products = {}
# for i in range(n):
#     name, quantity = input().split()
#     products[name] = int(quantity)
# for name in list(products.keys()):
#     if products[name]==0:
#         del products[name]
# print(products)

#8
# words=input().split()
# group={}
# for word in words:
#     first=word[0]
#     if first not in group:
#         group[first]=[]
#     group[first].append(word)
# print(group)

#9
# n=int(input())
# students=[]
# for i in range(n):
#     name, score = input().split()
#     student = {
#         "name": name,
#         "score": int(score)
#     }
#     students.append(student)
# count = 0
# for student in students:
#     if student["score"] >= 60:
#         print(student["name"])
#         count += 1
# print(count)

#10
# n = int(input())
# courses = {}
# for i in range(n):
#     course, student, score = input().split()
#     score = int(score)
#     if course not in courses:
#         courses[course]=[]
#     courses[course].append(score)
# for course, scores in courses.items():
#     average = sum(scores) / len(scores)
#     print(course, len(scores), round(average, 1))


# 11
# n = int(input())
# students = {}

# for i in range(n):
#     student_id, name, score = input().split()

#     students[student_id] = {
#         "name": name,
#         "score": int(score)
#     }

# student_id, new_score = input().split()
# new_score = int(new_score)

# if student_id in students:
#     students[student_id]["score"] = new_score
# else:
#     print("Unknown ID")

# for student_id, data in students.items():
#     print(student_id, data["name"], data["score"])

# 12
# name = input("name: ")
# year = int(input("year: "))
# city = input("city: ")
# person = {"name": name, "year": year}
# person["year"] += 1
# person["city"] = city
# print(person)

# 13
# n = int(input())

# goods = []
# total = 0

# for z in range(n):
#     line = input().split()
#     name = line[0]
#     revenue = int(line[1])
#     goods.append((name, revenue))
#     total += revenue

# print(total)

# for name, revenue in goods:
#     if revenue > 100:
#         print(name, revenue)

# 14
# words = input().lower().split()

# freq = {}
# for word in words:
#     if word not in freq:
#         freq[word] = 0
#     freq[word] += 1

# print(freq)

# 15
# n = int(input())

# cities = {}
# for z in range(n):
#     line = input().split()
#     person = line[0]
#     city = line[1]
#     if city not in cities:
#         cities[city] = []
#     cities[city].append(person)

# print(cities)

# 16
# a = {"pen": 2, "book": 1}
# b = {"book": 3, "bag": 5}

# c = {}
# for key in a:
#     c[key] = a[key]
# for key in b:
#     if key in c:
#         c[key] += b[key]
#     else:
#         c[key] = b[key]

# print(c)
# print(a)
# print(b)

# 17
# n = int(input())

# grades = {}
# for _ in range(n):
#     parts = input().split()
#     name = parts[0]
#     marks = [int(x) for x in parts[1:]]
#     grades[name] = marks

# for name in grades:
#     if grades[name]:
#         print(name, max(grades[name]))
#     else:
#         print(name, "No grades")