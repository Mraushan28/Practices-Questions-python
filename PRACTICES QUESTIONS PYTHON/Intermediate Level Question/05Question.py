"""
Write a Python program that checks whether a given string is a palindrome.

Palindrome → string that reads the same forwards and backwards

Examples:

"madam" → True

"hello" → False

"""

text = input("Enter a string: ").lower()
reversed_text = text[::-1]

if text == reversed_text:
     print(text, "is a palindrome")
else:
    print(text, "is NOT a palindrome")
