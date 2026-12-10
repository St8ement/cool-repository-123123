alphabet = "abcdefghijklmnopqrstuvwxyz"
word = input("Enter a word: ")
k = int(input("Enter shift k: "))
result = ""
for ch in word:
    i = alphabet.find(ch)
    if i != -1:
        result += alphabet[(i + k) % 26]
    else:
        result += ch
print("Ciphered:", result)