def to_decimal(x, c1):
    if c1 == 1:
        return int(x)
    elif c1 == 2:
        return int(x, 2)
    elif c1 == 3:
        return int(x, 8)
    elif c1 == 4:
        return int(x, 16)
def from_decimal(dec, c2):
    if c2 == 1:
        return str(dec)
    elif c2 == 2:
        return bin(dec)[2:]         
    elif c2 == 3:
        return oct(dec)[2:]          
    elif c2 == 4:
        return hex(dec)[2:].upper()  
c1, c2 = map(int, input().split())
x = input().strip()
decimal_num = to_decimal(x, c1)
result = from_decimal(decimal_num, c2)
print(result)