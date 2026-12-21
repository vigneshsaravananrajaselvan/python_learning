s1 = input().strip()
s2 = input().strip()
n = len(s1)
m = len(s2)
ans = -1
for i in range(n - m + 1):
    if s1[i : i + m] == s2:
        ans = i
        break
print(ans)