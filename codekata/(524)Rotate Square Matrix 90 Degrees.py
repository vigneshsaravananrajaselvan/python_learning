r, c = map(int, input().split())
matrix = []
for i in range(r):
    row = list(map(int, input().split()))
    matrix.append(row)
for col in range(c):
    rotated_row = []
    for row in range(r - 1, -1, -1):
        rotated_row.append(matrix[row][col])
    print(*rotated_row)