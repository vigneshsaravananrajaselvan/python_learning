n = input().strip().lstrip('-')
if len(n) < 2:
    print(0)
else:
    s = str(int(n[0]) + int(n[1]))
    if s in n:
        print(1)
    else:
        print(0)