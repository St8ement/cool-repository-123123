text = input('line of text: ')
total = len(text)
letter = 0
digit = 0
word = 0
other = 0

current_word = ""
longest_word = ""

for ch in text:
    if ch.isalpha():
        letter += 1
        current_word += ch
    elif ch.isdigit():
        digit += 1
        current_word += ch
    else:
        other += 1
    if ch == " ":
        word += 1
        if len(current_word) > len(longest_word):
            longest_word = current_word
        current_word = ""
word += 1
if len(current_word) > len(longest_word):
    longest_word = current_word

print('Text:', text)
print('Characters:', total)
print(f'Letters: {letter} Digits: {digit} Other: {other}')
print('Words: ', word)
print(f'Longest: {longest_word} ({len(longest_word)})')

for v in 'aeiou':
    k = 0
    for ch in text.lower():
        if ch == v:
            k += 1
    print(f'{v+':'} {'*'*k}')