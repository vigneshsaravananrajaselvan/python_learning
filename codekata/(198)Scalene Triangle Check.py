A, B, C = map(int, input().split())
is_triangle = (A + B > C) and (A + C > B) and (B + C > A)
is_scalene = (A != B) and (B != C) and (A != C)
if is_triangle and is_scalene:
    print("yes")
else:
    print("no")