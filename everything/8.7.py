wrd = input('enter word: ')
shft = int(input('enter shift: '))
rslt = ""
for ch in wrd:
    if ch.islower():
        new = chr((ord(ch)-97+shft)%26+97)
        rslt += new
    else:
        rslt += ch
print(rslt)