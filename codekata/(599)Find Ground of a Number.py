n, k = map(int, input().split())
arr = list(map(int, input().split()))
ans_index = -1
for i in range(n):
    if arr[i] <= k:
        if ans_index == -1 or arr[i] >= arr[ans_index]:
            ans_index = i
print(ans_index)