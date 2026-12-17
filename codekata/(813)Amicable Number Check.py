a, b = map(int, input().split())
sum_a = 0
for i in range(1, a):
    if a % i == 0:
        sum_a = sum_a + i
sum_b = 0
for i in range(1, b):
    if b % i == 0:
        sum_b = sum_b + i
if a != b and sum_a == b and sum_b == a:
    print("Yes")
else:
    print("No")