R = int(input())
for i in range(1, R + 1):
    row = []
    for j in range(1, i + 1):
        if j == 1 or j == i or i == R:
            row.append(j)
        else:
            row.append(" ")
    print(" " * (R - i), end="")
    print(*row) 