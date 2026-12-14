n = int(input().strip())
h = list(map(int, input().strip().split()))
p = int(input().strip())
for _ in range(p):
    l, r = map(int, input().strip().split())
    if all(x <= h[l - 1] for x in h[l:r]):
        print("YES")
    else:
        print("NO")