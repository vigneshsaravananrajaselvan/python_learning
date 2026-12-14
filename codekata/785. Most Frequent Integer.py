nums = list(map(int, input().strip().split()))
print(max(nums, key=nums.count))