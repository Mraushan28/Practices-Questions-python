#Q-Write a Python program that takes a sentence from the user and counts how many vowels are in it.

sentence = input("Enter a sentence: ")  # convert to lowercase
new_sentence = sentence.lower()

vowels = "aeiou"
count = 0

for char in new_sentence:
    if char in vowels:
        count +=1

print("Number of vowels:",count)

