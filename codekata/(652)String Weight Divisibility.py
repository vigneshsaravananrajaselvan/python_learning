s = input().strip()
vowels = "aeiou"
weight = sum(ord(ch) for ch in s if ch in vowels)
if weight % 8 == 0:
    print(1)
else:
    print(0)