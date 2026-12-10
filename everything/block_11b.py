# sentence = input("Enter a sentence: ")
# words = sentence.split()
# vowels = "aeiouAEIOU"
# count = 0
# for w in words:
#     if w[0] in vowels:
#         count += 1
# print("Words starting with a vowel:", count)
# reversed_sentence = " ".join(words[::-1])
# print("Reversed:", reversed_sentence)

text = input("Enter text: ")
sub = input("Enter substring to find: ")

positions = []
start = 0
while True:
    pos = text.find(sub, start)
    if pos == -1:
        break
    positions.append(pos)
    start = pos + 1
print("Positions:", positions)
print("Total occurrences:", len(positions))