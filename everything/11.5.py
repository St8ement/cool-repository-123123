sentence = input("Enter a sentence: ")
words = sentence.split()
longest = words[0]
for w in words:
    if len(w) > len(longest):
        longest = w
print("Longest word:", longest, "with length", len(longest))
print("Joined:", "-".join(words))
capitalised = ""
for w in words:
    capitalised += w[0].upper() + w[1:] + " "
print("Capitalised:", capitalised.strip())