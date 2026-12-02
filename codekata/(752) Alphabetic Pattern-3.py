n = int(input())
for i in range(n):
  for s in range(i):
    print(" ", end="")
  for j in range(i, n):
    print(chr(65 + j), end="")
  print()  
for i in range(n - 1, -1, -1):
  for s in range(i):
    print(" ", end="")
  for j in range(i, n):
    print(chr(65 + j), end="")
  print()