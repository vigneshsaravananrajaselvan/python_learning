data = list(map(int, input().split()))
n = data[0]
arr = data[1:]
while len(arr) < n:
    arr.extend(map(int, input().split()))
ans = []
for i in range(n - 1):
    ans.append(max(arr[i], arr[i + 1]))
print(*ans)