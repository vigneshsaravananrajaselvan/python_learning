s, x = input().split()
a = len(s)
b = len(x)
gcd = 1
for i in range(1, min(a, b) + 1):
  if a % i == 0 and b % i == 0:
    gcd = i
if gcd == 1:
  print("yes")
else:
  print("no")

#alternative 
import math
s, x = open(0).read().split()
if math.gcd(len(s), len(x)) == 1:
    print("yes")
else:
    print("no")
