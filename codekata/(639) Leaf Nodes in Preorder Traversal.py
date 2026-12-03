n = int(input().strip())
arr = list(map(int, input().strip().split()))
stack = []
leaves = []
for i in range(n - 1):
    found = False
    if arr[i] > arr[i + 1]:
        stack.append(arr[i])
    else:
        while stack and arr[i + 1] > stack[-1]:
            stack.pop()
            found = True
        if found:
            leaves.append(arr[i])
leaves.append(arr[-1])
print(*leaves)