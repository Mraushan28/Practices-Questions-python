# Q-Write a Python program that takes a 2D list (matrix) and returns its transpose.

matrix = [
    [1, 2, 3],
    [4, 5, 6]
]

rows =len(matrix)
cols = len(matrix[0])

transpose = []

for c in range(cols):
    new_row = []
    for r in range(rows):
        new_row.append(matrix[r][c])
    transpose.append(new_row)
    
print("Original Matrix:")
for row in matrix:
    print(row)


print("\nTranspose Matrix:")
for row in transpose:
    print(row)