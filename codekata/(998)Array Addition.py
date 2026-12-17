n = int(input())
x = list(map(int, input().split()))
y = list(map(int, input().split()))
result = [x[i] + y[i] for i in range(n)]
print(*result)