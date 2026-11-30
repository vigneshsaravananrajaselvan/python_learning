r = int(input())
for i in range(r, 0, -1):
    for j in range(i, r + 1):
        print(j, end="")
    print()
