n = int(input())
arr = list(map(int, input().split()))
weights = list(map(int, input().split()))
sorted_arr = [x for _, x in sorted(zip(weights, arr))]
print(*sorted_arr)