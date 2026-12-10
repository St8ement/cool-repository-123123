old = [5, 8, 11, 14, 17, 20]
new = []

for i in range(len(old)):
    if old[i] % 2 == 0:
        new.append(old[i])
        
print(new)