import math
c = int(input())
if c == 1:
    r = int(input())
    print(round(math.pi * r * r, 2))
    print(round(2 * math.pi * r, 2))
elif c == 2:
    a = int(input())
    print(round(a * a, 2))
    print(round(4 * a, 2))
elif c == 3:
    l, b = map(int, input().split())
    print(round(l * b, 2))
    print(round(2 * (l + b), 2))