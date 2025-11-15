#Q - Write a Python program that sorts a list of numbers in ascending order without using sort() or sorted() functions.

numbers = [64, 25, 12, 22, 11]

# Bubble sort algorithm
n = len(numbers)

for i in  range(n):
    for j in range(n-i-1):
        if numbers[j] > numbers[j+1]:

            temp = numbers[j]
            numbers[j] = numbers[j+1]
            numbers[j+1] = temp
            
print("sorted list:",numbers)