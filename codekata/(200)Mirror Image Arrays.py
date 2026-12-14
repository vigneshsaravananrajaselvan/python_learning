n = int(input().strip())
arr1 = list(map(int, input().strip().split()))
arr2 = list(map(int, input().strip().split()))
if arr1 == arr2[::-1]:
    print("yes")
else:
    print("no")
