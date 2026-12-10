# d = float(input("Enter monthly deposit: "))
# i = float(input("Enter yearly interest rate (%): "))
# t = float(input("Enter target balance: "))

# balance = 0
# months = 0
# monthly_interest = i / 100 / 12

# while balance < t:
#     balance = balance + d
#     balance = balance + balance * monthly_interest
#     months = months + 1

# print("Months:", months)
# print("Final balance:", balance)


# n = int(input("Enter n: "))
# steps = 0
# while n != 1:
#     if n % 2 == 0:
#         n = n // 2
#     else:
#         n = 3 * n + 1
#     steps = steps + 1
# print("Steps:", steps)

# st_pass = "password"
# att = 0
# c = False
# while att < 5:
#     password = input("Enter password: ")
#     att = att + 1
#     if password == st_pass:
#         c = True
#         break
#     else:
#         print("Wrong password")
# if c:
#     print("Access granted")
# else:
#     print("Too many attempts. You are locked out.")