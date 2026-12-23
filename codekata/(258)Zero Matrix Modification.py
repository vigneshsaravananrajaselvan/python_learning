n, m = map(int, input().split())
matrix = []
for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)
zero_rows = set()
zero_cols = set()
for i in range(n):
    for j in range(m):
        if matrix[i][j] == 0:
            zero_rows.add(i)
            zero_cols.add(j)
for i in range(n):
    for j in range(m):
        if i in zero_rows or j in zero_cols:
            matrix[i][j] = 0
for row in matrix:
    print(*row) 