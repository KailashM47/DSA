matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Original Matrix:")

for row in matrix:
    print(row)

print("Transpose:")

for i in range(3):
    for j in range(3):
        print(matrix[j][i], end=" ")
    print()

print("Sum of all elements:")

total = 0

for row in matrix:
    for num in row:
        total += num

print(total)
