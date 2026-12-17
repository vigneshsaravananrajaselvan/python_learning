n, k = map(int, input().split())
common = set(map(int, input().split()))
for _ in range(n - 1):
    arr = set(map(int, input().split()))
    common = common.intersection(arr)
if common:
    print(*sorted(common))
else:
    print(-1)