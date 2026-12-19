a, b = map(int, input().split())
ans = 1
for i in range(b + 1, a + 1):
    ans *= i
print(ans)