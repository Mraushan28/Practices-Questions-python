#Q- Create a dictionary from a sentence where keys are words and values are their frequency counts.
# Example: "apple banana apple" → {"apple": 2, "banana": 1}

sentence = input("Enter a sentance:")

words = sentence.split()
print(words)
count = {}

for word in words:
    if word in count:
        count[word] += 1
    else:
        count[word] = 1

print("Word frequency:",count)


