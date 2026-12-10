# 15.1
# def area(width,height):
#     return width * height
# print(area(9,5))

# 15.2
# def format_name(first,last):
#     return (first.strip().title() + ' ' + last.strip().title())
# print(format_name(' mia ', 'LEE'))

# 15.3
# def final_price(price, percent=10):
#     return price - price * percent/100
# print(final_price(100))

# 15.5
# def average(scores):
#     if len(scores) != 0:
#         return sum(scores) / len(scores)
#     else:
#         return 'None'
# print(average([]))

# 15.4
# def is_valid_score(score):
#     return bool(0<=score<=100)
# print(is_valid_score(101))

# 15.6
# def count_words(text):
#     words = text.lower().split()
#     count = {}
#     for word in words:
#         count[word] = count.get(word, 0) + 1
#     return count
# t1 = 'Red red blue'
# t2 = 'red'
# print(count_words(t1))
# print(count_words(t2))

# 15.7
# def with_bonus(scores, bonus):
#     new = []
#     for score in scores:
#         s = min(score+bonus, 100)
#         new.append(s)
#     return new
# scores = [80,98]
# bonus = 5
# print(with_bonus(scores,bonus))
# print('original:', scores)

# 15.8
# def average(scores):
#     if len(scores) != 0:
#         return sum(scores) / len(scores)
#     else:
#         return 'None'
# print(average([]))

# def summary(scores):
#     if len(scores) == 0:
#         return {
#             'count': 0,
#             'avg': average(scores),
#             'highest': None
#         }
#     return {
#             'count': len(scores),
#             'avg': average(scores),
#             'highest': max(scores)
#     }
# print(summary([80, 100]))

# 15.9
students = {'s01': {'name': 'Mia', 'scores': []}}
def average(scores):
    if len(scores) != 0:
        return sum(scores) / len(scores)
    else:
        return 'None'
    
def add_grade(students, sid, score):
    if sid not in students:
        return False
    if score < 0 or score > 100:
        return False
    students[sid]["scores"].append(score)
    return True

def add_student(students, sid, name):
    if not sid.strip() or not name.strip():
        return False
    if sid in students:
        return False
    students[sid] = {
        "name": name,
        "scores": []
    }
    return True

def report(students):
    if len(students) == 0:
        print("No students.")
        return

    for sid, student in students.items():
        scores = student["scores"]

        print("ID:", sid)
        print("Name:", student["name"])
        print("Scores:", scores)
        print("Average:", average(scores))
        print()

def main():
    students = {}

    while True:
        print("1. Add student")
        print("2. Add grade")
        print("3. Show report")
        print("4. Exit")

        choice = input("Choose: ")

        if choice == "1":
            sid = input("Student ID: ")
            name = input("Student name: ")

            if add_student(students, sid, name):
                print("Student added.")
            else:
                print("Invalid data or duplicate ID.")

        elif choice == "2":
            sid = input("Student ID: ")

            try:
                score = int(input("Score (0-100): "))

                if add_grade(students, sid, score):
                    print("Grade added.")
                else:
                    print("Invalid ID or score.")

            except ValueError:
                print("Score must be a number.")

        elif choice == "3":
            report(students)

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")


main()