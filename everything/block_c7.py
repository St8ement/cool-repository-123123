# price = 75

# print("Item price: 75 cents")
# print("Accepted coins: 1, 2, 5, 10 cents")
# print("Type 0 to exit")

# money = 0

# while True:
#     coin = int(input("Insert coin: "))

#     if coin == 0:
#         print("Exiting...")
#         break
#     elif coin == 1 or coin == 2 or coin == 5 or coin == 10:
#         money = money + coin
#         print("Money inserted:", money)

#         if money >= price:
#             change = money - price
#             print("Item dispensed!")
#             print("Change:", change)
#             money = 0
#     else:
#         print("Invalid coin")

# last task

# n = 1 
# while n >= 5:
#     print(n)
#     # have to add n += 1
# n = 1
# while n <= 5:
#     n -= 1
#     # n will always be less than 5, u should increase n instead of decreasing it
# n = 0
# while n != 10:
#     n += 3
#     # n skips 10, make n < 10 instead of !=
# while n < 10:
#     if n % 2 == 0:
#         continue
#     n += 1
#     # n will never change - make n change before 'continue'