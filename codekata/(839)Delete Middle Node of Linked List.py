n = int(input().strip())
arr = list(map(int,input().strip().split()))
mid = (n-1) // 2
arr.pop(mid)
print(*arr)