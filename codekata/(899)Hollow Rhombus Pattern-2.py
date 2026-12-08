r = int(input())
for i in range(r):
    spaces = " " * (r - 1 - i)
    if i == 0 or i == r - 1:
        stars = "*" * r
    else:
        stars = "*" + " " * (r - 2) + "*"
    print(spaces + stars)