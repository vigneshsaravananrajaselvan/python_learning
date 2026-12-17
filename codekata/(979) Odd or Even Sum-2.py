n = int(input())
numbers = list(map(int, input().split()))
total = sum(numbers)
if total % 2 == 0:
    print("even")
else:
    print("odd")