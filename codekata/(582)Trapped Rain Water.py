n = int(input())
arr = list(map(int, input().split()))
total_air = 0
for i in range(n):
  left_max = max(arr[: i + 1])
  right_max = max(arr[i:])
  total_air += min(left_max, right_max) - arr[i]
print(total_air)