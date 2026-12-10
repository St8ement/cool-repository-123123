star = ''
for row in range(1,6):
    star += '*'
    print(star)
for row in range(5,0,-1):
    star = star[:row]
    print(star)