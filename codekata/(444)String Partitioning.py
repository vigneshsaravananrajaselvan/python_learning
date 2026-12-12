n = int(input())
dictionary = {input().strip() for _ in range(n)}
q = int(input())
for _ in range(q):
    s = input().strip()
    found = False
    for i in range(1, len(s)):
        if s[:i] in dictionary and s[i:] in dictionary:
            found = True
            break
    print("YES" if found else "NO")