s = input().strip()
n = len(s)
max_len = 1
def expand(left, right):
    while left >= 0 and right < n and s[left] == s[right]:
        left -= 1
        right += 1
    return right - left - 1
for i in range(n):
    max_len = max(max_len, expand(i, i), expand(i, i + 1))
print(n - max_len)