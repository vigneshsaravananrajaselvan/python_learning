R = int(input())
for i in range(1, R + 1):
    stars = "*" * i
    spaces = " " * (2 * (R - i))
    print(stars + spaces + stars)
for i in range(R, 0, -1):
    stars = "*" * i
    spaces = " " * (2 * (R - i))
    print(stars + spaces + stars)