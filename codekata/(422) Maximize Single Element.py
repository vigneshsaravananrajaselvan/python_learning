n = int(input())
arr = list(map(int, input().split()))
while len(arr) > 1:
    arr.sort()
    first = arr.pop(0)
    second = arr.pop(0)
    x = (first + second) ** 3
    arr.append(x)
print(arr[0])