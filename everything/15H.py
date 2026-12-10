# h15.1
# def to_celsius(fahrenheit):
#     return (fahrenheit-32) * 5 / 9
# print(to_celsius(212))

# h15.2
# def count_positive(nums):
#     k = 0
#     for i in range(len(nums)):
#         if nums[i] > 0:
#             k += 1
#     return k
# print(count_positive([-1, 0, 3, 5]))

# h15.3
# def greeting(name, prefix='Hello'):
#     return prefix + ', ' + name.title() + '!'
# print(greeting('Mia'))

# h15.4
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True
print(is_prime(2))
print(is_prime(9))