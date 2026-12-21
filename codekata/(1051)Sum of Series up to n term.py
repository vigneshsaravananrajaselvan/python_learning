n = int(input())
term = 0
total = 0
for i in range(n):
    term = term * 10 + n
    total = total + term
print(total)