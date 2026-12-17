s1 = input().strip()
s2 = input().strip()
print(1 if sorted(s1) == sorted(s2) else -1)