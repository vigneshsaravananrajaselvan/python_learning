N, A, B = map(int, input().split())
if N % 2 != 0:
    print("no")
else:
    target = N // 2
    possible = False
    for i in range((target // A) + 1):
        rem = target - (i * A)
        if rem % B == 0:
            possible = True
            break
    print("yes" if possible else "no")