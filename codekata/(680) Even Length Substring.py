s = input().strip()
n = len(s)
max_len = 0
for i in range(n - 1):
  left = i
  right = i + 1
  left_sum = 0
  right_sum = 0
  while left >= 0 and right < n:
    left_sum += int(s[left])
    right_sum += int(s[right])
    if left_sum == right_sum:
      max_len = max(max_len, right - left + 1)
    left -= 1
    right += 1
print(max_len)