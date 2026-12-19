n = int(input())
arr = list(map(int, input().split()))
ans = []
while arr:
    mid = (len(arr) - 1) // 2
    ans.append(arr.pop(mid))
print(*ans)