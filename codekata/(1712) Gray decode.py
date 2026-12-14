g = int(input().strip().split('=')[-1])
binary = g
while g > 0:
    g >>= 1
    binary ^= g
print(binary)