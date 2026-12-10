sc = input('input a sentence: ')
vowel = 0
consonant = 0
digit = 0
space = 0

for ch in sc.lower():
    if ch in 'aeiou':
        vowel += 1
    elif ch.isalpha():
        consonant += 1
    elif ch.isdigit():
        digit += 1
    elif ch == ' ':
        space += 1
print(f'Vowels: {vowel}\nConsonants: {consonant}\nDigits: {digit}\nSpaces: {space}') 
