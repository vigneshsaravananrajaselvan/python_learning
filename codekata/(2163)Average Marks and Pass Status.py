m1 = int(input().strip())
m2 = int(input().strip())
m3 = int(input().strip())
avg = (m1 + m2 + m3) / 3
passed = (avg >= 40) and (m1 >= 35) and (m2 >= 35) and (m3 >= 35)
print(f"{avg:.2f}")
print(passed)