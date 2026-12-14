n = int(input().strip())
k = int(input().strip())
survivor = 0
for i in range(1, n + 1):
    survivor = (survivor + k) % i
print(survivor + 1)