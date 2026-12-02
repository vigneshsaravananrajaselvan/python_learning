n = int(input())
nums = input().split()
for i in range(len(nums)):
  for j in range(i + 1, len(nums)):
    if nums[i] + nums[j] < nums[j] + nums[i]:
      nums[i], nums[j] = nums[j], nums[i]
print(int("".join(nums)))